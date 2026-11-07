"""
server.py - FastAPI Backend Server for Griductive Game
======================================================
Serves the game engine API for local development and Render/Vercel deployment.
Includes multi-level support (3x3, 4x4, 5x5) and CORS configuration.
"""

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Optional

from game import GameEngine, Status
import puzzles

app = FastAPI(
    title="Griductive Solver API",
    description="Backend API for the Griductive Deduction Game",
    version="1.1.0"
)

# Configure CORS to allow any origin (localhost, Vercel, etc.)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Global in-memory game engine instance and active level
current_level_id = "level_1_3x3"
current_puzzle_data = puzzles.get_level_by_id(current_level_id)
engine = GameEngine(current_puzzle_data)


class VerdictRequest(BaseModel):
    target: str          # e.g., "B1" or "Bob"
    status: str          # "CRIMINAL" or "INNOCENT"


class SelectLevelRequest(BaseModel):
    level_id: str


def serialize_public_state(engine_instance: GameEngine) -> dict:
    """Safely extracts public knowledge from GameEngine without leaking hidden info."""
    cells = []
    revealed_clues = []

    for coord in engine_instance.board.get_all_coords():
        cell = engine_instance.board.cells[coord]
        avatar_name = cell.get_name().lower()
        cell_dict = {
            "coord": cell.coord,
            "name": cell.get_name(),
            "profession": cell.get_profession(),
            "is_revealed": cell.is_revealed,
            "proved_status": cell.proved_status.value if cell.is_revealed and cell.proved_status else None,
            "avatar": f"/avatars/{avatar_name}.png",
            "clue": None
        }

        if cell.is_revealed:
            clue_dict = {
                "id": cell.clue.id,
                "type": cell.clue.clue_type.value if hasattr(cell.clue.clue_type, "value") else str(cell.clue.clue_type),
                "description": cell.clue.description,
                "referenced_cells": cell.clue.referenced_cells
            }
            cell_dict["clue"] = clue_dict
            revealed_clues.append({
                "source_coord": cell.coord,
                "source_name": cell.get_name(),
                **clue_dict
            })

        cells.append(cell_dict)

    return {
        "level_id": current_level_id,
        "level_name": current_puzzle_data.get("name", "Vụ án"),
        "level_name_en": current_puzzle_data.get("name_en", "Case"),
        "difficulty": current_puzzle_data.get("difficulty", "Normal"),
        "size": engine_instance.board.size,
        "is_won": engine_instance.is_game_won(),
        "cells": cells,
        "revealed_clues": revealed_clues,
        "solved_count": sum(1 for c in cells if c["is_revealed"]),
        "total_count": len(cells)
    }


@app.get("/")
def read_root():
    return {
        "name": "Griductive Solver API",
        "status": "online",
        "current_level": current_level_id,
        "docs": "/docs",
        "endpoints": ["/api/levels", "/api/state", "/api/verdict", "/api/hint", "/api/auto-solve", "/api/restart"]
    }


@app.get("/api/levels")
def get_levels():
    """Returns metadata for all available levels (3x3, 4x4, 5x5)."""
    return {
        "current_level_id": current_level_id,
        "levels": puzzles.get_all_levels()
    }


@app.post("/api/levels/select")
def select_level(req: SelectLevelRequest):
    """Switches the active level and re-initializes the game engine."""
    global current_level_id, current_puzzle_data, engine
    level_id = req.level_id
    current_puzzle_data = puzzles.get_level_by_id(level_id)
    current_level_id = current_puzzle_data["id"]
    engine = GameEngine(current_puzzle_data)
    return {
        "message": f"Switched to level: {current_puzzle_data['name']}",
        "state": serialize_public_state(engine)
    }


@app.get("/api/state")
def get_state():
    """Returns the current public state of the board."""
    return serialize_public_state(engine)


@app.post("/api/verdict")
def submit_verdict(req: VerdictRequest):
    """
    Submits a verdict (CRIMINAL or INNOCENT) for a character.
    Returns whether it was ACCEPTED, NOT_PROVABLE, or CONTRADICTED.
    """
    status_str = req.status.strip().upper()
    if status_str not in ("CRIMINAL", "INNOCENT"):
        raise HTTPException(status_code=400, detail="Status must be 'CRIMINAL' or 'INNOCENT'.")

    guessed_status = Status(status_str)
    res, msg = engine.submit_verdict(req.target, guessed_status)

    return {
        "result": res.value,
        "message": msg,
        "is_accepted": res.value == "ACCEPTED",
        "state": serialize_public_state(engine)
    }


@app.get("/api/hint")
def get_hint():
    """Provides a hint for the next provable cell without guessing."""
    hint = engine.get_hint()
    if not hint:
        return {"has_hint": False, "message": "No further verdicts can be proved with current clues."}
    
    return {
        "has_hint": True,
        "coord": hint["coord"],
        "name": hint["name"],
        "status": hint["status"].value if hasattr(hint["status"], "value") else str(hint["status"]),
        "reason": hint["reason"]
    }


@app.post("/api/auto-solve")
def auto_solve():
    """Runs the deduction loop until all provable moves are executed."""
    steps = engine.auto_solve()
    return {
        "steps_count": len(steps),
        "steps": steps,
        "is_won": engine.is_game_won(),
        "state": serialize_public_state(engine)
    }


@app.post("/api/restart")
def restart():
    """Restarts the puzzle to its initial state."""
    engine.restart()
    return {
        "message": "Puzzle restarted successfully.",
        "state": serialize_public_state(engine)
    }


@app.get("/api/highlight/{coord}")
def get_highlight(coord: str):
    """Returns cells referenced by the clue attached to the specified coordinate."""
    target_coord = coord.upper()
    cells = engine.get_highlight_cells(target_coord)
    return {
        "coord": target_coord,
        "highlight_cells": cells
    }


if __name__ == "__main__":
    import uvicorn
    import os
    port = int(os.environ.get("PORT", 8000))
    uvicorn.run("server:app", host="0.0.0.0", port=port, reload=True)

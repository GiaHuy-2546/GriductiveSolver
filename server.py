"""
server.py - FastAPI Backend Server for Griductive Game with Multi-Session Isolation
===================================================================================
Provides completely independent game engine instances per player/browser session.
Players do NOT conflict or share state; each has their own isolated session ID.
Includes multi-level support (3x3, 4x4, 5x5) and CORS configuration.
"""

from contextlib import asynccontextmanager
from fastapi import FastAPI, HTTPException, Header, Response, Depends, Query
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Optional
import asyncio
import threading
import time
import uuid
import os

from backend.game import GameEngine, Status
from backend.components.components import StopReason
from backend import levels as puzzles

_shutdown_event = threading.Event()


@asynccontextmanager
async def lifespan(app: FastAPI):
    _shutdown_event.clear()
    try:
        yield
    finally:
        _shutdown_event.set()


app = FastAPI(
    title="Griductive Solver API",
    description="Backend API for the Griductive Deduction Game with Multi-session support",
    version="1.2.0",
    lifespan=lifespan,
)

# Configure CORS to allow any origin (localhost, Vercel, etc.) and expose X-Session-ID
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
    expose_headers=["X-Session-ID"],
)


@app.get("/api/health")
@app.get("/health")
def health_check():
    """Lightweight ping/health-check for frontend connection and cloud warm-up verification."""
    return {"status": "ok", "time": time.time(), "message": "Griductive API is live"}


class GameSession:
    """Encapsulates a private game instance for an individual player."""
    def __init__(self, session_id: str, level_id: str = "level_1_3x3"):
        self.session_id = session_id
        self.level_id = level_id
        self.puzzle_data = puzzles.get_level_by_id(level_id)
        self.engine = GameEngine(self.puzzle_data)
        self.last_active = time.time()

    def switch_level(self, level_id: str):
        self.puzzle_data = puzzles.get_level_by_id(level_id)
        self.level_id = self.puzzle_data["id"]
        self.engine = GameEngine(self.puzzle_data)
        self.last_active = time.time()

    def restart(self):
        self.engine.restart()
        self.last_active = time.time()

    def touch(self):
        self.last_active = time.time()


# In-memory session store
sessions: dict[str, GameSession] = {}
MAX_SESSION_AGE = 3600 * 6  # 6 hours TTL


def cleanup_stale_sessions():
    """Removes sessions inactive for more than MAX_SESSION_AGE to prevent memory leaks."""
    now = time.time()
    stale_ids = [sid for sid, s in sessions.items() if now - s.last_active > MAX_SESSION_AGE]
    for sid in stale_ids:
        sessions.pop(sid, None)


def get_or_create_session(
    response: Response,
    x_session_id: Optional[str] = Header(None, alias="X-Session-ID"),
    session_id: Optional[str] = Query(None),
) -> GameSession:
    """Dependency that extracts or provisions a session for each unique player."""
    cleanup_stale_sessions()
    sid = x_session_id or session_id
    if not sid or not sid.strip():
        sid = f"sess_{uuid.uuid4().hex[:12]}"

    sid = sid.strip()
    if sid not in sessions:
        sessions[sid] = GameSession(sid)

    session = sessions[sid]
    session.touch()
    response.headers["X-Session-ID"] = sid
    return session


class VerdictRequest(BaseModel):
    target: str          # e.g., "B1" or "Bob"
    status: str          # "CRIMINAL" or "INNOCENT"


class SelectLevelRequest(BaseModel):
    level_id: str


def serialize_public_state(session: GameSession) -> dict:
    """Safely extracts public knowledge from session's GameEngine without leaking hidden info."""
    cells = []
    revealed_clues = []
    engine_instance = session.engine

    VIETNAMESE_ASCII_MAP = {
        "an": "an", "bình": "binh", "chi": "chi", "dũng": "dung", "én": "en",
        "phi": "phi", "phong": "phong", "giang": "giang", "huy": "huy", "im": "im",
        "jin": "jin", "khoa": "khoa", "linh": "linh", "mai": "mai", "nam": "nam",
        "oanh": "oanh", "phương": "phuong", "quân": "quan", "rạng": "rang",
        "sơn": "son", "tuấn": "tuan", "uyên": "uyen", "việt": "viet", "win": "win",
        "xuân": "xuan", "yến": "yen",
        "alice": "an", "bob": "binh", "clara": "chi", "david": "dung", "emma": "en",
        "frank": "phi", "grace": "giang", "henry": "huy", "iris": "im", "jonas": "jin",
        "karl": "khoa", "leo": "linh", "mara": "mai", "noah": "nam", "owen": "oanh",
        "priya": "phuong", "quinn": "quan", "roy": "rang", "sophia": "son", "tom": "tuan",
        "uma": "uyen", "victor": "viet", "wendy": "win", "xander": "xuan", "yara": "yen"
    }

    for coord in engine_instance.board.get_all_coords():
        cell = engine_instance.board.cells[coord]
        clean_name = cell.get_name().lower().strip()
        avatar_name = VIETNAMESE_ASCII_MAP.get(clean_name, clean_name)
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
        "session_id": session.session_id,
        "level_id": session.level_id,
        "level_name": session.puzzle_data.get("name", "Vụ án"),
        "level_name_en": session.puzzle_data.get("name_en", "Case"),
        "difficulty": session.puzzle_data.get("difficulty", "Normal"),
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
        "active_sessions_count": len(sessions),
        "docs": "/docs",
        "endpoints": ["/api/levels", "/api/state", "/api/verdict", "/api/hint", "/api/auto-solve", "/api/restart", "/api/session/new"]
    }


@app.get("/api/levels")
def get_levels(session: GameSession = Depends(get_or_create_session)):
    """Returns metadata for all available levels (3x3, 4x4, 5x5) and current session level."""
    return {
        "session_id": session.session_id,
        "current_level_id": session.level_id,
        "levels": puzzles.get_all_levels()
    }


@app.post("/api/levels/select")
def select_level(
    req: SelectLevelRequest,
    session: GameSession = Depends(get_or_create_session)
):
    """Switches the active level for the player's private session."""
    session.switch_level(req.level_id)
    return {
        "session_id": session.session_id,
        "message": f"Switched to level: {session.puzzle_data['name']}",
        "state": serialize_public_state(session)
    }


@app.get("/api/state")
def get_state(session: GameSession = Depends(get_or_create_session)):
    """Returns the current public state of the player's private board."""
    return serialize_public_state(session)


@app.post("/api/verdict")
def submit_verdict(
    req: VerdictRequest,
    session: GameSession = Depends(get_or_create_session)
):
    """
    Submits a verdict (CRIMINAL or INNOCENT) for a character in the player's private session.
    Returns whether it was ACCEPTED, NOT_PROVABLE, or CONTRADICTED.
    """
    status_str = req.status.strip().upper()
    if status_str not in ("CRIMINAL", "INNOCENT"):
        raise HTTPException(status_code=400, detail="Status must be 'CRIMINAL' or 'INNOCENT'.")

    guessed_status = Status(status_str)
    res, msg = session.engine.submit_verdict(req.target, guessed_status)
    session.touch()

    return {
        "session_id": session.session_id,
        "result": res.value,
        "message": msg,
        "is_accepted": res.value == "ACCEPTED",
        "state": serialize_public_state(session)
    }


@app.get("/api/hint")
def get_hint(session: GameSession = Depends(get_or_create_session)):
    """Provides a hint for the player's private session without guessing."""
    session.touch()
    hint = session.engine.get_hint()

    if not hint:
        return {
            "session_id": session.session_id,
            "has_hint": False,
            "message": "No further verdicts can be proved with current clues.",
            "stop_reason": (session.engine.stop_reason() or StopReason.STUCK).value
        }
    
    return {
        "session_id": session.session_id,
        "has_hint": True,
        "coord": hint["coord"],
        "name": hint["name"],
        "status": hint["status"].value if hasattr(hint["status"], "value") else str(hint["status"]),
        "reason": hint["reason"],
        "clue_ids": hint["clue_ids"],
        "highlight_cells": hint["highlight_cells"]
    }


@app.post("/api/auto-solve")
def auto_solve(session: GameSession = Depends(get_or_create_session)):
    """Runs the deduction loop on the player's private session until all provable moves are executed."""
    run = session.engine.auto_solve_with_trace()
    steps = run.messages
    session.touch()

    return {
        "session_id": session.session_id,
        "steps_count": len(steps),
        "steps": steps,
        "trace": [t.to_dict() for t in run.steps],
        "stop_reason": run.stop_reason.value,
        "is_won": session.engine.is_game_won(),
        "state": serialize_public_state(session)
    }


@app.get("/api/classify")
def classify(session: GameSession = Depends(get_or_create_session)):
    """Classifies every hidden cell from public knowledge only: CRIMINAL / INNOCENT / UNKNOWN."""
    session.touch()
    classification = session.engine.logic_agent.classify_all()
    reason = session.engine.stop_reason()
    return {
        "session_id": session.session_id,
        "classification": {c: v.value for c, v in classification.items()},
        "stop_reason": reason.value if reason else None
    }


@app.get("/api/compare")
async def compare_algorithms(
    wave_mode: bool = Query(False),
    session: GameSession = Depends(get_or_create_session)
):
    """Runs DPLL and Vuong Hao side-by-side in a daemon thread so Ctrl+C shutdown is never blocked."""
    session.touch()
    puzzle_snapshot = session.puzzle_data
    done = threading.Event()
    box: dict[str, object] = {"result": None, "error": None}

    def worker():
        try:
            temp_engine = GameEngine(puzzle_snapshot)
            box["result"] = temp_engine.compare_algorithms(wave_mode=wave_mode)
        except Exception as exc:
            box["error"] = exc
        finally:
            done.set()

    thread = threading.Thread(target=worker, daemon=True)
    thread.start()

    while not done.is_set():
        if _shutdown_event.is_set():
            raise HTTPException(status_code=503, detail="Server is shutting down.")
        await asyncio.sleep(0.05)

    if box["error"] is not None:
        raise HTTPException(status_code=500, detail=str(box["error"]))

    comparison = box["result"]
    return {
        "session_id": session.session_id,
        **comparison,
    }


@app.post("/api/restart")
def restart(session: GameSession = Depends(get_or_create_session)):
    """Restarts the puzzle in the player's private session to initial state."""
    session.restart()

    return {
        "session_id": session.session_id,
        "message": "Puzzle restarted successfully.",
        "state": serialize_public_state(session)
    }


@app.get("/api/highlight/{coord}")
def get_highlight(
    coord: str,
    session: GameSession = Depends(get_or_create_session)
):
    """Returns cells referenced by the clue attached to the specified coordinate in caller's session."""
    target_coord = coord.upper()
    cells = session.engine.get_highlight_cells(target_coord)
    session.touch()

    return {
        "session_id": session.session_id,
        "coord": target_coord,
        "highlight_cells": cells
    }


@app.post("/api/session/new")
def new_session(
    response: Response,
    level_id: Optional[str] = "level_1_3x3"
):
    """Explicitly provisions a brand new session with default or selected level."""
    sid = f"sess_{uuid.uuid4().hex[:12]}"
    new_sess = GameSession(sid, level_id or "level_1_3x3")
    sessions[sid] = new_sess
    response.headers["X-Session-ID"] = sid

    return {
        "session_id": sid,
        "message": "New independent game session created.",
        "state": serialize_public_state(new_sess)
    }


if __name__ == "__main__":
    import uvicorn
    port = int(os.environ.get("PORT", 8000))
    use_reload = os.environ.get("UVICORN_RELOAD", "0") == "1"
    uvicorn.run(
        "server:app",
        host="0.0.0.0",
        port=port,
        reload=use_reload,
        timeout_graceful_shutdown=1,
    )

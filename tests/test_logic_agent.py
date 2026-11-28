"""Tests cho Logic Agent (Mục 4.4). Chạy: python -m pytest tests/"""

import copy
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from backend import levels as puzzles
from backend import solver
from backend.components.components import Classification, Status, StopReason
from backend.game import GameEngine, get_sample_3x3_puzzle
from backend.level_check import check_level, count_solutions


def test_levels_unique_and_no_guess():
    for puzzle in [get_sample_3x3_puzzle()]:  # mọi level được kiểm ở tests/test_levels.py
        r = check_level(puzzle)
        assert r["unique"] and r["matches_hidden"] and r["no_guess_solvable"], r


def test_run_solves_and_traces_every_step():
    engine = GameEngine(get_sample_3x3_puzzle())
    run = engine.auto_solve_with_trace()
    assert run.stop_reason == StopReason.SOLVED and engine.is_game_won()
    assert len(run.steps) == 8  # 9 ô, 1 ô mở sẵn
    for t in run.steps:
        assert t.clues_used, t
        assert t.queries[0]["result"] != t.queries[1]["result"]  # đúng 1 nhánh UNSAT
        assert t.new_clue is not None


def test_clues_used_alone_entail_conclusion():
    engine = GameEngine(get_sample_3x3_puzzle())
    agent = engine.logic_agent
    for _ in range(8):
        coord, status = agent.find_forced_verdicts()[0]
        support = agent.explain(coord, status)
        kb, _ = agent.encoder.build_kb(support, agent.proved_statuses)
        var = agent.encoder.coord_to_var[coord]
        neg = [-var] if status == Status.CRIMINAL else [var]
        sat, _, _ = solver.dpll_solve(kb + [neg], agent.encoder.num_primary_vars)
        assert not sat
        engine.submit_verdict(coord, status)


def test_stuck_when_nothing_forced():
    puzzle = copy.deepcopy(get_sample_3x3_puzzle())
    # Chỉ còn clue mở sẵn (hàng 1 có đúng 1 Criminal), mọi clue khác thành "tối đa 3 Criminal" (vô nghĩa)
    for cell in puzzle["cells"][1:]:
        cell["clue"] = {"id": cell["clue"]["id"], "type": "AT_MOST", "params": {"k": 3},
                        "region": ("row", 1), "description": "vô nghĩa"}
    engine = GameEngine(puzzle)
    run = engine.auto_solve_with_trace()
    assert run.stop_reason == StopReason.STUCK
    assert any(v == Classification.UNKNOWN for v in run.final_classification.values())
    assert engine.stop_reason() == StopReason.STUCK


def test_contradiction_when_kb_unsat():
    puzzle = copy.deepcopy(get_sample_3x3_puzzle())
    # Clue mở sẵn nói hàng 1 có đúng 1 Criminal, nhưng A1 (Criminal) lại có clue ép cả B1 là Criminal
    puzzle["cells"][0]["clue"] = {"id": "C_A1", "type": "EXACTLY", "params": {"k": 3},
                                  "region": ("row", 1), "description": "Hàng 1 có đúng 3 Criminal."}
    puzzle["cells"][0]["initially_revealed"] = True
    puzzle["cells"][1]["initially_revealed"] = True   # B1 INNOCENT mở sẵn -> mâu thuẫn với k=3
    puzzle["expect_contradiction"] = True
    engine = GameEngine(puzzle)
    run = engine.auto_solve_with_trace()
    assert run.stop_reason == StopReason.CONTRADICTION
    assert engine.stop_reason() == StopReason.CONTRADICTION


def test_hint_points_at_supporting_clue():
    engine = GameEngine(get_sample_3x3_puzzle())
    hint = engine.get_hint()
    assert hint and hint["clue_ids"] and hint["highlight_cells"]
    assert hint["coord"] in hint["highlight_cells"] or hint["status"] is not None


def test_count_solutions_detects_multiple():
    puzzle = copy.deepcopy(get_sample_3x3_puzzle())
    for cell in puzzle["cells"][1:]:
        cell["clue"] = {"id": cell["clue"]["id"], "type": "AT_MOST", "params": {"k": 3},
                        "region": ("row", 1), "description": "vô nghĩa"}
    count, _ = count_solutions(puzzle, limit=2)
    assert count == 2

"""Tests cho việc kiểm tra tham số clue và vùng tham chiếu (Mục 4.2). Chạy: python -m pytest tests/"""

import copy
import os
import sys

import pytest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "experiments"))

import benchmark_puzzles
from backend import levels as puzzles
from backend.components.board import Board
from backend.components.components import Clue, ClueType, ClueValidationError, Status
from backend.cnf_encoder import CNFEncoder
from backend.game import GameEngine, get_sample_3x3_puzzle

COORDS = [f"{c}{r}" for r in (1, 2, 3) for c in "ABC"]


def make(ctype, cells, **params):
    return Clue(id="T", clue_type=ClueType(ctype), description="t", params=params,
                region_spec=None, referenced_cells=cells)


@pytest.mark.parametrize("clue", [
    make("EXACTLY", ["A1", "B1", "C1"], k=-1),
    make("EXACTLY", ["A1", "B1", "C1"], k=4),
    make("AT_LEAST", ["A1", "B1"], k="2"),
    make("AT_MOST", ["A1", "B1"], k=True),
    make("AT_MOST", ["A1", "B1"]),                       # thiếu k
    make("FACT", ["A1"], status="criminal"),             # status sai chính tả
    make("FACT", ["A1"]),                                # thiếu status
    make("FACT", ["A1", "B1"], status=Status.CRIMINAL),  # FACT 2 ô
    make("SAME", ["A1"]),
    make("SAME", ["A1", "B1", "C1"]),
    make("DIFFERENT", ["A1", "A1"]),                     # ô trùng
    make("IMPLIES", ["A1", "Z9"]),                       # ô không tồn tại
    make("MAJORITY", ["A1", "B1", "C1"], k=2),           # MAJORITY tự suy ra k
    make("EXACTLY", [], k=0),                            # vùng rỗng
])
def test_encoder_rejects_bad_clue(clue):
    enc = CNFEncoder(COORDS)
    with pytest.raises(ClueValidationError, match=r"^\[T\]"):
        enc.encode_clue(clue)
    with pytest.raises(ClueValidationError):
        enc.build_kb([clue], {})


@pytest.mark.parametrize("spec", [
    ("diagonal", 1),
    ("row", 9),
    ("row", 0),
    ("col", "D"),
    ("neighbors", "D1"),
    ("cells", ["A1", "Q7"]),
    ("cells", ["A1", "A1"]),
])
def test_board_rejects_bad_region(spec):
    board = Board(3)
    with pytest.raises(ClueValidationError):
        board.resolve_region(spec)


def test_board_accepts_good_regions():
    board = Board(3)
    assert board.resolve_region(("row", 2)) == ["A2", "B2", "C2"]
    assert board.resolve_region(("col", "c")) == ["C1", "C2", "C3"]
    assert board.resolve_region(("neighbors", "A1")) == ["A2", "B1", "B2"]
    assert board.resolve_region(("cells", ["B2", "A1"])) == ["B2", "A1"]


def test_bad_level_fails_at_load_with_cell_prefix():
    puzzle = copy.deepcopy(get_sample_3x3_puzzle())
    puzzle["cells"][1]["clue"]["params"] = {"k": 99}
    with pytest.raises(ClueValidationError, match=r"at B1"):
        GameEngine(puzzle)
    puzzle = copy.deepcopy(get_sample_3x3_puzzle())
    puzzle["cells"][2]["clue"]["region"] = ("row", 7)
    with pytest.raises(ClueValidationError, match=r"at C1"):
        GameEngine(puzzle)


def test_good_clues_encode_unchanged():
    enc = CNFEncoder(COORDS)
    v = enc.coord_to_var
    assert enc.encode_clue(make("FACT", ["A1"], status=Status.INNOCENT)) == [[-v["A1"]]]
    assert enc.encode_clue(make("SAME", ["A1", "B1"])) == [[v["A1"], -v["B1"]], [-v["A1"], v["B1"]]]
    assert enc.encode_clue(make("DIFFERENT", ["A1", "B1"])) == [[v["A1"], v["B1"]], [-v["A1"], -v["B1"]]]
    assert enc.encode_clue(make("IMPLIES", ["A1", "B1"])) == [[-v["A1"], v["B1"]]]
    assert len(enc.encode_clue(make("EXACTLY", ["A1", "B1", "C1"], k=1))) == 1 + 3
    assert enc.encode_clue(make("AT_LEAST", ["A1", "B1"], k=0)) == []
    assert enc.encode_clue(make("MAJORITY", ["A1", "B1", "C1"])) == enc.encode_clue(make("AT_LEAST", ["A1", "B1", "C1"], k=2))


def test_all_shipped_puzzles_validate():
    all_puzzles = puzzles.ALL_LEVELS + [get_sample_3x3_puzzle()] + benchmark_puzzles.get_all_benchmark_puzzles()
    assert len(all_puzzles) == 9 + len(puzzles.NEW_LEVELS) + 1 + 15  # levels + sample + benchmark (kèm 3 ca thất bại)
    for p in all_puzzles:
        GameEngine(p)  # không raise

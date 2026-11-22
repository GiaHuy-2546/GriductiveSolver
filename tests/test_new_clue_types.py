"""Clue types mở rộng (PARITY, COMPARE, CONNECTED, COMPOUND, FLAVOR) và vùng mới:
CNF phải khớp bộ đánh giá ngữ nghĩa trên MỌI phép gán. Chạy: python -m pytest tests/"""

import itertools
import os
import sys

import pytest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from backend.Components.board import Board
from backend.Components.components import Clue, ClueType, ClueValidationError, Status
from backend.cnf_encoder import CNFEncoder

BOARD = Board(3)
COORDS = BOARD.get_all_coords()
ENC = CNFEncoder(COORDS)
CRIM, INNO = Status.CRIMINAL, Status.INNOCENT


def build(ctype, region, **params):
    info = {"id": "T", "type": ctype, "params": params, "region": region, "description": "t"}
    p, cells = BOARD.resolve_clue(info)
    return Clue("T", ClueType(ctype), "t", p, region, cells)


def all_assignments():
    for bits in itertools.product((False, True), repeat=len(COORDS)):
        yield dict(zip(COORDS, bits))


def cnf_ok(clauses, a):
    return all(any(a[ENC.var_to_coord[abs(l)]] == (l > 0) for l in cl) for cl in clauses)


CASES = [
    build("PARITY", ("row", 2), odd=True, status=CRIM),
    build("PARITY", ("neighbors", "B2"), odd=False, status=INNO),
    build("COMPARE", ("cells", ["A1", "C3"]), op="more", status=INNO),
    build("COMPARE", ("cells", ["B1", "B3"]), op="equal", status=CRIM),
    build("COMPARE", ("cells", ["A2", "C2"]), op="fewer", status=CRIM),
    build("CONNECTED", ("row", 1), status=CRIM),
    build("CONNECTED", ("col", "C"), status=INNO),
    build("CONNECTED", ("row", 3), status=INNO),
    build("COMPOUND", None, parts=[
        {"type": "EXACTLY", "params": {"k": 2, "status": CRIM}, "region": ("row", 1)},
        {"type": "CONNECTED", "params": {"status": CRIM}, "region": ("row", 1)}]),
    build("COMPOUND", None, parts=[
        {"type": "FACT", "params": {"status": INNO}, "region": ("cells", ["B1"])},
        {"type": "EXACTLY", "params": {"k": 2, "status": INNO}, "region": ("neighbors", "A1")}]),
    build("COMPOUND", None, parts=[
        {"type": "EXACTLY", "params": {"k": 2, "status": INNO}, "region": ("neighbors", "B2")},
        {"type": "EXACTLY", "params": {"k": 1, "status": INNO},
         "region": ("intersect", [("neighbors", "B2"), ("neighbors", "A1")])}]),
    build("FLAVOR", None),
    build("EXACTLY", ("edges", None), k=5, status=CRIM),
    build("AT_LEAST", ("all", None), k=4, status=INNO),
    build("EXACTLY", ("above", "B3"), k=1, status=CRIM),
    build("EXACTLY", ("between", ["A2", "C2"]), k=1, status=INNO),
]


@pytest.mark.parametrize("clue", CASES, ids=[f"{c.clue_type.value}-{i}" for i, c in enumerate(CASES)])
def test_cnf_matches_semantics_on_every_assignment(clue):
    ENC.validate_clue(clue)
    clauses = ENC.encode_clue(clue)
    truth = [ENC.evaluate_clue_semantically(clue, a) for a in all_assignments()]
    assert any(truth) or clue.clue_type != ClueType.FLAVOR
    for a, t in zip(all_assignments(), truth):
        assert cnf_ok(clauses, a) == t, (clue, a)


def test_flavor_has_no_cells_and_no_clauses():
    clue = build("FLAVOR", None)
    assert clue.referenced_cells == [] and ENC.encode_clue(clue) == []


def test_regions():
    assert BOARD.resolve_region(("above", "B3")) == ["B1", "B2"]
    assert BOARD.resolve_region(("below", "B1")) == ["B2", "B3"]
    assert BOARD.resolve_region(("left", "C2")) == ["A2", "B2"]
    assert BOARD.resolve_region(("right", "A2")) == ["B2", "C2"]
    assert BOARD.resolve_region(("between", ["A1", "C1"])) == ["B1"]
    assert BOARD.resolve_region(("between", ["A3", "A1"])) == ["A2"]
    assert len(BOARD.resolve_region(("edges", None))) == 8 and "B2" not in BOARD.resolve_region(("edges", None))
    assert BOARD.resolve_region(("intersect", [("neighbors", "A1"), ("neighbors", "C1")])) == ["B1", "B2"]
    with pytest.raises(ClueValidationError):
        BOARD.resolve_region(("between", ["A1", "B2"]))


def test_validation_errors():
    with pytest.raises(ClueValidationError):
        ENC.validate_clue(Clue("T", ClueType.PARITY, "t", {"status": CRIM}, None, ["A1", "B1"]))        # no 'odd'
    with pytest.raises(ClueValidationError):
        ENC.validate_clue(Clue("T", ClueType.COMPARE, "t", {"op": "bigger", "groups": [["A1"], ["B1"]]}, None, ["A1", "B1"]))
    with pytest.raises(ClueValidationError):
        ENC.validate_clue(Clue("T", ClueType.CONNECTED, "t", {"status": CRIM}, None, ["A1", "B1"]))     # < 3 cells
    with pytest.raises(ClueValidationError):
        ENC.validate_clue(Clue("T", ClueType.COMPOUND, "t", {"parts": []}, None, ["A1"]))
    big = CNFEncoder([f"{c}{r}" for r in range(1, 6) for c in "ABCDE"])
    cells = sorted(big.coord_to_var)
    big.validate_clue(Clue("T", ClueType.EXACTLY, "t", {"k": 9}, None, cells))   # counter encoding handles a whole 5x5 board
    big.validate_clue(Clue("T", ClueType.PARITY, "t", {"odd": True}, None, cells))
    with pytest.raises(ClueValidationError):  # beyond the board size
        big.validate_clue(Clue("T", ClueType.EXACTLY, "t", {"k": 9}, None, cells + ["Z9"]))

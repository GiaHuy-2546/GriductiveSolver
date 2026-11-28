"""Clue types of the original Griductive: COUNT_WHERE, COMPARE over explicit lines, CONNECTED with a count,
profession / adjacent regions, counter encodings for big regions. CNF (incl. aux variables) must agree with the
semantic evaluator: exhaustive on 3x3, random assignments on 4x4 / 5x5."""

import itertools
import os
import random
import sys

import pytest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from backend import solver
from backend.components.board import Board
from backend.components.components import Clue, ClueType, Status
from backend.cnf_encoder import CNFEncoder

CRIM, INNO = Status.CRIMINAL, Status.INNOCENT


def make(size, ctype, region=None, **params):
    board = Board(size)
    info = {"id": "T", "type": ctype, "params": params, "region": region, "description": "t"}
    p, cells = board.resolve_clue(info)
    enc = CNFEncoder(board.get_all_coords())
    return enc, Clue("T", ClueType(ctype), "t", p, region, cells)


def agree(enc, clue, assignments):
    enc.validate_clue(clue)
    clauses = enc.encode_clue(clue)
    n = enc.num_primary_vars
    for a in assignments:
        units = [[enc.coord_to_var[c] if v else -enc.coord_to_var[c]] for c, v in a.items()]
        sat, _, _ = solver.dpll_solve(clauses + units, n)
        assert sat == enc.evaluate_clue_semantically(clue, a), (clue.params, a)


def exhaustive(enc):
    coords = sorted(enc.coord_to_var)
    for bits in itertools.product((False, True), repeat=len(coords)):
        yield dict(zip(coords, bits))


def randoms(enc, count=250, seed=1):
    rng = random.Random(seed)
    coords = sorted(enc.coord_to_var)
    for _ in range(count):
        p = rng.choice((0.3, 0.5, 0.7))
        yield {c: rng.random() < p for c in coords}


CASES_3 = [
    ("COUNT_WHERE", dict(member_regions=[("col", "A"), ("col", "B"), ("col", "C")], k=2, m=1, status=INNO)),
    ("COUNT_WHERE", dict(member_regions=[("neighbors", "A1"), ("neighbors", "B1"), ("neighbors", "C1")], k=1, m=2, status=CRIM)),
    ("COUNT_WHERE", dict(member_regions=[("adjacent", ("A1", "below")), ("adjacent", ("B2", "above")),
                                         ("adjacent", ("C3", "left"))], k=1, m=1, status=INNO)),
    ("COMPARE", dict(group_regions=[("row", 1), ("row", 2)], op="more", status=CRIM)),
    ("COMPARE", dict(group_regions=[("col", "A"), ("col", "C")], op="equal", status=INNO)),
    ("COMPARE", dict(group_regions=[("row", 3), ("col", "B")], op="fewer", status=INNO)),
    ("CONNECTED", dict(status=CRIM, k=2)),
    ("CONNECTED", dict(status=INNO, k=1)),
]


@pytest.mark.parametrize("ctype,params", CASES_3, ids=[f"{c}-{i}" for i, (c, _) in enumerate(CASES_3)])
def test_exhaustive_3x3(ctype, params):
    region = ("row", 1) if ctype == "CONNECTED" else None
    enc, clue = make(3, ctype, region, **params)
    agree(enc, clue, exhaustive(enc))


def test_compound_row_more_than_any_other_row():
    parts = [{"type": "COMPARE", "params": {"group_regions": [("row", 2), ("row", r)], "op": "more", "status": CRIM}, "region": None}
             for r in (1, 3)]
    enc, clue = make(3, "COMPOUND", None, parts=parts)
    agree(enc, clue, exhaustive(enc))


def test_big_counter_encodings_with_low_threshold(monkeypatch):
    """Force the counter / xor / compare-by-counter paths on a 3x3 board and check them exhaustively."""
    monkeypatch.setattr(CNFEncoder, "BIG_COST", 0)
    monkeypatch.setattr(CNFEncoder, "MAX_TABLE_CELLS", 2)
    for ctype, region, params in [
        ("EXACTLY", ("all", None), dict(k=4, status=CRIM)),
        ("AT_LEAST", ("edges", None), dict(k=3, status=INNO)),
        ("AT_MOST", ("row", 2), dict(k=1, status=CRIM)),
        ("MAJORITY", ("all", None), dict(status=INNO)),
        ("PARITY", ("all", None), dict(odd=True, status=CRIM)),
        ("PARITY", ("edges", None), dict(odd=False, status=INNO)),
        ("COMPARE", ("cells", ["A1", "C3"]), dict(op="more", status=INNO)),
        ("COMPARE", ("cells", ["B1", "B3"]), dict(op="equal", status=CRIM)),
        ("COMPARE", ("cells", ["A2", "C2"]), dict(op="fewer", status=CRIM)),
    ]:
        enc, clue = make(3, ctype, region, **params)
        agree(enc, clue, exhaustive(enc))


@pytest.mark.parametrize("size", [4, 5])
def test_big_clues_random_assignments(size):
    last = chr(ord("A") + size - 1)
    specs = [
        ("EXACTLY", ("all", None), dict(k=size * size // 2, status=INNO)),
        ("AT_MOST", ("all", None), dict(k=size + 2, status=CRIM)),
        ("EXACTLY", ("edges", None), dict(k=size + 1, status=CRIM)),
        ("PARITY", ("edges", None), dict(odd=True, status=INNO)),
        ("PARITY", ("all", None), dict(odd=False, status=CRIM)),
        ("COMPARE", ("cells", ["A1", f"{last}{size}"]), dict(op="more", status=INNO)),
        ("COMPARE", ("cells", ["B2", f"{chr(ord('A') + size - 2)}{size - 1}"]), dict(op="equal", status=CRIM)),
        ("COMPARE", None, dict(group_regions=[("row", 1), ("row", 2)], op="more", status=CRIM)),
        ("COUNT_WHERE", None, dict(member_regions=[("col", c) for c in "ABCDE"[:size]], k=2, m=1, status=INNO)),
        ("COUNT_WHERE", None, dict(member_regions=[("neighbors", f"{c}{size}") for c in "ABCDE"[:size]], k=2, m=2, status=CRIM)),
        ("CONNECTED", ("above", f"B{size}"), dict(status=CRIM, k=2)),
    ]
    for ctype, region, params in specs:
        enc, clue = make(size, ctype, region, **params)
        agree(enc, clue, randoms(enc, 120))


def test_aux_variables_are_stable_across_repeated_encoding():
    enc, clue = make(5, "EXACTLY", ("all", None), k=9, status=INNO)
    first = enc.encode_clue(clue)
    count = enc.aux_var_counter
    assert enc.encode_clue(clue) == first and enc.aux_var_counter == count


def test_profession_and_adjacent_regions():
    board = Board(3)
    board.profession_to_coords = {"Fitter": ["A1", "C2"]}
    assert board.resolve_region(("profession", "Fitter")) == ["A1", "C2"]
    assert board.resolve_region(("adjacent", ("B2", "above"))) == ["B1"]
    assert board.resolve_region(("adjacent", ("B1", "above"))) == []
    # members with no cell can never satisfy k >= 1 and are dropped
    p, cells = board.resolve_clue({"type": "COUNT_WHERE", "params": {
        "member_regions": [("adjacent", ("A1", "above")), ("adjacent", ("C2", "above"))], "k": 1, "m": 1, "status": INNO}})
    assert p["members"] == [["C1"]] and cells == ["C1"]

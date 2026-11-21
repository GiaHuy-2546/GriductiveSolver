"""4.2: CNF encoding phải khớp bộ đánh giá ngữ nghĩa trực tiếp trên MỌI phép gán. Chạy: python -m pytest tests/"""

import itertools
import os
import sys

import pytest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from backend.Components.components import Clue, ClueType, Status
from backend.cnf_encoder import CNFEncoder

COORDS = [f"{c}{r}" for r in (1, 2, 3) for c in "ABC"]
ENC = CNFEncoder(COORDS)


def make(ctype, cells, **params):
    return Clue(id="T", clue_type=ClueType(ctype), description="t", params=params,
                region_spec=None, referenced_cells=cells)


def cnf_satisfied(clauses, assignment):
    """assignment: coord -> bool. Mệnh đề rỗng luôn sai."""
    for clause in clauses:
        if not any(assignment[ENC.var_to_coord[abs(l)]] == (l > 0) for l in clause):
            return False
    return True


def all_assignments(cells):
    for bits in itertools.product([False, True], repeat=len(cells)):
        yield dict(zip(cells, bits))


REGIONS = [["A1"], ["A1", "B1"], ["A1", "B1", "C1"], ["A1", "A2", "A3", "B2"], ["B2", "A1", "C3", "A3", "C1"]]
STATUSES = [Status.CRIMINAL, Status.INNOCENT]


def clue_cases():
    for st in STATUSES:
        yield make("FACT", ["B2"], status=st)
    for pair in (["A1", "B2"], ["C3", "A1"]):
        yield make("SAME", pair)
        yield make("DIFFERENT", pair)
        yield make("IMPLIES", pair)
    for region in REGIONS:
        for st in STATUSES:
            for k in range(len(region) + 1):
                for ctype in ("EXACTLY", "AT_LEAST", "AT_MOST"):
                    yield make(ctype, region, k=k, status=st)
            yield make("MAJORITY", region, status=st)


@pytest.mark.parametrize("clue", list(clue_cases()), ids=lambda c: f"{c.clue_type.value}-{','.join(c.referenced_cells)}-{c.params}")
def test_cnf_agrees_with_semantic_evaluator(clue):
    clauses = ENC.encode_clue(clue)
    for partial in all_assignments(clue.referenced_cells):
        assignment = {c: False for c in COORDS}
        assignment.update(partial)
        assert cnf_satisfied(clauses, assignment) == ENC.evaluate_clue_semantically(clue, assignment), (clue, partial)


def test_build_kb_counts_only_revealed_clues_and_units():
    clues = [make("SAME", ["A1", "B1"]), make("EXACTLY", ["A1", "B1", "C1"], k=1)]
    proved = {"A1": Status.CRIMINAL, "C3": Status.INNOCENT}
    kb, info = ENC.build_kb(clues, proved)
    expected = sum(len(ENC.encode_clue(c)) for c in clues) + len(proved)
    assert len(kb) == expected == info["num_clauses"]
    assert info["num_primary_vars"] == 9 and info["num_aux_vars"] == 0
    assert [ENC.coord_to_var["A1"]] in kb and [-ENC.coord_to_var["C3"]] in kb
    # không có clue nào được thêm ngoài revealed_clues
    assert ENC.build_kb([], {})[0] == []


def test_variable_map_is_deterministic():
    again = CNFEncoder(list(reversed(COORDS)))
    assert again.coord_to_var == ENC.coord_to_var
    assert ENC.coord_to_var["A1"] == 1 and ENC.coord_to_var["C3"] == 9

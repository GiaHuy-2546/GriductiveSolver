"""4.3: kiểm tra trực tiếp bộ giải DPLL. Chạy: python -m pytest tests/"""

import itertools
import os
import random
import sys

import pytest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from backend.components.components import Classification
from backend.solver import (
    VuongHaoSolver,
    check_entailment,
    dpll_solve,
    vuong_hao_entailment,
    vuong_hao_prove,
    vuong_hao_solve,
)

HEURISTICS = ["min_var", "moms", "vuong_hao"]


def satisfies(clauses, assignment):
    return all(any(assignment[abs(l)] == (l > 0) for l in c) for c in clauses)


def brute_force_sat(clauses, n):
    for bits in itertools.product([False, True], repeat=n):
        assignment = {i + 1: b for i, b in enumerate(bits)}
        if satisfies(clauses, assignment):
            return True
    return False


@pytest.mark.parametrize("h", HEURISTICS)
def test_spec_example_entailment(h):
    # KB = (C_A v C_B) ^ (~C_A v C_B); A=1, B=2
    kb = [[1, 2], [-1, 2]]
    sat, assignment, _ = dpll_solve(kb, 2, heuristic=h)
    assert sat and satisfies(kb, assignment)
    assert check_entailment(kb, 2, 2, heuristic=h) == Classification.CRIMINAL
    assert check_entailment(kb, 2, 1, heuristic=h) == Classification.UNKNOWN


@pytest.mark.parametrize("h", HEURISTICS)
def test_basic_sat_and_unsat(h):
    assert dpll_solve([], 3, heuristic=h)[0] is True
    assert dpll_solve([[1], [-1]], 1, heuristic=h)[:2] == (False, None)
    assert dpll_solve([[]], 1, heuristic=h)[0] is False
    assert dpll_solve([[1, 2], [-1, 2], [1, -2], [-1, -2]], 2, heuristic=h)[0] is False


@pytest.mark.parametrize("h", HEURISTICS)
def test_inconsistent_kb(h):
    assert check_entailment([[1], [-1]], 2, 2, heuristic=h) == Classification.INCONSISTENT


@pytest.mark.parametrize("h", HEURISTICS)
def test_assignment_is_complete_and_satisfying(h):
    kb = [[1, 2, 3], [-1, 4]]
    sat, assignment, _ = dpll_solve(kb, 6, heuristic=h)
    assert sat
    assert set(assignment) == set(range(1, 7))  # biến tự do cũng được gán
    assert satisfies(kb, assignment)


@pytest.mark.parametrize("h", HEURISTICS)
def test_random_3cnf_matches_brute_force(h):
    rng = random.Random(14003)
    for _ in range(200):
        n = rng.randint(3, 8)
        clauses = [[rng.choice([-1, 1]) * v for v in rng.sample(range(1, n + 1), 3)]
                   for _ in range(rng.randint(1, 5 * n))]
        sat, assignment, _ = dpll_solve(clauses, n, heuristic=h)
        assert sat == brute_force_sat(clauses, n), clauses
        if sat:
            assert satisfies(clauses, assignment), clauses


@pytest.mark.parametrize("h", HEURISTICS)
def test_deterministic(h):
    rng = random.Random(7)
    clauses = [[rng.choice([-1, 1]) * v for v in rng.sample(range(1, 9), 3)] for _ in range(25)]
    a = dpll_solve(clauses, 8, heuristic=h)
    b = dpll_solve(clauses, 8, heuristic=h)
    assert a[0] == b[0] and a[1] == b[1]
    assert (a[2].decisions, a[2].propagations, a[2].backtracks) == (b[2].decisions, b[2].propagations, b[2].backtracks)


def test_stats_are_recorded():
    # chuỗi đơn vị: chỉ lan truyền, không rẽ nhánh
    _, _, s = dpll_solve([[1], [-1, 2], [-2, 3]], 3)
    assert s.propagations > 0 and s.decisions == 0 and s.runtime >= 0
    # cần rẽ nhánh + quay lui: mọi tổ hợp 2 biến bị cấm đủ 4 mệnh đề, nhưng nhánh đầu cần thử
    sat, _, s = dpll_solve([[1, 2], [-1, 2], [1, -2], [-1, -2]], 2)
    assert not sat and s.decisions > 0 and s.backtracks > 0


def test_vuong_hao_direct_sequent_prove_and_entailment():
    # Kiểm chứng định lý Vương Hạo: (1 -> 2) ^ (2 -> 3) ^ 1 |- 3
    kb = [[-1, 2], [-2, 3], [1]]
    proved, counter, stats = vuong_hao_prove(kb, 3, 3)
    assert proved and counter is None and stats.propagations > 0

    # Không suy ra được ~3 (với KB chỉ có (1 v 2) ^ (-1 v 2)) -> trả về phản ví dụ làm C_1 sai
    kb2 = [[1, 2], [-1, 2]]
    proved_1, counter_1, _ = vuong_hao_prove(kb2, 1, 2)
    assert not proved_1 and counter_1 is not None
    assert satisfies(kb2, counter_1) and counter_1[1] is False

    sat, assign, _ = vuong_hao_solve(kb2, 2)
    assert sat and satisfies(kb2, assign)
    assert vuong_hao_entailment(kb2, 2, 2) == Classification.CRIMINAL
    assert vuong_hao_entailment(kb2, 2, 1) == Classification.UNKNOWN
    assert vuong_hao_entailment([[1], [-1]], 2, 2) == Classification.INCONSISTENT


def test_solver_wrapper_classes_solve_sample_puzzle():
    from backend.game import GameEngine, get_sample_3x3_puzzle

    engine = GameEngine(get_sample_3x3_puzzle(), heuristic="vuong_hao")
    run = engine.auto_solve_with_trace()
    assert run.stop_reason.value == "SOLVED" and engine.is_game_won()

    assert VuongHaoSolver().heuristic == "vuong_hao"


def test_compare_algorithms_metrics_and_consistency():
    from backend.game import GameEngine, get_sample_3x3_puzzle

    engine = GameEngine(get_sample_3x3_puzzle())
    comparison = engine.compare_algorithms()
    assert comparison["consistent_verdicts"] is True
    assert len(comparison["results"]) == 2
    names = [r["algorithm_name"] for r in comparison["results"]]
    assert names == ["DPLL", "Vương Hạo"]
    for r in comparison["results"]:
        assert r["solved"] is True
        assert r["deduction_steps"] == 8
        assert r["total_runtime_ms"] >= 0
        assert r["peak_memory_kb"] >= 0
        assert r["total_operations"] == r["decisions"] + r["propagations"] + r["backtracks"]
        assert r["sat_calls"] > 0
    # Đảm bảo bàn cờ gốc không bị thay đổi trạng thái
    assert not engine.is_game_won()

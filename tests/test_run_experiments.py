"""Kiểm tra runner thực nghiệm: đủ 5 cấu hình, timeout/lỗi vẫn được ghi thành dòng kết quả."""
import csv
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "experiments"))

import benchmark_puzzles
import run_experiments


def _level():
    return benchmark_puzzles.get_puzzles_by_suite("levels")[0]


def test_matrix_writes_five_configs(tmp_path):
    run_experiments.run_comparison_matrix([_level()], "levels", timeout=30.0, repeats=2, output_dir=str(tmp_path))
    with open(tmp_path / "levels_comparisons.csv", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    assert {(r["heuristic"], r["mode"]) for r in rows} == {
        ("min_var", "step"), ("moms", "step"), ("min_var", "wave"),
        ("vuong_hao", "step"), ("vuong_hao", "wave"),
    }
    assert all(r["status"] == "SOLVED" and r["repeats"] == "2" for r in rows)


def test_timeout_and_error_are_recorded_and_runner_recovers():
    slow = _level()
    slow["_force_timeout"] = True
    assert run_experiments.run_single_puzzle_benchmark(slow)["status"] == "TIMEOUT"

    broken = _level()
    broken["cells"] = broken["cells"][1:]
    failed = run_experiments.run_single_puzzle_benchmark(broken)
    assert failed["status"] == "FAILED" and failed["error"]

    assert run_experiments.run_single_puzzle_benchmark(_level(), repeats=1)["status"] == "SOLVED"

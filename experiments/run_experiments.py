"""
run_experiments.py - Automated Benchmark & Experiment Suite (Section 4.5)
=========================================================================
Runs full system evaluation across the standardized benchmark puzzle suite:
- 5x 3x3 puzzles
- 5x 4x4 puzzles
- 2x 5x5 puzzles (stress cases)

Records all 6 required metrics for each test case:
1. Number of primary and auxiliary variables (primary_vars, aux_vars)
2. Number of CNF clauses (initial_clauses, final_clauses, avg_clauses)
3. Number of SAT calls (sat_calls)
4. DPLL metrics: Decisions, Propagations, Backtracks
5. Deduction steps and Reveal waves (deduction_steps, reveal_waves)
6. Runtime in seconds (runtime)

Supports multi-dimensional comparisons:
- Grid Size Scaling (3x3 vs 4x4 vs 5x5)
- Variable Selection Heuristics (min_var vs moms)
- Deduction Dynamics (Step-by-step vs Reveal Waves)

Exports clean CSV files.
"""

import argparse
import csv
import os
import sys
import threading
import time
from typing import Optional

# Ensure project root and script dir are in sys.path
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_ROOT = os.path.dirname(SCRIPT_DIR)
RESULTS_DIR = os.path.join(SCRIPT_DIR, "results")

if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)
if SCRIPT_DIR not in sys.path:
    sys.path.insert(0, SCRIPT_DIR)

from game import GameEngine
import benchmark_puzzles


def run_single_puzzle_with_timeout(
    puzzle_data: dict,
    heuristic: str = "min_var",
    wave_mode: bool = False,
    timeout_seconds: float = 30.0
) -> dict:
    """
    Executes a single puzzle run with a watchdog timeout.
    Returns the 6 metrics dictionary or records TIMEOUT / FAILED.
    """
    result_box: dict[str, Optional[dict]] = {"data": None, "error": None}

    def target():
        try:
            engine = GameEngine(puzzle_data, heuristic=heuristic)
            metrics = engine.solve_with_metrics(heuristic=heuristic, wave_mode=wave_mode)
            result_box["data"] = metrics
        except Exception as exc:
            result_box["error"] = str(exc)

    worker = threading.Thread(target=target)
    worker.daemon = True
    start_t = time.perf_counter()
    worker.start()
    worker.join(timeout=timeout_seconds)
    elapsed = time.perf_counter() - start_t

    if worker.is_alive():
        # Puzzle timed out
        return {
            "puzzle_id": puzzle_data.get("id", "unknown"),
            "puzzle_name": puzzle_data.get("name", "unknown"),
            "size": puzzle_data.get("size", 0),
            "heuristic": heuristic,
            "mode": "wave" if wave_mode else "step",
            "status": "TIMEOUT",
            "solved": False,
            "solved_count": 0,
            "total_cells": puzzle_data.get("size", 0) ** 2,
            "primary_vars": puzzle_data.get("size", 0) ** 2,
            "aux_vars": 0,
            "initial_clauses": 0,
            "final_clauses": 0,
            "avg_clauses": 0.0,
            "sat_calls": 0,
            "decisions": 0,
            "propagations": 0,
            "backtracks": 0,
            "dpll_runtime": timeout_seconds,
            "total_runtime": round(elapsed, 4),
            "deduction_steps": 0,
            "reveal_waves": 0,
            "error": f"Timed out after {timeout_seconds}s"
        }

    if result_box["error"] is not None:
        # Runtime crash / exception
        return {
            "puzzle_id": puzzle_data.get("id", "unknown"),
            "puzzle_name": puzzle_data.get("name", "unknown"),
            "size": puzzle_data.get("size", 0),
            "heuristic": heuristic,
            "mode": "wave" if wave_mode else "step",
            "status": "FAILED",
            "solved": False,
            "solved_count": 0,
            "total_cells": puzzle_data.get("size", 0) ** 2,
            "primary_vars": puzzle_data.get("size", 0) ** 2,
            "aux_vars": 0,
            "initial_clauses": 0,
            "final_clauses": 0,
            "avg_clauses": 0.0,
            "sat_calls": 0,
            "decisions": 0,
            "propagations": 0,
            "backtracks": 0,
            "dpll_runtime": 0.0,
            "total_runtime": round(elapsed, 4),
            "deduction_steps": 0,
            "reveal_waves": 0,
            "error": result_box["error"]
        }

    res = result_box["data"]
    res["status"] = "SOLVED" if res["solved"] else "INCOMPLETE"
    res["error"] = None
    return res


def export_to_csv(results: list[dict], filepath: str):
    """Writes list of metric dicts to a CSV file."""
    if not results:
        return
    # Default to RESULTS_DIR if just a filename is provided
    if not os.path.isabs(filepath) and not os.path.dirname(filepath):
        filepath = os.path.join(RESULTS_DIR, filepath)
    
    os.makedirs(os.path.dirname(filepath), exist_ok=True)
    keys = list(results[0].keys())
    with open(filepath, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=keys)
        writer.writeheader()
        writer.writerows(results)
    print(f"-> Đã ghi {len(results)} dòng ra: {os.path.relpath(filepath, PROJECT_ROOT)}")


def run_benchmark_suite(
    puzzles: list[dict],
    heuristic: str = "min_var",
    wave_mode: bool = False,
    timeout: float = 30.0
) -> list[dict]:
    """Runs the full puzzle suite under a single configuration."""
    results = []
    for p in puzzles:
        res = run_single_puzzle_with_timeout(
            puzzle_data=p,
            heuristic=heuristic,
            wave_mode=wave_mode,
            timeout_seconds=timeout
        )
        results.append(res)
    return results


def main():
    parser = argparse.ArgumentParser(description="Griductive Benchmark & Experiments Runner (Section 4.5)")
    parser.add_argument("--heuristic", choices=["min_var", "moms", "vuong_hao", "all"], default="min_var",
                        help="Solver algorithm / variable selection heuristic to benchmark (default: min_var)")
    parser.add_argument("--mode", choices=["step", "wave", "all"], default="step",
                        help="Deduction mode: step (one by one) or wave (batch) (default: step)")
    parser.add_argument("--timeout", type=float, default=30.0,
                        help="Timeout in seconds per puzzle (default: 30s)")
    parser.add_argument("--output", type=str, default="experiments_results.csv",
                        help="Output path for main CSV results (default: experiments_results.csv)")
    parser.add_argument("--all-comparisons", action="store_true",
                        help="Run full comparison matrix across heuristics and deduction modes")

    args = parser.parse_args()
    all_puzzles = benchmark_puzzles.get_all_benchmark_puzzles()

    if args.all_comparisons:
        # 1. Baseline: min_var + step
        res_base = run_benchmark_suite(all_puzzles, heuristic="min_var", wave_mode=False, timeout=args.timeout)
        export_to_csv(res_base, "baseline_step.csv")

        # 2. Heuristic MOMs: moms + step
        res_moms = run_benchmark_suite(all_puzzles, heuristic="moms", wave_mode=False, timeout=args.timeout)
        export_to_csv(res_moms, "heuristic_moms.csv")

        # 3. Deduction Mode: min_var + wave
        res_wave = run_benchmark_suite(all_puzzles, heuristic="min_var", wave_mode=True, timeout=args.timeout)
        export_to_csv(res_wave, "mode_wave.csv")

        # 4. Vuong Hao (Wang's Algorithm)
        res_vh = run_benchmark_suite(all_puzzles, heuristic="vuong_hao", wave_mode=False, timeout=args.timeout)
        export_to_csv(res_vh, "algo_vuong_hao.csv")

        # Combine all for comprehensive analysis
        all_results = res_base + res_moms + res_wave + res_vh
        export_to_csv(all_results, "all_comparisons.csv")
        print("\n[SUCCESS] Đã chạy xong và lưu kết quả vào thư mục: experiments/results/")
        print("  - experiments/results/baseline_step.csv")
        print("  - experiments/results/heuristic_moms.csv")
        print("  - experiments/results/mode_wave.csv")
        print("  - experiments/results/algo_vuong_hao.csv")
        print("  - experiments/results/all_comparisons.csv")
        return

    # Single configuration run
    heuristics = ["min_var", "moms", "vuong_hao"] if args.heuristic == "all" else [args.heuristic]
    modes = [False, True] if args.mode == "all" else [args.mode == "wave"]

    collected = []
    for h in heuristics:
        for m in modes:
            res = run_benchmark_suite(all_puzzles, heuristic=h, wave_mode=m, timeout=args.timeout)
            collected.extend(res)

    export_to_csv(collected, args.output)
    print(f"[SUCCESS] Đã ghi kết quả ra file: {args.output}")


if __name__ == "__main__":
    main()

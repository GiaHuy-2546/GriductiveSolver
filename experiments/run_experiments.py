"""
run_experiments.py - Automated Benchmark & Experiment Suite (Section 4.5)
=========================================================================
Runs full system evaluation across the standardized benchmark puzzle suite
and official game levels, recording all 6 required experimental metrics:
1. Number of primary and auxiliary variables (primary_vars, aux_vars, total_vars)
2. Number of CNF clauses (initial_clauses, final_clauses, avg_clauses)
3. Number of SAT calls (sat_calls)
4. Decisions, propagations, and backtracks (decisions, propagations, backtracks)
5. Number of deduction steps or reveal waves (deduction_steps, reveal_waves)
6. Runtime in seconds and milliseconds (total_runtime, dpll_runtime / solver_runtime_ms)

Supports multi-dimensional comparisons:
- Grid Size Scaling (3x3 vs 4x4 vs 5x5 stress cases)
- Algorithms & Heuristics (DPLL min_var vs DPLL MOMs vs Vương Hạo / Wang's Algorithm)
- Deduction Dynamics (Step-by-step vs Batch Reveal Waves)

Exports clean, standardized CSV files.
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


# Canonical column order for all CSV exports
CANONICAL_FIELDNAMES = [
    # Metadata
    "puzzle_id",
    "puzzle_name",
    "size",
    "total_cells",
    # Configuration
    "algorithm",
    "algorithm_name",
    "heuristic",
    "mode",
    # Execution Status
    "status",
    "solved",
    "solved_count",
    "stop_reason",
    # (1) Variables
    "primary_vars",
    "aux_vars",
    "total_vars",
    # (2) CNF Clauses
    "initial_clauses",
    "final_clauses",
    "avg_clauses",
    # (3) SAT Calls
    "sat_calls",
    # (4) Decisions, Propagations, Backtracks & Operations
    "decisions",
    "propagations",
    "backtracks",
    "total_operations",
    "avg_ops_per_query",
    # (5) Deduction Steps / Reveal Waves
    "deduction_steps",
    "reveal_waves",
    # (6) Runtime
    "dpll_runtime",
    "solver_runtime_ms",
    "total_runtime",
    "total_runtime_ms",
    # Memory Consumption (Bonus)
    "peak_memory_kb",
    "allocated_memory_kb",
    # Error Message
    "error",
]


ALGO_LABELS = {
    "min_var": "DPLL (min_var)",
    "moms": "DPLL (MOMs)",
    "vuong_hao": "Vương Hạo",
    "wang": "Vương Hạo",
}


def _build_empty_result(
    puzzle_data: dict,
    heuristic: str,
    wave_mode: bool,
    status: str,
    error_msg: Optional[str] = None,
    elapsed: float = 0.0,
    timeout_seconds: float = 0.0,
) -> dict:
    """Builds a standardized fallback dictionary matching CANONICAL_FIELDNAMES."""
    size = puzzle_data.get("size", 0)
    total_cells = size * size
    algo_name = ALGO_LABELS.get(heuristic, heuristic)

    return {
        "puzzle_id": puzzle_data.get("id", "unknown"),
        "puzzle_name": puzzle_data.get("name", "unknown"),
        "size": size,
        "total_cells": total_cells,
        "algorithm": heuristic,
        "algorithm_name": algo_name,
        "heuristic": heuristic,
        "mode": "wave" if wave_mode else "step",
        "status": status,
        "solved": False,
        "solved_count": 0,
        "stop_reason": status,
        "primary_vars": total_cells,
        "aux_vars": 0,
        "total_vars": total_cells,
        "initial_clauses": 0,
        "final_clauses": 0,
        "avg_clauses": 0.0,
        "sat_calls": 0,
        "decisions": 0,
        "propagations": 0,
        "backtracks": 0,
        "total_operations": 0,
        "avg_ops_per_query": 0.0,
        "dpll_runtime": round(timeout_seconds if status == "TIMEOUT" else elapsed, 6),
        "solver_runtime_ms": round((timeout_seconds if status == "TIMEOUT" else elapsed) * 1000.0, 3),
        "total_runtime": round(elapsed, 6),
        "total_runtime_ms": round(elapsed * 1000.0, 3),
        "peak_memory_kb": 0.0,
        "allocated_memory_kb": 0.0,
        "deduction_steps": 0,
        "reveal_waves": 0,
        "error": error_msg,
    }


def run_single_puzzle_with_timeout(
    puzzle_data: dict,
    heuristic: str = "min_var",
    wave_mode: bool = False,
    timeout_seconds: float = 30.0
) -> dict:
    """
    Executes a single puzzle run with a watchdog timeout.
    Returns the complete 6-metric dictionary or records TIMEOUT / FAILED.
    Guarantees consistent schema conforming to CANONICAL_FIELDNAMES.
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
        return _build_empty_result(
            puzzle_data=puzzle_data,
            heuristic=heuristic,
            wave_mode=wave_mode,
            status="TIMEOUT",
            error_msg=f"Timed out after {timeout_seconds}s",
            elapsed=elapsed,
            timeout_seconds=timeout_seconds,
        )

    if result_box["error"] is not None:
        # Runtime crash / exception
        return _build_empty_result(
            puzzle_data=puzzle_data,
            heuristic=heuristic,
            wave_mode=wave_mode,
            status="FAILED",
            error_msg=result_box["error"],
            elapsed=elapsed,
        )

    raw_res = result_box["data"]
    algo_name = ALGO_LABELS.get(heuristic, raw_res.get("algorithm_name", heuristic))
    primary_vars = raw_res.get("primary_vars", 0)
    aux_vars = max(0, raw_res.get("aux_vars", 0))

    # Standardize result into canonical schema
    canonical: dict = {
        "puzzle_id": raw_res.get("puzzle_id", puzzle_data.get("id", "unknown")),
        "puzzle_name": raw_res.get("puzzle_name", puzzle_data.get("name", "unknown")),
        "size": raw_res.get("size", puzzle_data.get("size", 0)),
        "total_cells": raw_res.get("total_cells", puzzle_data.get("size", 0) ** 2),
        "algorithm": heuristic,
        "algorithm_name": algo_name,
        "heuristic": heuristic,
        "mode": "wave" if wave_mode else "step",
        "status": "SOLVED" if raw_res.get("solved", False) else "INCOMPLETE",
        "solved": raw_res.get("solved", False),
        "solved_count": raw_res.get("solved_count", 0),
        "stop_reason": raw_res.get("stop_reason", "UNKNOWN"),
        "primary_vars": primary_vars,
        "aux_vars": aux_vars,
        "total_vars": primary_vars + aux_vars,
        "initial_clauses": raw_res.get("initial_clauses", 0),
        "final_clauses": raw_res.get("final_clauses", 0),
        "avg_clauses": raw_res.get("avg_clauses", 0.0),
        "sat_calls": raw_res.get("sat_calls", 0),
        "decisions": raw_res.get("decisions", 0),
        "propagations": raw_res.get("propagations", 0),
        "backtracks": raw_res.get("backtracks", 0),
        "total_operations": raw_res.get("total_operations", 0),
        "avg_ops_per_query": raw_res.get("avg_ops_per_query", 0.0),
        "dpll_runtime": raw_res.get("dpll_runtime", 0.0),
        "solver_runtime_ms": raw_res.get("solver_runtime_ms", 0.0),
        "total_runtime": raw_res.get("total_runtime", round(elapsed, 6)),
        "total_runtime_ms": raw_res.get("total_runtime_ms", round(elapsed * 1000.0, 3)),
        "peak_memory_kb": raw_res.get("peak_memory_kb", 0.0),
        "allocated_memory_kb": raw_res.get("allocated_memory_kb", 0.0),
        "deduction_steps": raw_res.get("deduction_steps", 0),
        "reveal_waves": raw_res.get("reveal_waves", 0),
        "error": None,
    }

    return canonical


def export_to_csv(results: list[dict], filepath: str, fieldnames: list[str] = CANONICAL_FIELDNAMES):
    """Writes list of metric dicts to a CSV file with standardized column headers."""
    if not results:
        return
    # Default to RESULTS_DIR if just a filename is provided
    if not os.path.isabs(filepath) and not os.path.dirname(filepath):
        filepath = os.path.join(RESULTS_DIR, filepath)

    os.makedirs(os.path.dirname(filepath), exist_ok=True)
    with open(filepath, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames, extrasaction="ignore")
        writer.writeheader()
        for r in results:
            # Clean copy excluding non-scalar or excess fields
            row = {k: r.get(k, "") for k in fieldnames}
            writer.writerow(row)
    print(f"-> Đã ghi {len(results)} dòng ra: {os.path.relpath(filepath, PROJECT_ROOT)}")


def run_benchmark_suite(
    puzzles: list[dict],
    heuristic: str = "min_var",
    wave_mode: bool = False,
    timeout: float = 30.0,
    verbose: bool = True
) -> list[dict]:
    """Runs a puzzle suite under a single configuration."""
    results = []
    mode_name = "WAVE" if wave_mode else "STEP"
    algo_name = ALGO_LABELS.get(heuristic, heuristic)
    if verbose:
        print(f"\n=== ĐANG CHẠY SUITE: {algo_name} | {mode_name} (Tổng cộng {len(puzzles)} puzzles) ===")

    for p in puzzles:
        res = run_single_puzzle_with_timeout(
            puzzle_data=p,
            heuristic=heuristic,
            wave_mode=wave_mode,
            timeout_seconds=timeout
        )
        results.append(res)
        if verbose:
            pid = res["puzzle_id"]
            pname = res["puzzle_name"]
            status = res["status"]
            runtime = f"{res['total_runtime_ms']:.2f}ms"
            sat_calls = res["sat_calls"]
            steps = res["deduction_steps"]
            print(f"  [{status:<7}] {pid:<8} ({res['size']}x{res['size']}): calls={sat_calls:<3} steps={steps:<2} time={runtime:>9} | {pname}")

    return results


def main():
    parser = argparse.ArgumentParser(description="Griductive Benchmark & Experiments Runner (Section 4.5)")
    parser.add_argument("--algorithm", "--heuristic", dest="heuristic",
                        choices=["min_var", "moms", "vuong_hao", "all"], default="min_var",
                        help="Solver algorithm / variable selection heuristic to benchmark (default: min_var)")
    parser.add_argument("--mode", choices=["step", "wave", "all"], default="step",
                        help="Deduction mode: step (one by one) or wave (batch) (default: step)")
    parser.add_argument("--suite", choices=["benchmark", "levels", "all"], default="benchmark",
                        help="Puzzle suite: benchmark (12 standard puzzles), levels (official game levels), or all (default: benchmark)")
    parser.add_argument("--timeout", type=float, default=30.0,
                        help="Timeout in seconds per puzzle (default: 30s)")
    parser.add_argument("--output", type=str, default="experiments_results.csv",
                        help="Output path for main CSV results (default: experiments_results.csv)")
    parser.add_argument("--all-comparisons", action="store_true",
                        help="Run full comparison matrix across algorithms, heuristics, and deduction modes")

    args = parser.parse_args()
    selected_puzzles = benchmark_puzzles.get_puzzles_by_suite(args.suite)
    print(f"[*] Khởi động Griductive Experiments Suite (Mục 4.5)")
    print(f"[*] Bộ câu đố được chọn: '{args.suite}' ({len(selected_puzzles)} câu đố)")
    print(f"[*] Giới hạn thời gian (Timeout): {args.timeout}s mỗi câu đố")

    if args.all_comparisons:
        print("\n>>> BẮT ĐẦU CHẠY TOÀN BỘ MA TRẬN SO SÁNH (ALL COMPARISONS) <<<")
        # 1. Baseline: DPLL min_var + step
        res_base = run_benchmark_suite(selected_puzzles, heuristic="min_var", wave_mode=False, timeout=args.timeout)
        export_to_csv(res_base, "baseline_step.csv")

        # 2. Heuristic MOMs: DPLL moms + step
        res_moms = run_benchmark_suite(selected_puzzles, heuristic="moms", wave_mode=False, timeout=args.timeout)
        export_to_csv(res_moms, "heuristic_moms.csv")

        # 3. Deduction Mode: DPLL min_var + wave
        res_wave = run_benchmark_suite(selected_puzzles, heuristic="min_var", wave_mode=True, timeout=args.timeout)
        export_to_csv(res_wave, "mode_wave.csv")

        # 4. Vương Hạo (Wang's Algorithm): vuong_hao + step
        res_vh = run_benchmark_suite(selected_puzzles, heuristic="vuong_hao", wave_mode=False, timeout=args.timeout)
        export_to_csv(res_vh, "algo_vuong_hao.csv")

        # 5. Vương Hạo (Wang's Algorithm): vuong_hao + wave
        res_vh_wave = run_benchmark_suite(selected_puzzles, heuristic="vuong_hao", wave_mode=True, timeout=args.timeout)
        export_to_csv(res_vh_wave, "algo_vuong_hao_wave.csv")

        # Combine all for comprehensive analysis
        all_results = res_base + res_moms + res_wave + res_vh + res_vh_wave
        export_to_csv(all_results, "all_comparisons.csv")

        print("\n[SUCCESS] HOÀN TẤT TOÀN BỘ THỰC NGHIỆM!")
        print("Các tệp kết quả đã được lưu trong experiments/results/:")
        print("  - baseline_step.csv")
        print("  - heuristic_moms.csv")
        print("  - mode_wave.csv")
        print("  - algo_vuong_hao.csv")
        print("  - algo_vuong_hao_wave.csv")
        print("  - all_comparisons.csv")
        return

    # Single configuration run
    heuristics = ["min_var", "moms", "vuong_hao"] if args.heuristic == "all" else [args.heuristic]
    modes = [False, True] if args.mode == "all" else [args.mode == "wave"]

    collected = []
    for h in heuristics:
        for m in modes:
            res = run_benchmark_suite(selected_puzzles, heuristic=h, wave_mode=m, timeout=args.timeout)
            collected.extend(res)

    export_to_csv(collected, args.output)
    print(f"\n[SUCCESS] Đã ghi {len(collected)} kết quả ra: {args.output}")


if __name__ == "__main__":
    main()

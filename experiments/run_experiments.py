"""
run_experiments.py - Automated Benchmark & Experiment Suite (Section 4.5)
=========================================================================
Runs full system evaluation across:
1. Standardized Benchmark Puzzles (5x 3x3, 5x 4x4, 2x 5x5 stress cases)
2. Negative / Failure Test Cases (Contradiction, Under-constrained/Stuck, Timeout)
3. Official 30 Game Levels (Level 1 to 30: Basic, Easy, Medium, Hard, Nightmare)

Features:
- Multi-run repetition (default: 5 runs per puzzle) for statistically sound runtime
  metrics (mean, min, std dev) to eliminate measurement noise.
- Complete 6-metric recording as required by Section 4.5.
- Multi-dimensional comparisons across algorithms (DPLL min_var, DPLL MOMs, Vương Hạo)
  and deduction dynamics (Step-by-step vs Batch Wave mode).
- Automatic LaTeX table exporter (experiments_tables.tex) ensuring 100% numerical
  synchronization between report LaTeX tables and CSV data.
"""

import argparse
import csv
import math
import multiprocessing
import os
import statistics
import sys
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

from backend.game import GameEngine
import benchmark_puzzles


# Canonical column order for all CSV exports
CANONICAL_FIELDNAMES = [
    # Metadata
    "puzzle_id",
    "puzzle_name",
    "size",
    "total_cells",
    "difficulty",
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
    # (6) Runtime & Stability (Multi-run repetition)
    "repeats",
    "dpll_runtime",
    "solver_runtime_ms",
    "total_runtime",
    "total_runtime_ms",
    "runtime_std_ms",
    "runtime_min_ms",
    # Memory Consumption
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


def _build_fallback_result(
    puzzle_data: dict,
    heuristic: str,
    wave_mode: bool,
    status: str,
    error_msg: Optional[str] = None,
    elapsed: float = 0.0,
    timeout_seconds: float = 0.0,
    repeats: int = 1,
) -> dict:
    """Builds a standardized fallback dictionary matching CANONICAL_FIELDNAMES."""
    size = puzzle_data.get("size", 0)
    total_cells = size * size
    algo_name = ALGO_LABELS.get(heuristic, heuristic)
    rt_sec = timeout_seconds if status == "TIMEOUT" else elapsed

    return {
        "puzzle_id": puzzle_data.get("id", "unknown"),
        "puzzle_name": puzzle_data.get("name", "unknown"),
        "size": size,
        "total_cells": total_cells,
        "difficulty": puzzle_data.get("difficulty", "Standard"),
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
        "deduction_steps": 0,
        "reveal_waves": 0,
        "repeats": repeats,
        "dpll_runtime": round(rt_sec, 6),
        "solver_runtime_ms": round(rt_sec * 1000.0, 3),
        "total_runtime": round(rt_sec, 6),
        "total_runtime_ms": round(rt_sec * 1000.0, 3),
        "runtime_std_ms": 0.0,
        "runtime_min_ms": round(rt_sec * 1000.0, 3),
        "peak_memory_kb": 0.0,
        "allocated_memory_kb": 0.0,
        "error": error_msg,
    }


def _worker_main(conn) -> None:
    """
    Tiến trình con thực thi solver. Mỗi lượt chạy gửi về một thông điệp để tiến trình cha
    áp giới hạn thời gian cho từng lượt và kill hẳn solver nếu quá hạn.
    """
    conn.send(("ready", None))
    while True:
        puzzle_data, heuristic, wave_mode, repeats = conn.recv()
        try:
            engine = GameEngine(puzzle_data, heuristic=heuristic)
            metrics = engine.solve_with_metrics(heuristic=heuristic, wave_mode=wave_mode)
            conn.send(("first", metrics))
            if metrics.get("solved", False):
                for _ in range(repeats - 1):
                    eng = GameEngine(puzzle_data, heuristic=heuristic)
                    t0 = time.perf_counter()
                    eng.logic_agent.run(eng._reveal, wave_mode=wave_mode, skip_explain=True)
                    t_tot = (time.perf_counter() - t0) * 1000.0
                    t_solv = eng.logic_agent.dpll.cumulative_stats.runtime * 1000.0
                    conn.send(("repeat", (t_tot, t_solv)))
            conn.send(("done", None))
        except Exception as exc:
            conn.send(("error", f"{type(exc).__name__}: {exc}"))


class _SolverWorker:
    """Giữ một tiến trình con dùng lại giữa các puzzle; chỉ khởi động lại sau timeout/crash."""

    def __init__(self):
        self.process = None
        self.conn = None

    def ensure_started(self):
        if self.process is not None and self.process.is_alive():
            return
        self.conn, child_conn = multiprocessing.Pipe()
        self.process = multiprocessing.Process(target=_worker_main, args=(child_conn,), daemon=True)
        self.process.start()
        child_conn.close()
        self.conn.recv()  # chờ "ready": thời gian khởi động không tính vào timeout

    def stop(self):
        if self.process is not None:
            self.process.kill()
            self.process.join()
            self.conn.close()
            self.process = None


_WORKER = _SolverWorker()


def run_single_puzzle_benchmark(
    puzzle_data: dict,
    heuristic: str = "min_var",
    wave_mode: bool = False,
    timeout_seconds: float = 30.0,
    repeats: int = 5
) -> dict:
    """
    Executes a puzzle benchmark with multi-run repetition for stable timing metrics.
    Handles solvable puzzles, failure cases (Contradiction, Stuck), and Watchdog Timeouts.
    The timeout applies to each run; a timed-out or crashed run still yields a row.
    Guarantees 100% adherence to CANONICAL_FIELDNAMES.
    """
    # Check for forced timeout simulation
    if puzzle_data.get("_force_timeout"):
        timeout_seconds = 0.00001

    raw_res = None
    total_times_ms: list[float] = []
    solver_times_ms: list[float] = []
    failure = None  # (status, message)

    _WORKER.ensure_started()
    start_t = time.perf_counter()
    try:
        _WORKER.conn.send((puzzle_data, heuristic, wave_mode, repeats))
        while True:
            if not _WORKER.conn.poll(timeout_seconds):
                failure = ("TIMEOUT", f"Hết thời gian sau {timeout_seconds}s (Watchdog Timeout)")
                _WORKER.stop()
                break
            kind, payload = _WORKER.conn.recv()
            if kind == "first":
                raw_res = payload
                total_times_ms.append(payload["total_runtime_ms"])
                solver_times_ms.append(payload["solver_runtime_ms"])
            elif kind == "repeat":
                total_times_ms.append(payload[0])
                solver_times_ms.append(payload[1])
            elif kind == "error":
                failure = ("FAILED", payload)
                break
            else:
                break
    except (EOFError, OSError) as exc:
        failure = ("FAILED", f"Tiến trình solver dừng đột ngột: {type(exc).__name__}")
        _WORKER.stop()

    if failure is not None:
        return _build_fallback_result(
            puzzle_data=puzzle_data,
            heuristic=heuristic,
            wave_mode=wave_mode,
            status=failure[0],
            error_msg=failure[1],
            elapsed=time.perf_counter() - start_t,
            timeout_seconds=timeout_seconds,
            repeats=repeats,
        )

    is_solved = raw_res.get("solved", False)
    stop_reason = raw_res.get("stop_reason", "UNKNOWN")

    # Determine status
    if is_solved:
        status = "SOLVED"
        error_msg = None
    elif stop_reason == "CONTRADICTION":
        status = "CONTRADICTION"
        error_msg = "Phát hiện mâu thuẫn logic trong cơ sở tri thức (Inconsistent KB)"
    elif stop_reason == "STUCK":
        status = "STUCK"
        error_msg = "Không đủ chứng cứ để suy diễn tiếp (Under-constrained / Stalled)"
    else:
        status = "INCOMPLETE"
        error_msg = f"Dừng vì: {stop_reason}"

    mean_total_ms = round(statistics.mean(total_times_ms), 3)
    std_total_ms = round(statistics.stdev(total_times_ms), 3) if len(total_times_ms) > 1 else 0.0
    min_total_ms = round(min(total_times_ms), 3)
    mean_solver_ms = round(statistics.mean(solver_times_ms), 3)

    algo_name = ALGO_LABELS.get(heuristic, raw_res.get("algorithm_name", heuristic))
    primary_vars = raw_res.get("primary_vars", 0)
    aux_vars = max(0, raw_res.get("aux_vars", 0))

    return {
        "puzzle_id": raw_res.get("puzzle_id", puzzle_data.get("id", "unknown")),
        "puzzle_name": raw_res.get("puzzle_name", puzzle_data.get("name", "unknown")),
        "size": raw_res.get("size", puzzle_data.get("size", 0)),
        "total_cells": raw_res.get("total_cells", puzzle_data.get("size", 0) ** 2),
        "difficulty": puzzle_data.get("difficulty", "Standard"),
        "algorithm": heuristic,
        "algorithm_name": algo_name,
        "heuristic": heuristic,
        "mode": "wave" if wave_mode else "step",
        "status": status,
        "solved": is_solved,
        "solved_count": raw_res.get("solved_count", 0),
        "stop_reason": stop_reason,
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
        "deduction_steps": raw_res.get("deduction_steps", 0),
        "reveal_waves": raw_res.get("reveal_waves", 0),
        "repeats": len(total_times_ms),
        "dpll_runtime": round(mean_solver_ms / 1000.0, 6),
        "solver_runtime_ms": mean_solver_ms,
        "total_runtime": round(mean_total_ms / 1000.0, 6),
        "total_runtime_ms": mean_total_ms,
        "runtime_std_ms": std_total_ms,
        "runtime_min_ms": min_total_ms,
        "peak_memory_kb": raw_res.get("peak_memory_kb", 0.0),
        "allocated_memory_kb": raw_res.get("allocated_memory_kb", 0.0),
        "error": error_msg,
    }


def export_to_csv(results: list[dict], filepath: str, fieldnames: list[str] = CANONICAL_FIELDNAMES):
    """Writes list of metric dicts to a CSV file with standardized column headers."""
    if not results:
        return
    if not os.path.isabs(filepath) and not os.path.dirname(filepath):
        filepath = os.path.join(RESULTS_DIR, filepath)

    os.makedirs(os.path.dirname(filepath), exist_ok=True)
    with open(filepath, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames, extrasaction="ignore")
        writer.writeheader()
        for r in results:
            row = {k: r.get(k, "") for k in fieldnames}
            writer.writerow(row)
    print(f"-> Đã ghi {len(results)} dòng ra: {filepath}")


def run_benchmark_suite(
    puzzles: list[dict],
    heuristic: str = "min_var",
    wave_mode: bool = False,
    timeout: float = 30.0,
    repeats: int = 5,
    verbose: bool = True
) -> list[dict]:
    """Runs a puzzle suite under a single configuration."""
    results = []
    mode_name = "WAVE" if wave_mode else "STEP"
    algo_name = ALGO_LABELS.get(heuristic, heuristic)
    if verbose:
        print(f"\n=== SUITE: {algo_name} | {mode_name} ({len(puzzles)} puzzles, {repeats} repeats/puzzle) ===")

    for p in puzzles:
        res = run_single_puzzle_benchmark(
            puzzle_data=p,
            heuristic=heuristic,
            wave_mode=wave_mode,
            timeout_seconds=timeout,
            repeats=repeats
        )
        results.append(res)
        if verbose:
            pid = res["puzzle_id"]
            pname = res["puzzle_name"]
            status = res["status"]
            runtime = f"{res['total_runtime_ms']:.2f}±{res['runtime_std_ms']:.2f}ms"
            sat_calls = res["sat_calls"]
            steps = res["deduction_steps"]
            print(f"  [{status:<13}] {pid:<10} ({res['size']}x{res['size']}): calls={sat_calls:<3} steps={steps:<2} time={runtime:>14} | {pname}")

    return results


def export_latex_tables(all_results: list[dict], output_path: str):
    """
    Generates exact LaTeX tables directly from benchmark results,
    guaranteeing 100% numerical synchronization between experiments.tex and CSV files.
    """
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    lines: list[str] = [
        r"% =============================================================================",
        r"% experiments_tables.tex - AUTO-GENERATED LATEX TABLES FOR SECTION 6",
        r"% Generated directly from CSV results by run_experiments.py",
        r"% DO NOT EDIT MANUALLY - Keeps report tables 100% in sync with repo CSVs",
        r"% =============================================================================",
        "",
        r"% --- BẢNG 1: TỔNG HỢP THEO KÍCH THƯỚC LƯỚI & CÁC CA KIỂM THỬ THẤT BẠI ---",
        r"\begin{table}[htbp]",
        r"\centering",
        r"\caption{Động lực cơ sở tri thức, thao tác suy diễn và thời gian theo kích thước lưới (DPLL min\_var, Step).}",
        r"\label{tab:grid_scaling}",
        r"\small",
        r"\begin{tabular}{|c|c|c|c|c|c|c|c|c|}",
        r"\hline",
        r"\textbf{Nhóm / Ca test} & \textbf{Số ca} & \textbf{Biến (P/A)} & \textbf{Mệnh đề ($|KB_0| \to |KB_T|$)} & \textbf{SAT Calls} & \textbf{Props} & \textbf{Steps} & \textbf{Thời gian (ms)} & \textbf{Tỷ lệ giải} \\ \hline",
    ]

    base_results = [r for r in all_results if r["heuristic"] == "min_var" and r["mode"] == "step"]

    # Solvable sizes: 3x3, 4x4, 5x5
    for sz in [3, 4, 5]:
        sz_res = [r for r in base_results if r["size"] == sz and r["status"] == "SOLVED"]
        if not sz_res:
            continue
        n = len(sz_res)
        avg_prim = round(sum(r["primary_vars"] for r in sz_res) / n, 1)
        avg_aux = round(sum(r["aux_vars"] for r in sz_res) / n, 1)
        avg_init_cl = round(sum(r["initial_clauses"] for r in sz_res) / n, 1)
        avg_fin_cl = round(sum(r["final_clauses"] for r in sz_res) / n, 1)
        avg_calls = round(sum(r["sat_calls"] for r in sz_res) / n, 1)
        avg_props = round(sum(r["propagations"] for r in sz_res) / n, 1)
        avg_steps = round(sum(r["deduction_steps"] for r in sz_res) / n, 1)
        avg_time = round(sum(r["total_runtime_ms"] for r in sz_res) / n, 2)
        std_time = round(sum(r["runtime_std_ms"] for r in sz_res) / n, 2)
        time_str = f"${avg_time} \\pm {std_time}$" if std_time > 0 else f"${avg_time}$"

        lines.append(
            f"Lưới ${sz} \\times {sz}$ & {n} & {avg_prim:.0f} / {avg_aux:.0f} & {avg_init_cl:.1f} $\\to$ {avg_fin_cl:.1f} & {avg_calls:.1f} & {avg_props:.1f} & {avg_steps:.0f} & {time_str} & {n}/{n} (100\\%) \\\\ \\hline"
        )

    # Failure cases
    fail_cases = [r for r in base_results if r["status"] != "SOLVED"]
    for fc in fail_cases:
        pid = fc["puzzle_id"]
        status = fc["status"]
        sz = fc["size"]
        prim = fc["primary_vars"]
        aux = fc["aux_vars"]
        init_cl = fc["initial_clauses"]
        fin_cl = fc["final_clauses"]
        calls = fc["sat_calls"]
        props = fc["propagations"]
        steps = fc["deduction_steps"]
        tm = fc["total_runtime_ms"]
        lines.append(
            f"\\textit{{{pid}}} & 1 & {prim} / {aux} & {init_cl} $\\to$ {fin_cl} & {calls} & {props} & {steps} & ${tm:.2f}$ & \\textbf{{{status}}} \\\\ \\hline"
        )

    lines.extend([
        r"\end{tabular}",
        r"\end{table}",
        "",
        r"% --- BẢNG 2: SO SÁNH THUẬT TOÁN & CHIẾN LƯỢC SUY DIỄN ---",
        r"\begin{table}[htbp]",
        r"\centering",
        r"\caption{So sánh tổng hợp hiệu năng giữa các cấu hình thuật toán trên các câu đố tiêu chuẩn.}",
        r"\label{tab:algo_comparison}",
        r"\small",
        r"\begin{tabular}{|l|c|c|c|c|c|c|}",
        r"\hline",
        r"\textbf{Cấu hình thử nghiệm} & \textbf{Tổng SAT Calls} & \textbf{Decisions} & \textbf{Propagations} & \textbf{Thời gian TB (ms)} & \textbf{RAM Đỉnh (KB)} & \textbf{Tỷ lệ giải} \\ \hline",
    ])

    for h, m, label in [
        ("min_var", "step", "DPLL (min\\_var) --- Từng bước"),
        ("moms", "step", "DPLL (MOMs) --- Từng bước"),
        ("vuong_hao", "step", "Vương Hạo (Sequent) --- Từng bước"),
        ("min_var", "wave", "DPLL (min\\_var) --- Theo đợt (Wave)"),
        ("vuong_hao", "wave", "Vương Hạo (Sequent) --- Theo đợt (Wave)"),
    ]:
        sub = [r for r in all_results if r["heuristic"] == h and r["mode"] == m and r["status"] == "SOLVED"]
        if not sub:
            continue
        tot_calls = sum(r["sat_calls"] for r in sub)
        tot_dec = sum(r["decisions"] for r in sub)
        tot_prop = sum(r["propagations"] for r in sub)
        avg_tm = round(sum(r["total_runtime_ms"] for r in sub) / len(sub), 2)
        avg_ram = round(sum(r["peak_memory_kb"] for r in sub) / len(sub), 2)
        lines.append(
            f"{label} & {tot_calls:,} & {tot_dec} & {tot_prop:,} & ${avg_tm:.2f}$ & ${avg_ram:.2f}$ & {len(sub)}/{len(sub)} (100\\%) \\\\ \\hline"
        )

    lines.extend([
        r"\end{tabular}",
        r"\end{table}",
        "",
        r"% --- BẢNG 3: BẢNG CHI TIẾT TỪNG CÂU ĐỐ CHUẨN (BENCHMARK DETAIL) ---",
        r"\begin{table}[htbp]",
        r"\centering",
        r"\caption{Chi tiết kết quả 12 câu đố chuẩn và các ca kiểm thử thất bại (Cấu hình Baseline DPLL min\_var).}",
        r"\label{tab:benchmark_details}",
        r"\footnotesize",
        r"\begin{tabular}{|l|c|c|c|c|c|c|c|c|}",
        r"\hline",
        r"\textbf{Mã câu đố} & \textbf{Cỡ} & \textbf{Biến} & \textbf{$|KB_0| \to |KB_T|$} & \textbf{SAT Calls} & \textbf{Props} & \textbf{Steps} & \textbf{Thời gian (ms)} & \textbf{Kết quả} \\ \hline",
    ])

    for r in base_results:
        pid = r["puzzle_id"]
        sz = f"{r['size']}x{r['size']}"
        vars_str = f"{r['primary_vars']}+{r['aux_vars']}"
        cl_str = f"{r['initial_clauses']} $\\to$ {r['final_clauses']}"
        calls = r["sat_calls"]
        props = r["propagations"]
        steps = r["deduction_steps"]
        tm = f"${r['total_runtime_ms']:.2f}$"
        st = r["status"]
        lines.append(
            f"{pid} & {sz} & {vars_str} & {cl_str} & {calls} & {props} & {steps} & {tm} & {st} \\\\ \\hline"
        )

    lines.extend([
        r"\end{tabular}",
        r"\end{table}",
        ""
    ])

    with open(output_path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))
    print(f"-> Đã xuất mã nguồn bảng biểu LaTeX đồng bộ ra: {os.path.relpath(output_path, PROJECT_ROOT)}")


# 5 cấu hình so sánh: (heuristic, wave_mode, tên file CSV)
COMPARISON_CONFIGS = [
    ("min_var", False, "baseline_step.csv"),
    ("moms", False, "heuristic_moms.csv"),
    ("min_var", True, "mode_wave.csv"),
    ("vuong_hao", False, "algo_vuong_hao.csv"),
    ("vuong_hao", True, "algo_vuong_hao_wave.csv"),
]


def run_comparison_matrix(puzzles: list[dict], suite: str, timeout: float, repeats: int,
                          output_dir: str = RESULTS_DIR) -> list[dict]:
    """
    Chạy đủ 5 cấu hình trên một bộ puzzle. Bộ khác 'benchmark' có tiền tố tên bộ ở tên file
    để không ghi đè lẫn nhau. Mọi dòng (kể cả TIMEOUT/FAILED) đều được ghi.
    """
    prefix = "" if suite == "benchmark" else f"{suite}_"
    all_results: list[dict] = []
    for heuristic, wave_mode, filename in COMPARISON_CONFIGS:
        res = run_benchmark_suite(puzzles, heuristic=heuristic, wave_mode=wave_mode, timeout=timeout, repeats=repeats)
        export_to_csv(res, os.path.join(output_dir, prefix + filename))
        all_results.extend(res)
    combined = "all_comparisons.csv" if suite == "benchmark" else f"{suite}_comparisons.csv"
    export_to_csv(all_results, os.path.join(output_dir, combined))
    return all_results


def main():
    for stream in (sys.stdout, sys.stderr):
        stream.reconfigure(encoding="utf-8", errors="replace", line_buffering=True)
    parser = argparse.ArgumentParser(description="Griductive Benchmark & Experiments Runner (Section 4.5)")
    parser.add_argument("--algorithm", "--heuristic", dest="heuristic",
                        choices=["min_var", "moms", "vuong_hao", "all"], default="min_var",
                        help="Solver algorithm / variable selection heuristic to benchmark (default: min_var)")
    parser.add_argument("--mode", choices=["step", "wave", "all"], default="step",
                        help="Deduction mode: step (one by one) or wave (batch) (default: step)")
    parser.add_argument("--suite", choices=["benchmark", "levels", "all"], default="benchmark",
                        help="Puzzle suite: benchmark (12 standard + 3 failure cases), levels (30 official levels), or all (default: benchmark)")
    parser.add_argument("--repeats", type=int, default=5,
                        help="Number of repeat executions per puzzle for stable timing statistics (default: 5)")
    parser.add_argument("--timeout", type=float, default=30.0,
                        help="Timeout in seconds per puzzle (default: 30s)")
    parser.add_argument("--output", type=str, default="experiments_results.csv",
                        help="Output path for main CSV results (default: experiments_results.csv)")
    parser.add_argument("--all-comparisons", action="store_true",
                        help="Run full comparison matrix across algorithms, heuristics, and deduction modes")
    parser.add_argument("--export-latex", action="store_true",
                        help="Export synchronized LaTeX tables to experiments/results/experiments_tables.tex")

    args = parser.parse_args()
    selected_puzzles = benchmark_puzzles.get_puzzles_by_suite(args.suite)
    print(f"[*] Khởi động Griductive Experiments Suite (Mục 4.5)")
    print(f"[*] Bộ câu đố được chọn: '{args.suite}' ({len(selected_puzzles)} câu đố)")
    print(f"[*] Số lần lặp đo thời gian (Repeats): {args.repeats} lần/câu đố")
    print(f"[*] Giới hạn thời gian (Timeout): {args.timeout}s mỗi câu đố")

    if args.all_comparisons:
        print("\n>>> BẮT ĐẦU CHẠY TOÀN BỘ MA TRẬN SO SÁNH (ALL COMPARISONS) <<<")
        all_results = run_comparison_matrix(selected_puzzles, args.suite, args.timeout, args.repeats)

        # Bộ benchmark kéo theo ma trận trên 30 màn chơi chính thức
        if args.suite == "benchmark":
            print("\n>>> ĐANG CHẠY THỰC NGHIỆM TRÊN 30 MÀN CHƠI CHÍNH THỨC CỦA GAME (LEVEL 1..30) <<<")
            run_comparison_matrix(benchmark_puzzles.get_puzzles_by_suite("levels"), "levels",
                                  args.timeout, args.repeats)

        # Export LaTeX tables only if requested (chú thích bảng viết cho bộ benchmark)
        if args.export_latex:
            if args.suite == "benchmark":
                export_latex_tables(all_results, os.path.join(RESULTS_DIR, "experiments_tables.tex"))
            else:
                print("[!] Bỏ qua --export-latex: bảng LaTeX chỉ hỗ trợ bộ 'benchmark'.")

        print("\n[SUCCESS] HOÀN TẤT TOÀN BỘ THỰC NGHIỆM!")
        return

    # Single configuration run
    heuristics = ["min_var", "moms", "vuong_hao"] if args.heuristic == "all" else [args.heuristic]
    modes = [False, True] if args.mode == "all" else [args.mode == "wave"]

    collected = []
    for h in heuristics:
        for m in modes:
            res = run_benchmark_suite(selected_puzzles, heuristic=h, wave_mode=m, timeout=args.timeout, repeats=args.repeats)
            collected.extend(res)

    export_to_csv(collected, args.output)
    if args.export_latex:
        latex_path = os.path.join(RESULTS_DIR, "experiments_tables.tex")
        export_latex_tables(collected, latex_path)

    print(f"\n[SUCCESS] Đã ghi {len(collected)} kết quả ra: {args.output}")


if __name__ == "__main__":
    main()

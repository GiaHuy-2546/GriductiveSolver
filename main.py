"""
main.py - Khởi chạy Griductive trực tiếp trên máy cá nhân (Backend + Frontend)
=============================================================================
Cách chạy thông thường (chơi game trên trình duyệt):
    python main.py                  # Tự khởi động API + Web UI và mở trình duyệt
    python main.py --no-browser     # Khởi động server nhưng không tự mở trình duyệt

Chế độ demo suy diễn dòng lệnh (CLI):
    python main.py --cli [level_id | sample] [--wave] [--heuristic min_var|moms|vuong_hao] [--compare]
"""

from __future__ import annotations

import argparse
import os
import shutil
import signal
import socket
import subprocess
import sys
import time
import urllib.error
import urllib.request
import webbrowser
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent
FRONTEND_DIR = ROOT_DIR / "frontend"


def _is_port_open(host: str, port: int, timeout: float = 0.4) -> bool:
    """Kiểm tra một cổng TCP đã có dịch vụ lắng nghe hay chưa."""
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        sock.settimeout(timeout)
        return sock.connect_ex((host, port)) == 0


def _wait_for_http(url: str, proc: subprocess.Popen, timeout: float = 20.0) -> bool:
    """Chờ URL HTTP phản hồi 200 trong lúc kiểm tra tiến trình còn sống."""
    deadline = time.monotonic() + timeout
    while time.monotonic() < deadline:
        if proc.poll() is not None:
            return False
        try:
            with urllib.request.urlopen(url, timeout=1.0) as resp:
                if resp.status == 200:
                    return True
        except (urllib.error.URLError, TimeoutError, OSError):
            pass
        time.sleep(0.25)
    return False


def _wait_for_port(host: str, port: int, proc: subprocess.Popen, timeout: float = 20.0) -> bool:
    """Chờ cổng TCP mở trong lúc kiểm tra tiến trình còn sống."""
    deadline = time.monotonic() + timeout
    while time.monotonic() < deadline:
        if proc.poll() is not None:
            return False
        if _is_port_open(host, port):
            return True
        time.sleep(0.25)
    return False


def _terminate_process_tree(proc: subprocess.Popen | None) -> None:
    """Dừng gọn cả cây tiến trình con (tránh tiến trình Node/Vite chạy ngầm)."""
    if proc is None or proc.poll() is not None:
        return
    try:
        if os.name == "nt":
            subprocess.run(
                ["taskkill", "/F", "/T", "/PID", str(proc.pid)],
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
                check=False,
            )
        else:
            os.killpg(os.getpgid(proc.pid), signal.SIGTERM)
            proc.wait(timeout=5)
    except Exception:
        try:
            proc.kill()
        except Exception:
            pass


def run_local_app(backend_port: int = 8000, frontend_port: int = 5173, open_browser: bool = True) -> int:
    """Khởi động song song Backend (FastAPI) và Frontend (Vite) để chơi game cục bộ."""
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")

    npm_bin = shutil.which("npm.cmd" if os.name == "nt" else "npm") or shutil.which("npm")
    if not npm_bin:
        print("[LỖI] Không tìm thấy `npm`. Vui lòng cài đặt Node.js trước khi chạy giao diện web.")
        return 1

    if not FRONTEND_DIR.is_dir():
        print(f"[LỖI] Không tìm thấy thư mục frontend tại: {FRONTEND_DIR}")
        return 1

    if _is_port_open("127.0.0.1", backend_port):
        print(f"[LỖI] Cổng {backend_port} đang được sử dụng. Hãy tắt tiến trình cũ hoặc chọn `--backend-port`.")
        return 1
    if _is_port_open("127.0.0.1", frontend_port):
        print(f"[LỖI] Cổng {frontend_port} đang được sử dụng. Hãy tắt tiến trình cũ hoặc chọn `--frontend-port`.")
        return 1

    if not (FRONTEND_DIR / "node_modules").exists():
        print("[Setup] Chưa có frontend/node_modules — đang chạy `npm install`...")
        install_res = subprocess.run([npm_bin, "install"], cwd=str(FRONTEND_DIR))
        if install_res.returncode != 0:
            print("[LỖI] `npm install` thất bại.")
            return install_res.returncode

    creationflags = subprocess.CREATE_NEW_PROCESS_GROUP if os.name == "nt" else 0
    start_new_session = os.name != "nt"

    backend_proc: subprocess.Popen | None = None
    frontend_proc: subprocess.Popen | None = None

    try:
        print(f"[1/2] Đang khởi động Backend API trên http://127.0.0.1:{backend_port} ...")
        backend_proc = subprocess.Popen(
            [
                sys.executable, "-m", "uvicorn", "server:app",
                "--host", "127.0.0.1",
                "--port", str(backend_port),
            ],
            cwd=str(ROOT_DIR),
            creationflags=creationflags,
            start_new_session=start_new_session,
        )

        if not _wait_for_http(f"http://127.0.0.1:{backend_port}/api/health", backend_proc, timeout=20.0):
            print("[LỖI] Backend không thể khởi động hoặc phản hồi quá chậm.")
            return 1

        print(f"[2/2] Đang khởi động Frontend Web UI trên http://localhost:{frontend_port} ...")
        frontend_proc = subprocess.Popen(
            [npm_bin, "run", "dev", "--", "--port", str(frontend_port), "--strictPort"],
            cwd=str(FRONTEND_DIR),
            creationflags=creationflags,
            start_new_session=start_new_session,
        )

        if not _wait_for_port("127.0.0.1", frontend_port, frontend_proc, timeout=25.0):
            print("[LỖI] Frontend Vite không thể khởi động.")
            return 1

        game_url = f"http://localhost:{frontend_port}"
        print("\n" + "=" * 56)
        print("  GRIDUCTIVE ĐÃ SẴN SÀNG!")
        print(f"  - Giao diện game : {game_url}")
        print(f"  - API Swagger    : http://127.0.0.1:{backend_port}/docs")
        print("  Nhấn Ctrl+C tại cửa sổ này để dừng cả Backend & Frontend.")
        print("=" * 56 + "\n")

        if open_browser:
            webbrowser.open(game_url)

        while True:
            b_code = backend_proc.poll()
            f_code = frontend_proc.poll()
            if b_code is not None:
                print(f"[Cảnh báo] Backend đã dừng đột ngột (exit code {b_code}).")
                return b_code or 1
            if f_code is not None:
                print(f"[Cảnh báo] Frontend đã dừng đột ngột (exit code {f_code}).")
                return f_code or 1
            time.sleep(0.5)

    except KeyboardInterrupt:
        print("\nĐang tắt Backend và Frontend...")
        return 0
    finally:
        _terminate_process_tree(frontend_proc)
        _terminate_process_tree(backend_proc)


def _opposite(status):
    from backend.components.components import Status
    return Status.INNOCENT if status == Status.CRIMINAL else Status.CRIMINAL


def _load_puzzle_data(level_id: str) -> dict:
    from backend import levels
    from backend.game import get_sample_3x3_puzzle

    if level_id == "sample":
        return get_sample_3x3_puzzle()
    for lvl in levels.ALL_LEVELS:
        if lvl["id"] == level_id:
            return lvl
    raise SystemExit(
        f"Không có level '{level_id}'. Dùng: sample, "
        + ", ".join(l["id"] for l in levels.ALL_LEVELS)
    )


def _print_board(engine) -> None:
    print("\n--- BÀN CỜ HIỆN TẠI ---")
    size = engine.board.size
    for r in range(size):
        row_str = []
        for c in range(size):
            coord = engine.board.to_coord(r, c)
            cell = engine.board.cells[coord]
            if cell.is_revealed:
                row_str.append(f"[{coord}] {cell.get_name()[:6]:<6} ({cell.proved_status.value[:4]})")
            else:
                row_str.append(f"[{coord}] {cell.get_name()[:6]:<6} (????)")
        print("  |  ".join(row_str))
    print("Trạng thái:", "ĐÃ HOÀN THÀNH!" if engine.is_game_won() else "Đang chơi")


def _print_comparison_table(comparison: dict) -> None:
    results = comparison["results"]
    print(
        f"\n=== SO SÁNH THUẬT TOÁN: {comparison['puzzle_name']} ({comparison['size']}x{comparison['size']}) "
        f"| mode={comparison['mode']} ==="
    )
    header = f"{'Tiêu chí':<32}" + "".join(f"{r['algorithm_name']:>15}" for r in results)
    print(header)
    print("-" * len(header))

    rows = [
        ("Trạng thái dừng", lambda r: r["stop_reason"]),
        ("Số bước suy diễn (steps)", lambda r: str(r["deduction_steps"])),
        ("Số đợt lật bài (waves)", lambda r: str(r["reveal_waves"])),
        ("Số lần gọi SAT (queries)", lambda r: str(r["sat_calls"])),
        ("Thời gian tổng (ms)", lambda r: f"{r['total_runtime_ms']:.3f}"),
        ("Thời gian solver thuần (ms)", lambda r: f"{r['solver_runtime_ms']:.3f}"),
        ("Bộ nhớ đỉnh (KB)", lambda r: f"{r['peak_memory_kb']:.2f}"),
        ("Bộ nhớ cấp phát ròng (KB)", lambda r: f"{r['allocated_memory_kb']:.2f}"),
        ("Decisions / Tách nhánh", lambda r: str(r["decisions"])),
        ("Propagations / Chuyển vế", lambda r: str(r["propagations"])),
        ("Backtracks / Đóng nhánh", lambda r: str(r["backtracks"])),
        ("Tổng thao tác nội tại", lambda r: str(r["total_operations"])),
        ("Thao tác TB / mỗi truy vấn", lambda r: f"{r['avg_ops_per_query']:.2f}"),
        ("Số biến (chính / phụ)", lambda r: f"{r['primary_vars']} / {r['aux_vars']}"),
        ("Mệnh đề CNF (đầu / cuối)", lambda r: f"{r['initial_clauses']} / {r['final_clauses']}"),
    ]
    for label, fmt in rows:
        print(f"{label:<32}" + "".join(f"{fmt(r):>15}" for r in results))

    print("-" * len(header))
    s = comparison["summary"]
    print(f"Nhanh nhất        : {s['fastest_solver']}")
    print(f"Ít bộ nhớ nhất    : {s['lowest_memory']}")
    print(f"Ít thao tác nhất  : {s['fewest_operations']}")
    print(f"Đồng nhất đáp án  : {'CÓ' if comparison['consistent_verdicts'] else 'KHÔNG'}")


def run_cli_demo(argv: list[str]) -> int:
    """Chế độ chạy demo phân tích và trace thuật toán trên terminal."""
    from backend.components.components import Classification, Status
    from backend.game import GameEngine
    from backend.level_check import count_solutions

    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")

    parser = argparse.ArgumentParser(description="Griductive Solver - demo dòng lệnh")
    parser.add_argument("level", nargs="?", default="level_1_3x3")
    parser.add_argument("--wave", action="store_true", help="Lật tất cả ô bị ép buộc trong mỗi đợt")
    parser.add_argument("--heuristic", choices=["min_var", "moms", "vuong_hao"], default="min_var")
    parser.add_argument("--compare", action="store_true", help="So sánh DPLL và Vương Hạo trên bài toán")
    args = parser.parse_args(argv)

    puzzle = _load_puzzle_data(args.level)
    if args.compare:
        engine = GameEngine(puzzle)
        comparison = engine.compare_algorithms(wave_mode=args.wave)
        _print_comparison_table(comparison)
        return 0 if comparison["consistent_verdicts"] else 1

    engine = GameEngine(puzzle, heuristic=args.heuristic)
    agent = engine.logic_agent
    name = puzzle.get("name", args.level)

    print(
        f"=== {name} ({engine.board.size}x{engine.board.size}) | heuristic={args.heuristic} | "
        f"mode={'wave' if args.wave else 'step'} ==="
    )
    _print_board(engine)

    count, _ = count_solutions(puzzle, limit=2)
    print(
        f"\n[Uniqueness] Số đáp án thỏa toàn bộ clue + thẻ mở sẵn: {'2+' if count >= 2 else count} "
        f"-> {'DUY NHẤT' if count == 1 else 'KHÔNG hợp lệ'}"
    )

    classification = agent.classify_all()
    print("\n[Phân loại ô úp từ tri thức công khai]")
    print("  " + ", ".join(f"{c}={v.value}" for c, v in classification.items()))

    hint = engine.get_hint()
    if hint:
        print(f"\n[Hint] {hint['name']} ({hint['coord']}) là {hint['status'].value}")
        print(f"       Clue giúp suy ra: {hint['clue_ids']} -> {hint['reason']}")
        print(f"       Ô được highlight: {hint['highlight_cells']}")
    else:
        print("\n[Hint] Không còn ô nào chứng minh được.")

    unknown = next((c for c, v in classification.items() if v == Classification.UNKNOWN), None)
    if unknown:
        res, msg = engine.submit_verdict(unknown, Status.CRIMINAL)
        print(f"\n[Thử đoán {unknown}] {res.value}: {msg}")
    forced = next(
        ((c, v) for c, v in classification.items() if v in (Classification.CRIMINAL, Classification.INNOCENT)),
        None,
    )
    if forced:
        coord, cls = forced
        res, msg = engine.submit_verdict(coord, _opposite(Status(cls.value)))
        print(f"[Thử phán ngược {coord}] {res.value}: {msg}")

    print("\n[Trace suy diễn của Logic Agent]")
    run = engine.auto_solve_with_trace(wave_mode=args.wave)
    for t in run.steps:
        print(f"  Bước {t.step} (đợt {t.wave}) | {t.coord} -> {t.conclusion.value} | KB={t.kb_clauses} mệnh đề")
        print(f"    clue dùng : {[c['id'] for c in t.clues_used]}")
        print("    truy vấn  : " + "; ".join(f"{q['query']} = {q['result']}" for q in t.queries))
        if t.new_clue:
            print(f"    clue mới  : {t.new_clue['id']} - {t.new_clue['description']}")
    print(f"\n[Lý do dừng] {run.stop_reason.value}")
    if run.stop_reason.value != "SOLVED":
        unresolved = {c: v.value for c, v in run.final_classification.items()}
        print(f"  Các ô còn lại: {unresolved}")
    _print_board(engine)

    metrics = GameEngine(puzzle, heuristic=args.heuristic).solve_with_metrics(
        heuristic=args.heuristic, wave_mode=args.wave
    )
    print("\n[Chỉ số]")
    print(f"  biến chính/phụ        : {metrics['primary_vars']}/{metrics['aux_vars']}")
    print(
        f"  mệnh đề CNF           : đầu {metrics['initial_clauses']}, cuối {metrics['final_clauses']}, "
        f"TB {metrics['avg_clauses']}"
    )
    print(f"  số lần gọi SAT        : {metrics['sat_calls']}")
    print(f"  decisions/propagations/backtracks: {metrics['decisions']}/{metrics['propagations']}/{metrics['backtracks']}")
    print(f"  bước suy diễn/đợt lật : {metrics['deduction_steps']}/{metrics['reveal_waves']}")
    print(f"  thời gian chạy        : {metrics['total_runtime']}s")
    return 0 if run.stop_reason.value == "SOLVED" else 1


def main(argv: list[str] | None = None) -> int:
    raw_argv = list(sys.argv[1:] if argv is None else argv)
    if "--cli" in raw_argv:
        cli_argv = [arg for arg in raw_argv if arg != "--cli"]
        return run_cli_demo(cli_argv)

    parser = argparse.ArgumentParser(description="Khởi chạy Griductive trực tiếp trên máy cá nhân")
    parser.add_argument("--backend-port", type=int, default=8000, help="Cổng cho FastAPI backend (mặc định: 8000)")
    parser.add_argument("--frontend-port", type=int, default=5173, help="Cổng cho Vite frontend (mặc định: 5173)")
    parser.add_argument("--no-browser", action="store_true", help="Không tự động mở trình duyệt")
    parser.add_argument("--cli", action="store_true", help="Chạy chế độ demo suy diễn trên terminal")
    args = parser.parse_args(raw_argv)

    return run_local_app(
        backend_port=args.backend_port,
        frontend_port=args.frontend_port,
        open_browser=not args.no_browser,
    )


if __name__ == "__main__":
    sys.exit(main())

"""
main.py - Khởi chạy Griductive trực tiếp trên máy cá nhân (Backend + Frontend)
=============================================================================
Cách chạy:
    python main.py                  # Tự khởi động API + Web UI và mở trình duyệt
    python main.py --no-browser     # Khởi động server nhưng không tự mở trình duyệt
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


def _is_port_open(port: int, timeout: float = 0.4) -> bool:
    """Kiểm tra một cổng TCP trên localhost (cả IPv4 lẫn IPv6) đã mở hay chưa."""
    for host in ("127.0.0.1", "::1"):
        try:
            with socket.create_connection((host, port), timeout=timeout):
                return True
        except OSError:
            pass
    return False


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


def _wait_for_port(port: int, proc: subprocess.Popen, timeout: float = 20.0) -> bool:
    """Chờ cổng TCP mở trong lúc kiểm tra tiến trình còn sống."""
    deadline = time.monotonic() + timeout
    while time.monotonic() < deadline:
        if proc.poll() is not None:
            return False
        if _is_port_open(port):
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
        sys.stdout.reconfigure(encoding="utf-8", line_buffering=True)

    npm_bin = shutil.which("npm.cmd" if os.name == "nt" else "npm") or shutil.which("npm")
    if not npm_bin:
        print("[LỖI] Không tìm thấy `npm`. Vui lòng cài đặt Node.js trước khi chạy giao diện web.")
        return 1

    if not FRONTEND_DIR.is_dir():
        print(f"[LỖI] Không tìm thấy thư mục frontend tại: {FRONTEND_DIR}")
        return 1

    if _is_port_open(backend_port):
        print(f"[LỖI] Cổng {backend_port} đang được sử dụng. Hãy tắt tiến trình cũ hoặc chọn `--backend-port`.")
        return 1
    if _is_port_open(frontend_port):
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

        if not _wait_for_port(frontend_port, frontend_proc, timeout=25.0):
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


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Khởi chạy Griductive trực tiếp trên máy cá nhân")
    parser.add_argument("--backend-port", type=int, default=8000, help="Cổng cho FastAPI backend (mặc định: 8000)")
    parser.add_argument("--frontend-port", type=int, default=5173, help="Cổng cho Vite frontend (mặc định: 5173)")
    parser.add_argument("--no-browser", action="store_true", help="Không tự động mở trình duyệt")
    args = parser.parse_args(argv)

    return run_local_app(
        backend_port=args.backend_port,
        frontend_port=args.frontend_port,
        open_browser=not args.no_browser,
    )


if __name__ == "__main__":
    sys.exit(main())

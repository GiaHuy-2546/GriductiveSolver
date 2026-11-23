"""
main.py - Demo dòng lệnh của Griductive Solver (Phần 4.1 - 4.4)
==============================================================
Cách chạy:
    python main.py [level_id | sample] [--wave] [--heuristic min_var|moms|vuong_hao] [--compare]
Ví dụ:
    python main.py                      # level_1_3x3
    python main.py level_3_5x5 --wave   # giải theo từng đợt lật bài

Các bước demo:
1. Trạng thái bàn cờ ban đầu và kiểm tra tính duy nhất của đáp án.
2. Phân loại mọi ô úp (CRIMINAL / INNOCENT / UNKNOWN) và Hint kèm clue liên quan.
3. Từ chối NOT_PROVABLE và CONTRADICTED (không lật thẻ).
4. Logic Agent tự giải: in trace từng bước (clue dùng, truy vấn SAT, verdict, clue mới).
5. Lý do dừng và các chỉ số (biến, mệnh đề, số lần gọi SAT, decisions, propagations, backtracks).
"""

import argparse
import sys

import puzzles
from backend.Components.components import Classification, Status
from game import GameEngine, get_sample_3x3_puzzle
from level_check import count_solutions


def print_board(engine: GameEngine):
    """In trạng thái công khai của bàn cờ đơn giản ra màn hình."""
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


def load_puzzle_data(level_id: str) -> dict:
    if level_id == "sample":
        return get_sample_3x3_puzzle()
    for lvl in puzzles.ALL_LEVELS:
        if lvl["id"] == level_id:
            return lvl
    raise SystemExit(f"Không có level '{level_id}'. Dùng: sample, " + ", ".join(l["id"] for l in puzzles.ALL_LEVELS))


def opposite(status: Status) -> Status:
    return Status.INNOCENT if status == Status.CRIMINAL else Status.CRIMINAL


def print_comparison_table(comparison: dict):
    """In bảng so sánh DPLL và Thuật giải Vương Hạo trên cùng một bài toán."""
    results = comparison["results"]
    print(f"\n=== SO SÁNH THUẬT TOÁN: {comparison['puzzle_name']} ({comparison['size']}x{comparison['size']}) "
          f"| mode={comparison['mode']} ===")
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


def main(argv=None):
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(description="Griductive Solver - demo dòng lệnh")
    parser.add_argument("level", nargs="?", default="level_1_3x3")
    parser.add_argument("--wave", action="store_true", help="Lật tất cả ô bị ép buộc trong mỗi đợt")
    parser.add_argument("--heuristic", choices=["min_var", "moms", "vuong_hao"], default="min_var")
    parser.add_argument("--compare", action="store_true", help="So sánh DPLL và Vương Hạo trên bài toán")
    args = parser.parse_args(argv)

    puzzle = load_puzzle_data(args.level)
    if args.compare:
        engine = GameEngine(puzzle)
        comparison = engine.compare_algorithms(wave_mode=args.wave)
        print_comparison_table(comparison)
        return 0 if comparison["consistent_verdicts"] else 1
    engine = GameEngine(puzzle, heuristic=args.heuristic)
    agent = engine.logic_agent
    name = puzzle.get("name", args.level)

    print(f"=== {name} ({engine.board.size}x{engine.board.size}) | heuristic={args.heuristic} | "
          f"mode={'wave' if args.wave else 'step'} ===")
    print_board(engine)

    count, _ = count_solutions(puzzle, limit=2)
    print(f"\n[Uniqueness] Số đáp án thỏa toàn bộ clue + thẻ mở sẵn: {'2+' if count >= 2 else count} "
          f"-> {'DUY NHẤT' if count == 1 else 'KHÔNG hợp lệ'}")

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
    forced = next(((c, v) for c, v in classification.items()
                   if v in (Classification.CRIMINAL, Classification.INNOCENT)), None)
    if forced:
        coord, cls = forced
        res, msg = engine.submit_verdict(coord, opposite(Status(cls.value)))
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
    print_board(engine)

    metrics = GameEngine(puzzle, heuristic=args.heuristic).solve_with_metrics(
        heuristic=args.heuristic, wave_mode=args.wave)
    print("\n[Chỉ số]")
    print(f"  biến chính/phụ        : {metrics['primary_vars']}/{metrics['aux_vars']}")
    print(f"  mệnh đề CNF           : đầu {metrics['initial_clauses']}, cuối {metrics['final_clauses']}, "
          f"TB {metrics['avg_clauses']}")
    print(f"  số lần gọi SAT        : {metrics['sat_calls']}")
    print(f"  decisions/propagations/backtracks: {metrics['decisions']}/{metrics['propagations']}/{metrics['backtracks']}")
    print(f"  bước suy diễn/đợt lật : {metrics['deduction_steps']}/{metrics['reveal_waves']}")
    print(f"  thời gian chạy        : {metrics['total_runtime']}s")
    return 0 if run.stop_reason.value == "SOLVED" else 1


if __name__ == "__main__":
    sys.exit(main())

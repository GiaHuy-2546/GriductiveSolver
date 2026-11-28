"""
level_check.py - Kiểm tra chất lượng màn chơi (Mục 4.4)
=======================================================
Với mỗi puzzle kiểm tra:
0. valid             : mọi clue hợp lệ (tham số, vùng tham chiếu) - xem CNFEncoder.validate_clue.
1. unique            : toàn bộ clue + các thẻ mở sẵn chỉ cho đúng 1 đáp án.
                       (Thẻ mở sẵn là một phần của câu đố; nếu chỉ tính clue thì phần lớn
                        puzzle có >= 2 đáp án - xem cột clues_only.)
2. matches_hidden    : đáp án duy nhất đó trùng đáp án ẩn trong dữ liệu puzzle.
3. no_guess_solvable : Logic Agent giải xong chỉ bằng suy diễn (stop_reason == SOLVED).

Chạy:  python -m backend.level_check [--bench] [--hard]   (mọi level + puzzle mẫu; --bench thêm puzzle benchmark;
       --hard thêm cột hard = số clue trung bình cần ghép ở bước dễ nhất, 1.0 = luôn đủ 1 clue)
Mã thoát 1 nếu có màn không đạt.
"""

import os
import sys

PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)

from backend import levels as puzzles
from backend import solver
from backend.components.components import ClueValidationError, Status
from backend.game import GameEngine, get_sample_3x3_puzzle


def count_solutions(puzzle: dict, limit: int = 2,
                    include_givens: bool = True) -> tuple[int, list[dict[str, bool]]]:
    """
    Đếm số đáp án (tối đa `limit`) thỏa MỌI clue của puzzle (kể cả clue chưa lật)
    và (nếu include_givens) các thẻ mở sẵn. Dùng DPLL + blocking clause.
    Trả (số đáp án, danh sách đáp án).
    """
    engine = GameEngine(puzzle)
    encoder = engine.logic_agent.encoder
    clauses: list[list[int]] = []
    for cell in engine.board.cells.values():
        clauses.extend(encoder.encode_clue(cell.clue))
        if include_givens and cell.is_revealed:
            var = encoder.coord_to_var[cell.coord]
            clauses.append([var] if cell.hidden_status == Status.CRIMINAL else [-var])

    n = encoder.num_primary_vars
    solutions: list[dict[str, bool]] = []
    while len(solutions) < limit:
        sat, assignment, _ = solver.dpll_solve(clauses, n)
        if not sat or assignment is None:
            break
        model = {v: assignment.get(v, False) for v in range(1, n + 1)}
        solutions.append({encoder.var_to_coord[v]: val for v, val in model.items()})
        clauses.append([-v if val else v for v, val in model.items()])  # chặn đáp án vừa tìm
    return len(solutions), solutions


def check_level(puzzle: dict) -> dict:
    """Kiểm tra một puzzle, trả dict kết quả (xem docstring đầu file)."""
    try:
        GameEngine(puzzle)
    except ClueValidationError as exc:
        return {"id": puzzle.get("id", "sample"), "valid": False, "error": str(exc),
                "solutions": "-", "clues_only": "-", "unique": False, "matches_hidden": False,
                "no_guess_solvable": False, "stop_reason": "-", "stuck_at": []}
    count, solutions = count_solutions(puzzle, limit=2)
    clues_only, _ = count_solutions(puzzle, limit=2, include_givens=False)
    hidden = {c["coord"]: c["status"] == Status.CRIMINAL for c in puzzle["cells"]}
    matches = count >= 1 and solutions[0] == hidden

    engine = GameEngine(puzzle)
    run = engine.auto_solve_with_trace()
    stuck_at = [c for c, v in run.final_classification.items() if v.value == "UNKNOWN"]

    return {
        "id": puzzle.get("id", "sample"),
        "valid": True,
        "error": "",
        "solutions": f"{count}+" if count >= 2 else str(count),
        "clues_only": f"{clues_only}+" if clues_only >= 2 else str(clues_only),
        "unique": count == 1,
        "matches_hidden": matches and count == 1,
        "no_guess_solvable": run.stop_reason.value == "SOLVED",
        "stop_reason": run.stop_reason.value,
        "stuck_at": stuck_at,
    }


def _support_cells(engine: GameEngine, support: list) -> int:
    """Số ô chưa biết (distinct) mà các clue trong tập hỗ trợ tham chiếu (COMPARE: cả hai nhóm hàng xóm)."""
    cells: set[str] = set()
    for clue in support:
        cells.update(clue.referenced_cells)
        for group in clue.params.get("groups", []):
            cells.update(group)
    return sum(1 for c in cells if not engine.board.cells[c].is_revealed)


def hardness(puzzle: dict) -> dict:
    """
    Độ khó theo cách người chơi giải: ở mỗi bước chọn ô dễ nhất trong các ô đang bị ép buộc.
    - mean_easiest: số clue tối thiểu (trung bình) cần ghép lại để suy ra ô dễ nhất ở mỗi bước (1.0 = luôn đủ 1 clue).
    - ge2 / n3: tỉ lệ bước cần >= 2 clue / số bước cần >= 3 clue.
    - mean_width: trung bình số ô cùng lúc bị ép buộc (càng ít càng ít lựa chọn -> khó hơn).
    - cells3 / max_cells: với các bước cần >= 3 clue, số ô CHƯA biết (distinct) mà tập clue tối thiểu nhắc tới,
      trung bình / lớn nhất (0 nếu không có bước nào). Càng nhiều ô, người chơi càng phải cân nhắc nhiều.
    """
    engine = GameEngine(puzzle)
    agent = engine.logic_agent
    easiest: list[int] = []
    width: list[int] = []
    cells3: list[int] = []
    while True:
        forced = agent.find_forced_verdicts()
        if not forced:
            break
        expl = {(c, s): agent.explain(c, s) for c, s in forced}
        sizes = sorted((max(1, len(expl[(c, s)])), c, s) for c, s in forced)
        easiest.append(sizes[0][0])
        if sizes[0][0] >= 3:
            cells3.append(_support_cells(engine, expl[(sizes[0][1], sizes[0][2])]))
        width.append(len(forced))
        engine.submit_verdict(sizes[0][1], sizes[0][2])
    if not easiest:
        return {"mean_easiest": 0.0, "ge2": 0.0, "n3": 0, "mean_width": 0.0, "steps": 0,
                "cells3": 0.0, "max_cells": 0}
    return {"mean_easiest": round(sum(easiest) / len(easiest), 2),
            "ge2": round(sum(1 for e in easiest if e >= 2) / len(easiest), 2),
            "n3": sum(1 for e in easiest if e >= 3),
            "mean_width": round(sum(width) / len(width), 2), "steps": len(easiest),
            "cells3": round(sum(cells3) / len(cells3), 1) if cells3 else 0.0,
            "max_cells": max(cells3, default=0)}


def _hard_cols(puzzle: dict) -> str:
    h = hardness(puzzle)
    return f"{h['mean_easiest']} {h['ge2']} {h['n3']} {h['mean_width']} {h['cells3']}/{h['max_cells']}"


def main() -> int:
    targets = list(puzzles.ALL_LEVELS) + [get_sample_3x3_puzzle()]
    if "--bench" in sys.argv:  # thêm các puzzle benchmark của experiments/
        sys.path.insert(0, os.path.join(PROJECT_ROOT, "experiments"))
        import benchmark_puzzles
        targets += benchmark_puzzles.get_all_benchmark_puzzles()
    show_hard = "--hard" in sys.argv   # thêm cột độ khó (chậm hơn: tính tập clue tối thiểu mỗi bước)
    ok = True
    print(f"{'level':<16}{'valid':<7}{'solutions':<11}{'clues_only':<12}{'unique':<8}{'matches':<9}{'no-guess':<10}{'hard (mean ge2 n3 width cells3/max)':<36}stop  stuck_at")
    for puzzle in targets:
        r = check_level(puzzle)
        passed = r["valid"] and r["unique"] and r["matches_hidden"] and r["no_guess_solvable"]
        ok = ok and passed
        print(f"{r['id']:<16}{str(r['valid']):<7}{r['solutions']:<11}{r['clues_only']:<12}{str(r['unique']):<8}{str(r['matches_hidden']):<9}"
              f"{str(r['no_guess_solvable']):<10}{(_hard_cols(puzzle) if passed and show_hard else "-")!s:<36}{r['stop_reason']}  {','.join(r['stuck_at']) or '-'}"
              f"{'' if passed else '   <-- FAIL ' + r['error']}")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())

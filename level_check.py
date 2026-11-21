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

Chạy:  python level_check.py [--bench]   (mọi level + puzzle mẫu; --bench thêm puzzle benchmark)
Mã thoát 1 nếu có màn không đạt.
"""

import sys

import puzzles
import solver
from backend.Components.components import ClueValidationError, Status
from game import GameEngine, get_sample_3x3_puzzle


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


def main() -> int:
    targets = list(puzzles.ALL_LEVELS) + [get_sample_3x3_puzzle()]
    if "--bench" in sys.argv:  # thêm các puzzle benchmark của experiments/
        sys.path.insert(0, "experiments")
        import benchmark_puzzles
        targets += benchmark_puzzles.get_all_benchmark_puzzles()
    ok = True
    print(f"{'level':<16}{'valid':<7}{'solutions':<11}{'clues_only':<12}{'unique':<8}{'matches':<9}{'no-guess':<10}stop  stuck_at")
    for puzzle in targets:
        r = check_level(puzzle)
        passed = r["valid"] and r["unique"] and r["matches_hidden"] and r["no_guess_solvable"]
        ok = ok and passed
        print(f"{r['id']:<16}{str(r['valid']):<7}{r['solutions']:<11}{r['clues_only']:<12}{str(r['unique']):<8}{str(r['matches_hidden']):<9}"
              f"{str(r['no_guess_solvable']):<10}{r['stop_reason']}  {','.join(r['stuck_at']) or '-'}"
              f"{'' if passed else '   <-- FAIL ' + r['error']}")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())

"""
solver.py - Các hàm giả lập và khung làm việc cho Phần 4.2 và Phần 4.3
======================================================================
File này chứa khung định nghĩa và đánh dấu các vị trí TODO cần cài đặt:
- Phần 4.2: Tự động biểu diễn logic và mã hóa CNF
- Phần 4.3: DPLL SAT Solver
Kèm theo một hàm mock đơn giản để test gameplay 4.1 khi chưa làm 4.2 & 4.3.
"""


from dataclasses import dataclass
import time
from typing import Optional


# =============================================================================
# PHẦN 4.2: TỰ ĐỘNG BIỂU DIỄN LOGIC VÀ MÃ HÓA CNF (10 ĐIỂM)
# =============================================================================

def create_variable_map(coords: list[str]) -> tuple[dict[str, int], dict[int, str]]:
    """
    TODO [4.2]: Tạo ánh xạ tất định giữa nhân vật/tọa độ và biến mệnh đề C_i.
    Ví dụ: A1 -> 1, B1 -> 2, ..., C3 -> 9.
    """
    # TODO: Cài đặt tạo map biến ở đây
    sorted_coords = sorted(coords)
    coord_to_var = {c: i + 1 for i, c in enumerate(sorted_coords)}
    var_to_coord = {i + 1: c for i, c in enumerate(sorted_coords)}
    return coord_to_var, var_to_coord


def clue_to_cnf(clue_type: str, params: dict, region_vars: list[int]) -> list[list[int]]:
    """
    TODO [4.2]: Chuyển đổi 6 mẫu clue cốt lõi sang mệnh đề dạng hội CNF:
    - FACT:      C_i hoặc ~C_i
    - SAME:      C_i <-> C_j
    - DIFFERENT: C_i xor C_j
    - EXACTLY:   sum(C_i) == k
    - AT_LEAST:  sum(C_i) >= k
    - AT_MOST:   sum(C_i) <= k
    """
    # TODO: [4.2] Sinh viên tự cài đặt thuật toán mã hóa CNF ở đây
    pass


def evaluate_clue_semantically(clue_type: str, params: dict, region_coords: list[str], assignment: dict[str, bool]) -> bool:
    """
    TODO [4.2]: Đánh giá ngữ nghĩa trực tiếp (semantic evaluator).
    Cho một phép gán hoàn chỉnh, trả về True/False mà KHÔNG gọi bộ mã hóa CNF.
    """
    # TODO: [4.2] Sinh viên tự cài đặt bộ đánh giá ngữ nghĩa trực tiếp ở đây
    pass


def build_kb(revealed_clues: list, proved_statuses: dict, var_map: dict) -> list[list[int]]:
    """
    TODO [4.2]: Xây dựng KB_t = CNF(revealed clues) & (unit clauses cho proved verdicts).
    """
    # TODO: [4.2] Xây dựng tập mệnh đề CNF hoàn chỉnh ở đây
    pass


# =============================================================================
# PHẦN 4.3: DPLL SAT SOLVER (10 ĐIỂM)
# =============================================================================

@dataclass
class SolverStats:
    """
    Lưu trữ các thông số (metrics) khi chạy DPLL SAT Solver:
    - decisions: số lần chọn biến phân nhánh (branching)
    - propagations: số lần lan truyền đơn vị (unit propagation)
    - backtracks: số lần quay lui khi nhánh thử nghiệm thất bại (UNSAT)
    - runtime: thời gian thực thi (giây), đo bằng time.perf_counter()
    """
    decisions: int = 0
    propagations: int = 0
    backtracks: int = 0
    runtime: float = 0.0


def simplify_clauses(clauses: list[list[int]], literal: int) -> Optional[list[list[int]]]:
    """
    Rút gọn tập mệnh đề khi gán `literal` = True:
    - Xóa mọi mệnh đề chứa `literal` (đã thỏa mãn).
    - Xóa `-literal` khỏi mọi mệnh đề chứa `-literal`.
    - Nếu xuất hiện mệnh đề rỗng [] -> Phát hiện mâu thuẫn (Conflict), trả về None.
    """
    neg_literal = -literal
    new_clauses: list[list[int]] = []

    for clause in clauses:
        if literal in clause:
            # Mệnh đề đã True -> bỏ qua (xóa khỏi tập mệnh đề)
            continue
        if neg_literal in clause:
            reduced = [lit for lit in clause if lit != neg_literal]
            if len(reduced) == 0:
                # Conflict Detection: mệnh đề rỗng [] -> vô nghiệm
                return None
            new_clauses.append(reduced)
        else:
            new_clauses.append(clause)

    return new_clauses


def unit_propagate(
    clauses: list[list[int]],
    assignment: dict[int, bool],
    stats: SolverStats
) -> tuple[Optional[list[list[int]]], dict[int, bool]]:
    """
    (1) Unit Propagation & (2) Conflict Detection:
    Lặp cho đến khi không còn mệnh đề đơn (unit clause [L]) nào trong tập mệnh đề:
    - Phát hiện mâu thuẫn nếu có mệnh đề rỗng [].
    - Khi gặp unit clause [L], gán biến tương ứng sao cho L = True,
      tăng stats.propagations += 1, và rút gọn tập mệnh đề.
    """
    current_clauses = [list(c) for c in clauses]
    current_assignment = assignment.copy()

    # Kiểm tra ngay nếu ban đầu đã có mệnh đề rỗng
    if any(len(c) == 0 for c in current_clauses):
        return None, current_assignment

    while True:
        # Tìm unit clause đầu tiên (chỉ chứa đúng 1 literal)
        unit_literal: Optional[int] = None
        for clause in current_clauses:
            if len(clause) == 1:
                unit_literal = clause[0]
                break

        if unit_literal is None:
            # Không còn unit clause nào nữa
            break

        var = abs(unit_literal)
        val = unit_literal > 0

        # Kiểm tra xung đột nếu biến đã được gán giá trị ngược lại
        if var in current_assignment and current_assignment[var] != val:
            return None, current_assignment

        current_assignment[var] = val
        stats.propagations += 1

        # Rút gọn tập mệnh đề theo unit_literal
        current_clauses = simplify_clauses(current_clauses, unit_literal)
        if current_clauses is None:
            # Phát hiện mâu thuẫn (xuất hiện mệnh đề rỗng [])
            return None, current_assignment

    return current_clauses, current_assignment


def select_unassigned_variable(
    clauses: list[list[int]],
    assignment: dict[int, bool],
    num_vars: int,
    heuristic: str = "min_var"
) -> int:
    """
    (3) Deterministic Variable Selection (Chọn biến tất định):
    - 'min_var': Chọn biến chưa được gán có số thứ tự (ID) nhỏ nhất.
    - 'moms': Chọn biến xuất hiện nhiều nhất trong các mệnh đề ngắn nhất
              (Maximum Occurrences in clauses of Minimum Size), nếu hòa thì lấy ID nhỏ hơn.
    """
    if heuristic == "moms" and clauses:
        min_len = min(len(c) for c in clauses)
        counts: dict[int, int] = {}
        for clause in clauses:
            if len(clause) == min_len:
                for lit in clause:
                    var = abs(lit)
                    if var not in assignment:
                        counts[var] = counts.get(var, 0) + 1
        if counts:
            # Sắp xếp giảm dần theo số lần xuất hiện, tăng dần theo ID biến để đảm bảo tất định
            return min(counts.keys(), key=lambda v: (-counts[v], v))

    # Mặc định: lấy tập các biến chưa gán xuất hiện trong các mệnh đề còn lại
    unassigned_in_clauses = {
        abs(lit)
        for clause in clauses
        for lit in clause
        if abs(lit) not in assignment
    }
    if unassigned_in_clauses:
        return min(unassigned_in_clauses)

    # Dự phòng: lấy biến nhỏ nhất trong phạm vi 1..num_vars chưa được gán
    for v in range(1, num_vars + 1):
        if v not in assignment:
            return v

    raise ValueError("Không còn biến chưa gán để lựa chọn.")


def _dpll_recursive(
    clauses: list[list[int]],
    assignment: dict[int, bool],
    num_vars: int,
    stats: SolverStats,
    heuristic: str = "min_var"
) -> tuple[bool, Optional[dict[int, bool]]]:
    """
    Hàm đệ quy thực hiện thuật toán DPLL:
    1. Lan truyền đơn vị (Unit Propagation) & Phát hiện mâu thuẫn (Conflict Detection).
    2. Kiểm tra điều kiện dừng SAT (tập mệnh đề rỗng).
    3. Chọn biến tất định (Deterministic Variable Selection).
    4. Phân nhánh đệ quy (Recursive Branching) & Quay lui (Backtracking).
    """
    # Bước 1 & 2: Unit Propagation và Conflict Detection
    simplified_clauses, current_assignment = unit_propagate(clauses, assignment, stats)
    if simplified_clauses is None:
        # Mâu thuẫn (Conflict) -> UNSAT ở nhánh này
        return False, None

    # Bước 5: Nếu tập mệnh đề trở thành rỗng -> Tất cả mệnh đề đã thỏa mãn (SAT)
    if len(simplified_clauses) == 0:
        return True, current_assignment

    # Bước 3: Chọn 1 biến chưa được gán một cách tất định
    var = select_unassigned_variable(simplified_clauses, current_assignment, num_vars, heuristic)

    # Bước 4: Phân nhánh đệ quy (Recursive Branching) và Quay lui (Backtracking)
    stats.decisions += 1

    # Nhánh 1: Giả sử var = True (thêm [var] vào tập mệnh đề)
    sat, result_assignment = _dpll_recursive(
        simplified_clauses + [[var]],
        current_assignment,
        num_vars,
        stats,
        heuristic
    )
    if sat:
        return True, result_assignment

    # Nhánh 1 thất bại (UNSAT) -> Quay lui (Backtrack) và thử Nhánh 2: giả sử var = False (thêm [-var])
    stats.backtracks += 1
    return _dpll_recursive(
        simplified_clauses + [[-var]],
        current_assignment,
        num_vars,
        stats,
        heuristic
    )


def dpll_solve(
    clauses: list[list[int]],
    num_vars: int,
    heuristic: str = "min_var"
) -> tuple[bool, Optional[dict[int, bool]], SolverStats]:
    """
    TODO [4.3]: Cài đặt thuật toán DPLL đầy đủ gồm:
    1. Unit propagation (lan truyền mệnh đề đơn)
    2. Conflict detection (phát hiện xung đột)
    3. Deterministic variable selection (chọn biến tất định)
    4. Recursive branching & backtracking (nhánh đệ quy và quay lui)
    5. Trả về SAT (kèm complete assignment) hoặc UNSAT
    6. Ghi nhận: decisions, propagations, backtracks, runtime

    Returns:
        tuple[bool, Optional[dict[int, bool]], SolverStats]:
            - is_sat: True nếu SAT, False nếu UNSAT.
            - assignment: dict ánh xạ {var_id: bool} cho toàn bộ biến (1..max_var) nếu SAT,
                          hoặc None nếu UNSAT.
            - stats: đối tượng SolverStats chứa decisions, propagations, backtracks, runtime.
    """
    stats = SolverStats()
    start_time = time.perf_counter()

    # Xác định tổng số biến (bao gồm cả biến phụ nếu có trong clauses)
    max_var = num_vars
    for clause in clauses:
        for lit in clause:
            if abs(lit) > max_var:
                max_var = abs(lit)

    is_sat, partial_assignment = _dpll_recursive(
        clauses=clauses,
        assignment={},
        num_vars=max_var,
        stats=stats,
        heuristic=heuristic
    )

    complete_assignment: Optional[dict[int, bool]] = None
    if is_sat and partial_assignment is not None:
        # Điền giá trị mặc định (False) cho các biến tự do chưa được gán để tạo Complete Assignment
        complete_assignment = {
            v: partial_assignment.get(v, False)
            for v in range(1, max_var + 1)
        }

    stats.runtime = time.perf_counter() - start_time
    return is_sat, complete_assignment, stats


def check_entailment(
    kb_clauses: list[list[int]],
    num_vars: int,
    target_var: int,
    heuristic: str = "min_var"
) -> str:
    """
    TODO [4.3]: Kiểm tra hệ quả logic (entailment) theo Mục 3.4:
    - KB |=  C_i <==> KB & ~C_i is UNSAT  --> Trả về 'CRIMINAL'
    - KB |= ~C_i <==> KB &  C_i is UNSAT  --> Trả về 'INNOCENT'
    - Cả 2 đều SAT                         --> Trả về 'UNKNOWN'
    - KB vô nghiệm                         --> Trả về 'INCONSISTENT'
    """
    # Kiểm tra KB & ~C_i (giả sử target_var là Innocent / False)
    sat_when_false, _, _ = dpll_solve(kb_clauses + [[-target_var]], num_vars, heuristic=heuristic)

    # Kiểm tra KB & C_i (giả sử target_var là Criminal / True)
    sat_when_true, _, _ = dpll_solve(kb_clauses + [[target_var]], num_vars, heuristic=heuristic)

    if not sat_when_false and not sat_when_true:
        # Cả 2 nhánh đều UNSAT -> Bản thân KB đã mâu thuẫn (vô nghiệm)
        return "INCONSISTENT"
    if not sat_when_false:
        # KB & ~C_i là UNSAT -> KB |= C_i (bắt buộc là CRIMINAL)
        return "CRIMINAL"
    if not sat_when_true:
        # KB & C_i là UNSAT -> KB |= ~C_i (bắt buộc là INNOCENT)
        return "INNOCENT"

    # Cả hai trường hợp đều SAT -> Chưa đủ cơ sở kết luận
    return "UNKNOWN"


# =============================================================================
# HÀM GIẢ LẬP (MOCK) ĐỂ GAME CHƠI VÀ TEST ĐƯỢC PHẦN 4.1 TRƯỚC KHI LÀM 4.2 & 4.3
# =============================================================================

def mock_entailment_checker(public_statuses: dict[str, str], target_coord: str) -> str:
    """
    Hàm giả lập suy diễn logic tạm thời cho puzzle mẫu 3x3 để test được 4.1.
    Khi hoàn thành 4.2 & 4.3, LogicAgent sẽ chuyển sang gọi check_entailment() thật.
    """
    if target_coord in public_statuses:
        return public_statuses[target_coord]

    # Bước 1: Alice (A1, Criminal) có clue "Row 1 có đúng 1 Criminal" => B1, C1 là INNOCENT
    if public_statuses.get("A1") == "CRIMINAL":
        if target_coord in ("B1", "C1"):
            return "INNOCENT"

    # Bước 2: Clara (C1, Innocent) có clue "Clara và David cùng status" => David (A2) là INNOCENT
    if public_statuses.get("C1") == "INNOCENT":
        if target_coord == "A2":
            return "INNOCENT"

    # Bước 3: Bob (B1) có clue "3 hàng xóm là Criminal". Với A1=C, C1=I, A2=I => Emma (B2) & Frank (C2) là CRIMINAL
    if public_statuses.get("B1") == "INNOCENT" and public_statuses.get("A2") == "INNOCENT":
        if target_coord in ("B2", "C2"):
            return "CRIMINAL"

    # Bước 4: Emma (B2) có clue "Col A có đúng 1 Criminal". Với A1=C, A2=I => Grace (A3) là INNOCENT
    if public_statuses.get("B2") == "CRIMINAL":
        if target_coord == "A3":
            return "INNOCENT"

    # Bước 5: Frank (C2) có clue "Frank và Henry khác status" => Henry (B3) là INNOCENT
    if public_statuses.get("C2") == "CRIMINAL":
        if target_coord == "B3":
            return "INNOCENT"

    # Bước 6: Henry (B3) có clue "Henry và Iris khác status" => Iris (C3) là CRIMINAL
    if public_statuses.get("B3") == "INNOCENT":
        if target_coord == "C3":
            return "CRIMINAL"

    return "UNKNOWN"

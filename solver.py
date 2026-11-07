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

from backend.Components.components import Classification, Clue, ClueType, Status
from backend.cnf_encoder import CNFEncoder


# =============================================================================
# PHẦN 4.2: TỰ ĐỘNG BIỂU DIỄN LOGIC VÀ MÃ HÓA CNF (LIÊN KẾT VỚI CNFEncoder)
# =============================================================================

def create_variable_map(coords: list[str]) -> tuple[dict[str, int], dict[int, str]]:
    """
    Tạo ánh xạ tất định giữa nhân vật/tọa độ và biến mệnh đề C_i thông qua CNFEncoder.
    Ví dụ: A1 -> 1, A2 -> 2, ..., C3 -> 9.
    """
    encoder = CNFEncoder(coords)
    return encoder.coord_to_var, encoder.var_to_coord


def clue_to_cnf(clue: Clue, all_coords: list[str]) -> list[list[int]]:
    """
    Chuyển đổi đối tượng Clue sang mệnh đề dạng hội CNF thông qua CNFEncoder.
    """
    encoder = CNFEncoder(all_coords)
    return encoder.encode_clue(clue)


def evaluate_clue_semantically(clue: Clue, assignment: dict[str, bool], all_coords: Optional[list[str]] = None) -> bool:
    """
    Đánh giá ngữ nghĩa trực tiếp (semantic evaluator) thông qua CNFEncoder.
    Cho một phép gán hoàn chỉnh (coord -> bool), trả về True/False mà KHÔNG gọi bộ mã hóa CNF.
    """
    coords = all_coords if all_coords is not None else list(assignment.keys())
    encoder = CNFEncoder(coords)
    return encoder.evaluate_clue_semantically(clue, assignment)


def build_kb(
    revealed_clues: list[Clue],
    proved_statuses: dict[str, Status],
    all_coords: list[str]
) -> tuple[list[list[int]], dict]:
    """
    Xây dựng KB_t = CNF(revealed clues) & (unit clauses cho proved verdicts) thông qua CNFEncoder.
    """
    encoder = CNFEncoder(all_coords)
    return encoder.build_kb(revealed_clues, proved_statuses)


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

    def merge(self, other: "SolverStats") -> None:
        """Cộng dồn thống kê từ một lần gọi DPLL khác."""
        self.decisions += other.decisions
        self.propagations += other.propagations
        self.backtracks += other.backtracks
        self.runtime += other.runtime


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


def var_assignment_to_coord_assignment(
    var_assignment: dict[int, bool],
    var_to_coord: dict[int, str]
) -> dict[str, bool]:
    """
    Chuyển đổi phép gán biến số nguyên {var_id: bool} của DPLL sang phép gán tọa độ
    {coord: bool} để dùng trực tiếp với CNFEncoder.evaluate_clue_semantically().
    """
    return {
        coord: var_assignment.get(var_id, False)
        for var_id, coord in var_to_coord.items()
    }


def check_entailment(
    kb_clauses: list[list[int]],
    num_vars: int,
    target_var: int,
    heuristic: str = "min_var"
) -> Classification:
    """
    Kiểm tra hệ quả logic (entailment) theo Mục 3.4, trả về enum Classification (tương thích str):
    - KB |=  C_i <==> KB & ~C_i is UNSAT  --> Classification.CRIMINAL
    - KB |= ~C_i <==> KB &  C_i is UNSAT  --> Classification.INNOCENT
    - Cả 2 đều SAT                         --> Classification.UNKNOWN
    - KB vô nghiệm                         --> Classification.INCONSISTENT
    """
    # Kiểm tra KB & ~C_i (giả sử target_var là Innocent / False)
    sat_when_false, _, _ = dpll_solve(kb_clauses + [[-target_var]], num_vars, heuristic=heuristic)

    # Kiểm tra KB & C_i (giả sử target_var là Criminal / True)
    sat_when_true, _, _ = dpll_solve(kb_clauses + [[target_var]], num_vars, heuristic=heuristic)

    if not sat_when_false and not sat_when_true:
        # Cả 2 nhánh đều UNSAT -> Bản thân KB đã mâu thuẫn (vô nghiệm)
        return Classification.INCONSISTENT
    if not sat_when_false:
        # KB & ~C_i là UNSAT -> KB |= C_i (bắt buộc là CRIMINAL)
        return Classification.CRIMINAL
    if not sat_when_true:
        # KB & C_i là UNSAT -> KB |= ~C_i (bắt buộc là INNOCENT)
        return Classification.INNOCENT

    # Cả hai trường hợp đều SAT -> Chưa đủ cơ sở kết luận
    return Classification.UNKNOWN


def check_coord_entailment(
    encoder: CNFEncoder,
    revealed_clues: list[Clue],
    proved_statuses: dict[str, Status],
    target_coord: str,
    heuristic: str = "min_var"
) -> tuple[Classification, SolverStats]:
    """
    Hàm tích hợp trực tiếp Phần 4.2 (CNFEncoder) và Phần 4.3 (DPLL):
    - Xây dựng KB_t từ revealed_clues và proved_statuses bằng CNFEncoder.build_kb().
    - Ánh xạ target_coord sang biến mệnh đề C_i qua encoder.coord_to_var.
    - Kiểm tra entailment bằng 2 truy vấn DPLL và tổng hợp SolverStats.
    """
    kb_clauses, kb_info = encoder.build_kb(revealed_clues, proved_statuses)
    num_vars = kb_info["num_primary_vars"] + kb_info.get("num_aux_vars", 0)
    target_var = encoder.coord_to_var[target_coord]

    total_stats = SolverStats()

    sat_when_false, _, stats_false = dpll_solve(
        kb_clauses + [[-target_var]], num_vars, heuristic=heuristic
    )
    total_stats.merge(stats_false)

    sat_when_true, _, stats_true = dpll_solve(
        kb_clauses + [[target_var]], num_vars, heuristic=heuristic
    )
    total_stats.merge(stats_true)

    if not sat_when_false and not sat_when_true:
        return Classification.INCONSISTENT, total_stats
    if not sat_when_false:
        return Classification.CRIMINAL, total_stats
    if not sat_when_true:
        return Classification.INNOCENT, total_stats
    return Classification.UNKNOWN, total_stats


class DPLLSolver:
    """
    Class đóng gói thuật toán DPLL SAT Solver (đồng bộ phong cách OOP với CNFEncoder ở Phần 4.2).
    """

    def __init__(self, encoder: Optional[CNFEncoder] = None, heuristic: str = "min_var"):
        self.encoder = encoder
        self.heuristic = heuristic
        self.cumulative_stats = SolverStats()
        self.sat_calls: int = 0

    def reset_stats(self) -> None:
        """Đặt lại bộ đếm thống kê tích lũy."""
        self.cumulative_stats = SolverStats()
        self.sat_calls = 0

    def solve(
        self,
        clauses: list[list[int]],
        num_vars: Optional[int] = None
    ) -> tuple[bool, Optional[dict[int, bool]], SolverStats]:
        """Giải bài toán SAT trên tập mệnh đề CNF và cập nhật thống kê tích lũy."""
        if num_vars is None:
            num_vars = self.encoder.num_primary_vars if self.encoder else 0
        is_sat, assignment, stats = dpll_solve(clauses, num_vars, heuristic=self.heuristic)
        self.sat_calls += 1
        self.cumulative_stats.merge(stats)
        return is_sat, assignment, stats

    def solve_to_coord_assignment(
        self,
        clauses: list[list[int]]
    ) -> tuple[bool, Optional[dict[str, bool]], SolverStats]:
        """
        Giải CNF và trả về trực tiếp phép gán theo tọa độ {coord: bool}
        (tương thích trực tiếp với CNFEncoder.evaluate_clue_semantically).
        """
        if self.encoder is None:
            raise ValueError("Cần truyền CNFEncoder vào DPLLSolver để ánh xạ sang tọa độ.")
        is_sat, var_assign, stats = self.solve(clauses, self.encoder.num_primary_vars)
        if not is_sat or var_assign is None:
            return False, None, stats
        coord_assign = var_assignment_to_coord_assignment(var_assign, self.encoder.var_to_coord)
        return True, coord_assign, stats

    def classify_coord(
        self,
        revealed_clues: list[Clue],
        proved_statuses: dict[str, Status],
        target_coord: str
    ) -> tuple[Classification, SolverStats]:
        """
        Phân loại một ô (target_coord) dựa trên KB hiện tại thành:
        Classification.CRIMINAL, INNOCENT, UNKNOWN, hoặc INCONSISTENT.
        """
        if self.encoder is None:
            raise ValueError("Cần truyền CNFEncoder vào DPLLSolver để phân loại tọa độ.")
        classification, step_stats = check_coord_entailment(
            self.encoder,
            revealed_clues,
            proved_statuses,
            target_coord,
            heuristic=self.heuristic
        )
        self.sat_calls += 2
        self.cumulative_stats.merge(step_stats)
        return classification, step_stats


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

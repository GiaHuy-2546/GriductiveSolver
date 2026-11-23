"""
solver.py - Cầu nối CNF, bộ giải DPLL / Vương Hạo và suy diễn hệ quả (Phần 4.2, 4.3, 4.4)
=======================================================================================
- Phần 4.2: các hàm tiện ích mã hóa CNF (bọc CNFEncoder): create_variable_map, clue_to_cnf, build_kb.
- Phần 4.3:
  + DPLL SAT solver (unit propagation, phát hiện xung đột, chọn biến tất định: min_var / moms,
    đệ quy + quay lui) kèm SolverStats (decisions, propagations, backtracks, runtime).
  + Thuật giải Vương Hạo (Wang's Algorithm / Sequent Calculus: chuyển vế phủ định, đóng nhánh, tách tuyển).
- Phần 4.4: kiểm tra hệ quả logic (KB |= C_i / KB |= ~C_i) để phân loại ô thành
  CRIMINAL / INNOCENT / UNKNOWN / INCONSISTENT, và các lớp solver dùng bởi Logic Agent.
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


def _max_var_in_clauses(clauses: list[list[int]], num_vars: int) -> int:
    """Xác định tổng số biến tối đa (bao gồm cả biến phụ nếu có trong clauses)."""
    max_var = num_vars
    for clause in clauses:
        for lit in clause:
            if abs(lit) > max_var:
                max_var = abs(lit)
    return max_var


def _complete_assignment(partial: dict[int, bool], max_var: int) -> dict[int, bool]:
    """Điền giá trị mặc định (False) cho các biến tự do chưa gán để tạo Complete Assignment."""
    return {v: partial.get(v, False) for v in range(1, max_var + 1)}


def _classify_from_sat_flags(sat_when_false: bool, sat_when_true: bool) -> Classification:
    """Chuyển cặp cờ (KB & ~C_i SAT?, KB & C_i SAT?) thành Classification."""
    if not sat_when_false and not sat_when_true:
        return Classification.INCONSISTENT
    if not sat_when_false:
        return Classification.CRIMINAL
    if not sat_when_true:
        return Classification.INNOCENT
    return Classification.UNKNOWN


def dpll_solve(
    clauses: list[list[int]],
    num_vars: int,
    heuristic: str = "min_var"
) -> tuple[bool, Optional[dict[int, bool]], SolverStats]:
    """
    Thuật toán DPLL (Mục 4.3) gồm:
    1. Unit propagation (lan truyền mệnh đề đơn)
    2. Conflict detection (phát hiện xung đột)
    3. Deterministic variable selection (chọn biến tất định: min_var hoặc moms)
    4. Recursive branching & backtracking (nhánh đệ quy và quay lui)
    5. Trả về SAT (kèm complete assignment) hoặc UNSAT
    6. Ghi nhận: decisions, propagations, backtracks, runtime

    Ngoài ra hỗ trợ điều hướng sang:
    - 'vuong_hao' / 'wang': Thuật giải Vương Hạo (Sequent Calculus).

    Returns:
        tuple[bool, Optional[dict[int, bool]], SolverStats]:
            - is_sat: True nếu SAT, False nếu UNSAT.
            - assignment: dict ánh xạ {var_id: bool} cho toàn bộ biến (1..max_var) nếu SAT,
                          hoặc None nếu UNSAT.
            - stats: đối tượng SolverStats chứa decisions, propagations, backtracks, runtime.
    """
    if heuristic in ("vuong_hao", "wang"):
        return vuong_hao_solve(clauses, num_vars)

    stats = SolverStats()
    start_time = time.perf_counter()

    max_var = _max_var_in_clauses(clauses, num_vars)

    is_sat, partial_assignment = _dpll_recursive(
        clauses=clauses,
        assignment={},
        num_vars=max_var,
        stats=stats,
        heuristic=heuristic
    )

    complete_assignment: Optional[dict[int, bool]] = None
    if is_sat and partial_assignment is not None:
        complete_assignment = _complete_assignment(partial_assignment, max_var)

    stats.runtime = time.perf_counter() - start_time
    return is_sat, complete_assignment, stats


# =============================================================================
# THUẬT GIẢI VƯƠNG HẠO (WANG'S ALGORITHM / SEQUENT CALCULUS)
# =============================================================================

def _vuong_hao_reduce_sequent(
    left_clauses: list[list[int]],
    left_atoms: set[int],
    right_atoms: set[int],
    stats: SolverStats
) -> tuple[bool, list[list[int]], set[int], set[int]]:
    """
    Áp dụng các quy tắc dẫn xuất Vương Hạo trên sequent (Gamma |- Delta):
    - left_atoms  (Gamma): các biến đơn ở vế trái.
    - right_atoms (Delta): các biến đơn ở vế phải (gồm các phủ định ở vế trái chuyển sang).
    - left_clauses: các mệnh đề tuyển còn lại ở vế trái.

    Trả về (is_closed, reduced_clauses, new_left, new_right):
    - is_closed = True nếu nhánh hiện tại đóng (Axiom Gamma ∩ Delta != ∅ hoặc mệnh đề rỗng).
    """
    cur_left = set(left_atoms)
    cur_right = set(right_atoms)
    cur_clauses = left_clauses

    if not cur_left.isdisjoint(cur_right):
        return True, [], cur_left, cur_right
    if any(len(c) == 0 for c in cur_clauses):
        return True, [], cur_left, cur_right

    while True:
        changed = False
        next_clauses: list[list[int]] = []

        for clause in cur_clauses:
            if len(clause) == 1:
                lit = clause[0]
                var = abs(lit)
                if lit > 0:
                    if var in cur_right:
                        cur_left.add(var)
                        stats.propagations += 1
                        return True, [], cur_left, cur_right
                    if var not in cur_left:
                        cur_left.add(var)
                        stats.propagations += 1
                else:
                    # Quy tắc ¬-Left: ¬v ở vế trái chuyển vế mất phủ định sang vế phải
                    if var in cur_left:
                        cur_right.add(var)
                        stats.propagations += 1
                        return True, [], cur_left, cur_right
                    if var not in cur_right:
                        cur_right.add(var)
                        stats.propagations += 1
                changed = True
                continue

            # Rút gọn mệnh đề tuyển dựa trên các biến đơn đã nằm ở 2 vế
            satisfied = False
            reduced: list[int] = []
            clause_shrunk = False
            for lit in clause:
                var = abs(lit)
                if (lit > 0 and var in cur_left) or (lit < 0 and var in cur_right):
                    satisfied = True
                    break
                if (lit < 0 and var in cur_left) or (lit > 0 and var in cur_right):
                    clause_shrunk = True
                    continue
                reduced.append(lit)

            if satisfied:
                changed = True
                continue
            if len(reduced) == 0:
                return True, [], cur_left, cur_right
            if clause_shrunk:
                changed = True
                next_clauses.append(reduced)
            else:
                next_clauses.append(clause)

        cur_clauses = next_clauses
        if not changed:
            break

    return False, cur_clauses, cur_left, cur_right


def _vuong_hao_recursive(
    left_clauses: list[list[int]],
    left_atoms: set[int],
    right_atoms: set[int],
    num_vars: int,
    stats: SolverStats,
    heuristic: str = "min_var"
) -> tuple[bool, Optional[tuple[set[int], set[int]]]]:
    """
    Đệ quy kiểm tra sequent (Gamma |- Delta) theo thuật giải Vương Hạo:
    - Trả về (True, None) nếu mọi nhánh đều đóng (sequent được chứng minh).
    - Trả về (False, (left_atoms, right_atoms)) nếu tồn tại nhánh mở (phản ví dụ).
    """
    closed, reduced_clauses, cur_left, cur_right = _vuong_hao_reduce_sequent(
        left_clauses, left_atoms, right_atoms, stats
    )
    if closed:
        return True, None

    if len(reduced_clauses) == 0:
        # Nhánh mở hoàn toàn -> tìm thấy phản ví dụ cho sequent
        return False, (cur_left, cur_right)

    # Xây dựng dict biến đã xác định ở 2 vế để chọn biến tách nhánh tất định
    assigned = {v: True for v in cur_left}
    for v in cur_right:
        assigned[v] = False

    var = select_unassigned_variable(reduced_clauses, assigned, num_vars, heuristic)
    stats.decisions += 1

    # Nhánh 1: đưa +var vào vế trái (Gamma)
    closed_left, counter = _vuong_hao_recursive(
        reduced_clauses,
        cur_left | {var},
        cur_right,
        num_vars,
        stats,
        heuristic
    )
    if not closed_left:
        return False, counter

    # Nhánh 1 đã đóng -> tăng backtracks và kiểm tra nhánh 2: đưa ¬var sang vế phải (Delta)
    stats.backtracks += 1
    return _vuong_hao_recursive(
        reduced_clauses,
        cur_left,
        cur_right | {var},
        num_vars,
        stats,
        heuristic
    )


def vuong_hao_prove(
    kb_clauses: list[list[int]],
    target_literal: int,
    num_vars: int,
    heuristic: str = "min_var"
) -> tuple[bool, Optional[dict[int, bool]], SolverStats]:
    """
    Chứng minh dòng dẫn xuất Vương Hạo: KB |- target_literal.
    - Nếu target_literal > 0 (C_i): khởi tạo Delta = {C_i} ở vế phải.
    - Nếu target_literal < 0 (~C_i): dùng ¬-Right chuyển C_i sang Gamma ở vế trái.

    Returns:
        (is_proved, counter_model, stats):
        - is_proved = True nếu mọi nhánh đều đóng (KB |= target_literal).
        - is_proved = False kèm phản ví dụ counter_model thỏa KB nhưng làm target_literal sai.
    """
    stats = SolverStats()
    start_time = time.perf_counter()
    max_var = max(_max_var_in_clauses(kb_clauses, num_vars), abs(target_literal))

    if target_literal > 0:
        init_left: set[int] = set()
        init_right: set[int] = {target_literal}
    else:
        init_left = {abs(target_literal)}
        init_right = set()

    closed, counter_sets = _vuong_hao_recursive(
        kb_clauses, init_left, init_right, max_var, stats, heuristic
    )
    counter_model: Optional[dict[int, bool]] = None
    if not closed and counter_sets is not None:
        c_left, _ = counter_sets
        counter_model = {v: (v in c_left) for v in range(1, max_var + 1)}

    stats.runtime = time.perf_counter() - start_time
    return closed, counter_model, stats


def vuong_hao_solve(
    clauses: list[list[int]],
    num_vars: int,
    heuristic: str = "min_var"
) -> tuple[bool, Optional[dict[int, bool]], SolverStats]:
    """
    Kiểm tra tính thỏa được (SAT/UNSAT) của tập mệnh đề bằng thuật giải Vương Hạo:
    Kiểm tra dòng dẫn xuất (clauses |- ∅).
    - Nếu không đóng được (tồn tại nhánh mở) -> SAT kèm nghiệm từ nhánh mở.
    - Nếu đóng mọi nhánh -> UNSAT.
    """
    stats = SolverStats()
    start_time = time.perf_counter()
    max_var = _max_var_in_clauses(clauses, num_vars)

    closed, counter_sets = _vuong_hao_recursive(
        clauses, set(), set(), max_var, stats, heuristic
    )
    if closed:
        stats.runtime = time.perf_counter() - start_time
        return False, None, stats

    assignment: dict[int, bool] = {}
    if counter_sets is not None:
        c_left, _ = counter_sets
        assignment = {v: (v in c_left) for v in range(1, max_var + 1)}
    else:
        assignment = _complete_assignment({}, max_var)

    stats.runtime = time.perf_counter() - start_time
    return True, assignment, stats


wang_solve = vuong_hao_solve


def vuong_hao_entailment(
    kb_clauses: list[list[int]],
    num_vars: int,
    target_var: int,
    heuristic: str = "min_var"
) -> Classification:
    """Kiểm tra hệ quả logic KB |- C_i và KB |- ~C_i trực tiếp bằng thuật giải Vương Hạo."""
    proved_criminal, _, _ = vuong_hao_prove(kb_clauses, target_var, num_vars, heuristic=heuristic)
    proved_innocent, _, _ = vuong_hao_prove(kb_clauses, -target_var, num_vars, heuristic=heuristic)
    return _classify_from_sat_flags(not proved_criminal, not proved_innocent)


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
    if heuristic in ("vuong_hao", "wang"):
        return vuong_hao_entailment(kb_clauses, num_vars, target_var)

    # Kiểm tra KB & ~C_i (giả sử target_var là Innocent / False)
    sat_when_false, _, _ = dpll_solve(kb_clauses + [[-target_var]], num_vars, heuristic=heuristic)

    # Kiểm tra KB & C_i (giả sử target_var là Criminal / True)
    sat_when_true, _, _ = dpll_solve(kb_clauses + [[target_var]], num_vars, heuristic=heuristic)

    return _classify_from_sat_flags(sat_when_false, sat_when_true)


def check_coord_entailment_detailed(
    encoder: CNFEncoder,
    revealed_clues: list[Clue],
    proved_statuses: dict[str, Status],
    target_coord: str,
    heuristic: str = "min_var"
) -> tuple[Classification, SolverStats, bool, bool]:
    """
    Như check_coord_entailment nhưng trả thêm 2 cờ SAT để Logic Agent ghi trace (Mục 4.4):
    (classification, stats, sat_when_false, sat_when_true)
    - sat_when_false: KB & ~C_i có SAT không.
    - sat_when_true:  KB & C_i có SAT không.
    """
    kb_clauses, kb_info = encoder.build_kb(revealed_clues, proved_statuses)
    num_vars = kb_info["num_primary_vars"] + kb_info.get("num_aux_vars", 0)
    target_var = encoder.coord_to_var[target_coord]

    total_stats = SolverStats()

    if heuristic in ("vuong_hao", "wang"):
        proved_criminal, _, stats_false = vuong_hao_prove(kb_clauses, target_var, num_vars)
        proved_innocent, _, stats_true = vuong_hao_prove(kb_clauses, -target_var, num_vars)
        total_stats.merge(stats_false)
        total_stats.merge(stats_true)
        sat_when_false = not proved_criminal
        sat_when_true = not proved_innocent
    else:
        sat_when_false, _, stats_false = dpll_solve(
            kb_clauses + [[-target_var]], num_vars, heuristic=heuristic
        )
        total_stats.merge(stats_false)

        sat_when_true, _, stats_true = dpll_solve(
            kb_clauses + [[target_var]], num_vars, heuristic=heuristic
        )
        total_stats.merge(stats_true)

    cls = _classify_from_sat_flags(sat_when_false, sat_when_true)
    return cls, total_stats, sat_when_false, sat_when_true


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
    cls, stats, _, _ = check_coord_entailment_detailed(
        encoder, revealed_clues, proved_statuses, target_coord, heuristic
    )
    return cls, stats


class DPLLSolver:
    """
    Class đóng gói thuật toán DPLL SAT Solver (đồng bộ phong cách OOP với CNFEncoder ở Phần 4.2).
    """

    def __init__(self, encoder: Optional[CNFEncoder] = None, heuristic: str = "min_var"):
        self.encoder = encoder
        self.heuristic = heuristic
        self.cumulative_stats = SolverStats()
        self.sat_calls: int = 0
        # (KB & ~C sat?, KB & C sat?) của lần classify_coord gần nhất - dùng cho trace của Logic Agent
        self.last_sat_flags: tuple[bool, bool] = (True, True)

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
        classification, step_stats, sat_f, sat_t = check_coord_entailment_detailed(
            self.encoder,
            revealed_clues,
            proved_statuses,
            target_coord,
            heuristic=self.heuristic
        )
        self.last_sat_flags = (sat_f, sat_t)
        self.sat_calls += 2
        self.cumulative_stats.merge(step_stats)
        return classification, step_stats


class VuongHaoSolver(DPLLSolver):
    """Bộ giải sử dụng thuật giải Vương Hạo (Wang's Sequent Calculus)."""

    def __init__(self, encoder: Optional[CNFEncoder] = None):
        super().__init__(encoder=encoder, heuristic="vuong_hao")
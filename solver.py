"""
solver.py - Các hàm giả lập và khung làm việc cho Phần 4.2 và Phần 4.3
======================================================================
File này chứa khung định nghĩa và đánh dấu các vị trí TODO cần cài đặt:
- Phần 4.2: Tự động biểu diễn logic và mã hóa CNF
- Phần 4.3: DPLL SAT Solver
Kèm theo một hàm mock đơn giản để test gameplay 4.1 khi chưa làm 4.2 & 4.3.
"""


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

def dpll_solve(clauses: list[list[int]], num_vars: int):
    """
    TODO [4.3]: Cài đặt thuật toán DPLL đầy đủ gồm:
    1. Unit propagation (lan truyền mệnh đề đơn)
    2. Conflict detection (phát hiện xung đột)
    3. Deterministic variable selection (chọn biến tất định)
    4. Recursive branching & backtracking (nhánh đệ quy và quay lui)
    5. Trả về SAT (kèm assignment) hoặc UNSAT
    6. Ghi nhận: decisions, propagations, backtracks, runtime
    """
    # TODO: [4.3] Sinh viên tự cài đặt thuật toán DPLL ở đây
    pass


def check_entailment(kb_clauses: list[list[int]], num_vars: int, target_var: int):
    """
    TODO [4.3]: Kiểm tra hệ quả logic (entailment) theo Mục 3.4:
    - KB |=  C_i <==> KB & ~C_i is UNSAT  --> Trả về 'CRIMINAL'
    - KB |= ~C_i <==> KB &  C_i is UNSAT  --> Trả về 'INNOCENT'
    - Cả 2 đều SAT                         --> Trả về 'UNKNOWN'
    - KB vô nghiệm                         --> Trả về 'INCONSISTENT'
    """
    # TODO: [4.3] Sinh viên tự cài đặt suy diễn logic bằng hàm dpll_solve ở đây
    pass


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

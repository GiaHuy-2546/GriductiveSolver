"""
game.py - Định nghĩa logic game Griductive (Phần 4.1)
=====================================================
Chỉ chứa các định nghĩa cốt lõi của Phần 4.1:
- Bàn cờ, tọa độ, ô cờ, nhân vật, clue và vùng (region).
- Phân tách rõ 2 vai trò: GameEngine (giữ đáp án ẩn) & LogicAgent (chỉ nhận tri thức công khai).
- Cơ chế xử lý phán đoán: ACCEPTED, NOT_PROVABLE, CONTRADICTED.
- Các điều khiển: Load, Restart, Hint, Auto Solve và Highlight clue.
"""

from dataclasses import dataclass
from enum import Enum
from typing import Optional
import solver


class Status(str, Enum):
    CRIMINAL = "CRIMINAL"
    INNOCENT = "INNOCENT"
    UNKNOWN = "UNKNOWN"


class VerdictResult(str, Enum):
    ACCEPTED = "ACCEPTED"              # Phán đoán đúng và đã được chứng minh logic
    NOT_PROVABLE = "NOT_PROVABLE"      # Chưa đủ cơ sở để chứng minh (không được đoán mò)
    CONTRADICTED = "CONTRADICTED"      # Bị mâu thuẫn (ngược với trạng thái bị ép buộc)
    ALREADY_SOLVED = "ALREADY_SOLVED"  # Ô này đã được giải từ trước


@dataclass
class Clue:
    id: str
    clue_type: str                     # FACT, SAME, DIFFERENT, EXACTLY, AT_LEAST, AT_MOST
    params: dict
    region_spec: tuple                 # ('row', 1), ('col', 'A'), ('neighbors', 'A1'), ('cells', [...])
    description: str
    referenced_cells: list[str]        # Các ô được clue này tham chiếu tới (để highlight)


@dataclass
class Cell:
    coord: str                         # e.g. "A1", "C2"
    name: str                          # Tên nhân vật
    profession: str                    # Nghề nghiệp
    hidden_status: Status              # Trạng thái ẩn (chỉ GameEngine được biết)
    clue: Clue                         # Clue gắn với ô này
    is_revealed: bool = False          # Thẻ đã lật (face-up) hay chưa (face-down)
    proved_status: Optional[Status] = None


class Board:
    """Quản lý lưới N x N, chuyển đổi tọa độ và xác định các vùng (region)."""
    def __init__(self, size: int):
        self.size = size
        self.cells: dict[str, Cell] = {}
        self.name_to_coord: dict[str, str] = {}

    @staticmethod
    def parse_coord(coord: str) -> tuple[int, int]:
        """Đổi 'A2' -> (row=1, col=2)."""
        return int(coord[1:]) - 1, ord(coord[0].upper()) - ord('A')

    @staticmethod
    def to_coord(r: int, c: int) -> str:
        """Đổi (row=1, col=2) -> 'A2'."""
        return f"{chr(ord('A') + c)}{r + 1}"

    def get_all_coords(self) -> list[str]:
        """Danh sách tọa độ theo thứ tự hàng (row-major: A1, B1, C1, A2, ...)."""
        return [self.to_coord(r, c) for r in range(self.size) for c in range(self.size)]

    def get_neighbors(self, coord: str) -> list[str]:
        """Trả về 8 ô lân cận (ngang, dọc, chéo), không bao gồm chính nó."""
        r, c = self.parse_coord(coord)
        res = []
        for dr in (-1, 0, 1):
            for dc in (-1, 0, 1):
                if dr == 0 and dc == 0:
                    continue
                nr, nc = r + dr, c + dc
                if 0 <= nr < self.size and 0 <= nc < self.size:
                    res.append(self.to_coord(nr, nc))
        return sorted(res)

    def resolve_region(self, region_spec: tuple) -> list[str]:
        """Chuyển đổi đặc tả vùng thành danh sách các tọa độ cụ thể."""
        if not region_spec:
            return []
        rtype, val = region_spec
        rtype = rtype.lower()
        if rtype == "row":
            return [self.to_coord(val - 1, c) for c in range(self.size)]
        elif rtype in ("col", "column"):
            col_idx = ord(str(val).upper()) - ord('A')
            return [self.to_coord(r, col_idx) for r in range(self.size)]
        elif rtype == "neighbors":
            target = self.name_to_coord.get(val, val)
            return self.get_neighbors(target)
        elif rtype == "cells":
            return [self.name_to_coord.get(x, x) for x in val]
        return []


class LogicAgent:
    """
    Vai trò 1: Logic Agent (Mục 4.1 & 4.4).
    Chỉ nhận tri thức công khai (revealed clues và proved statuses).
    KHÔNG ĐƯỢC PHÉP xem trạng thái ẩn (hidden_status) hay clue chưa lật.
    """
    def __init__(self, all_coords: list[str]):
        self.all_coords = all_coords
        self.proved_statuses: dict[str, str] = {}
        self.revealed_clues: list[Clue] = []

    def add_revealed_card(self, coord: str, status: Status, clue: Clue):
        self.proved_statuses[coord] = status.value
        self.revealed_clues.append(clue)

    def query_status(self, coord: str) -> Status:
        """Kiểm tra xem ô coord có bị ép buộc là CRIMINAL hoặc INNOCENT hay không."""
        # Gọi hàm giả lập của solver để kiểm tra entailment
        # (Sau khi làm xong 4.2 và 4.3, hàm này sẽ gọi solver.check_entailment)
        #TODO: [4.3] Sinh viên tự cài đặt kiểm tra entailment bằng solver.check_entailment() ở đây
        pass

    def find_forced_verdicts(self) -> list[tuple[str, Status]]:
        """Tìm các ô hiện đang bị ép buộc trạng thái theo thứ tự row-major."""
        forced = []
        for coord in self.all_coords:
            if coord not in self.proved_statuses:
                st = self.query_status(coord)
                if st in (Status.CRIMINAL, Status.INNOCENT):
                    forced.append((coord, st))
        return forced

    def get_hint(self) -> Optional[tuple[str, Status, str]]:
        """Gợi ý ô có thể chứng minh tiếp theo mà không nhìn trộm đáp án ẩn."""
        forced = self.find_forced_verdicts()
        if not forced:
            return None
        coord, st = forced[0]
        # Tìm clue liên quan giải thích cho ô này
        reason = "Dựa trên các clue và trạng thái đã mở trên bàn cờ."
        for clue in self.revealed_clues:
            if coord in clue.referenced_cells:
                reason = clue.description
                break
        return coord, st, reason


class GameEngine:
    """
    Vai trò 2: Game Engine (Mục 4.1).
    Nắm toàn bộ bài toán, lời giải ẩn và các clue chưa mở.
    Quản lý luồng chơi: nhận phán đoán, lật bài nếu đúng, từ chối nếu đoán mò hoặc sai.
    """
    def __init__(self, puzzle_data: dict):
        self.puzzle_data = puzzle_data
        self.board: Optional[Board] = None
        self.logic_agent: Optional[LogicAgent] = None
        self.load_puzzle(puzzle_data)

    def load_puzzle(self, puzzle_data: dict):
        """Khởi tạo hoặc nạp một câu đố mới."""
        self.board = Board(puzzle_data["size"])
        for item in puzzle_data["cells"]:
            self.board.name_to_coord[item["character"]["name"]] = item["coord"]

        for item in puzzle_data["cells"]:
            coord = item["coord"]
            c_info = item["clue"]
            ref_cells = self.board.resolve_region(c_info.get("region"))
            clue = Clue(
                id=c_info.get("id", f"C_{coord}"),
                clue_type=c_info["type"],
                params=c_info.get("params", {}),
                region_spec=c_info.get("region"),
                description=c_info["description"],
                referenced_cells=ref_cells
            )
            is_rev = item.get("initially_revealed", False)
            h_stat = Status(item["status"])
            self.board.cells[coord] = Cell(
                coord=coord,
                name=item["character"]["name"],
                profession=item["character"]["profession"],
                hidden_status=h_stat,
                clue=clue,
                is_revealed=is_rev,
                proved_status=h_stat if is_rev else None
            )

        # Khởi tạo LogicAgent độc lập và chỉ nạp dữ liệu công khai ban đầu
        self.logic_agent = LogicAgent(self.board.get_all_coords())
        for cell in self.board.cells.values():
            if cell.is_revealed:
                self.logic_agent.add_revealed_card(cell.coord, cell.proved_status, cell.clue)

    def restart(self):
        """Chơi lại từ trạng thái ban đầu."""
        self.load_puzzle(self.puzzle_data)

    def submit_verdict(self, target: str, guessed_status: Status) -> tuple[VerdictResult, str]:
        """
        Người dùng đưa ra phán đoán cho 1 ô (Mục 2.2 & 4.1):
        - Nếu ô đã giải: ALREADY_SOLVED
        - Nếu phán đoán chưa được ép buộc: NOT_PROVABLE (không lật bài)
        - Nếu phán đoán ngược với trạng thái bị ép buộc: CONTRADICTED (không lật bài)
        - Nếu phán đoán đúng với trạng thái bị ép buộc: ACCEPTED (lật bài và công khai clue)
        """
        coord = self.board.name_to_coord.get(target, target)
        if coord not in self.board.cells:
            return VerdictResult.NOT_PROVABLE, f"Ô hoặc nhân vật '{target}' không tồn tại."

        cell = self.board.cells[coord]
        if cell.is_revealed:
            return VerdictResult.ALREADY_SOLVED, f"{cell.name} ({coord}) đã được giải trước đó."

        forced_status = self.logic_agent.query_status(coord)

        if forced_status == Status.UNKNOWN:
            return VerdictResult.NOT_PROVABLE, f"Từ chối: Chưa đủ chứng cứ cho {cell.name} ({coord}). Tuyệt đối không đoán mò!"

        if forced_status != guessed_status:
            return VerdictResult.CONTRADICTED, f"Từ chối: Mâu thuẫn logic! {cell.name} ({coord}) bắt buộc phải là {forced_status.value}."

        # Chấp nhận phán đoán đúng
        cell.is_revealed = True
        cell.proved_status = guessed_status
        self.logic_agent.add_revealed_card(coord, guessed_status, cell.clue)
        return VerdictResult.ACCEPTED, f"Chính xác! {cell.name} ({coord}) là {guessed_status.value}. Clue mở ra: \"{cell.clue.description}\""

    def get_hint(self) -> Optional[dict]:
        """Gợi ý nước đi kế tiếp (không nhìn trộm lời giải)."""
        hint = self.logic_agent.get_hint()
        if not hint:
            return None
        coord, st, reason = hint
        cell = self.board.cells[coord]
        return {"coord": coord, "name": cell.name, "status": st, "reason": reason}

    def auto_solve(self) -> list[str]:
        """Tự động giải toàn bộ bảng theo luồng suy luận logic."""
        steps = []
        while not self.is_game_won():
            forced = self.logic_agent.find_forced_verdicts()
            if not forced:
                break
            coord, st = forced[0]
            res, msg = self.submit_verdict(coord, st)
            steps.append(msg)
        return steps

    def is_game_won(self) -> bool:
        """Kiểm tra toàn bộ ô đã được lật mở hay chưa."""
        return all(c.is_revealed for c in self.board.cells.values())

    def get_highlight_cells(self, coord: str) -> list[str]:
        """Lấy danh sách các ô liên quan của một clue đã mở để highlight trên giao diện."""
        cell = self.board.cells.get(coord)
        return cell.clue.referenced_cells if cell and cell.is_revealed else []


# =============================================================================
# Dữ liệu puzzle mẫu 3x3 để chạy thử
# =============================================================================

def get_sample_3x3_puzzle() -> dict:
    """Puzzle mẫu 3x3 với chuỗi suy luận 100% không đoán mò."""
    return {
        "size": 3,
        "cells": [
            {"coord": "A1", "character": {"name": "Alice", "profession": "Guard"}, "status": "CRIMINAL", "initially_revealed": True,
             "clue": {"id": "C_A1", "type": "EXACTLY", "params": {"k": 1}, "region": ("row", 1), "description": "Hàng 1 có đúng 1 Criminal."}},
            {"coord": "B1", "character": {"name": "Bob", "profession": "Cook"}, "status": "INNOCENT", "initially_revealed": False,
             "clue": {"id": "C_B1", "type": "EXACTLY", "params": {"k": 3}, "region": ("neighbors", "B1"), "description": "Bob có đúng 3 hàng xóm là Criminal."}},
            {"coord": "C1", "character": {"name": "Clara", "profession": "Detective"}, "status": "INNOCENT", "initially_revealed": False,
             "clue": {"id": "C_C1", "type": "SAME", "params": {}, "region": ("cells", ["C1", "A2"]), "description": "Clara và David có cùng trạng thái."}},
            {"coord": "A2", "character": {"name": "David", "profession": "Clerk"}, "status": "INNOCENT", "initially_revealed": False,
             "clue": {"id": "C_A2", "type": "FACT", "params": {}, "region": ("cells", ["A2"]), "description": "David là Innocent."}},
            {"coord": "B2", "character": {"name": "Emma", "profession": "Doctor"}, "status": "CRIMINAL", "initially_revealed": False,
             "clue": {"id": "C_B2", "type": "EXACTLY", "params": {"k": 1}, "region": ("col", "A"), "description": "Cột A có đúng 1 Criminal."}},
            {"coord": "C2", "character": {"name": "Frank", "profession": "Farmer"}, "status": "CRIMINAL", "initially_revealed": False,
             "clue": {"id": "C_C2", "type": "DIFFERENT", "params": {}, "region": ("cells", ["C2", "B3"]), "description": "Frank và Henry khác trạng thái nhau."}},
            {"coord": "A3", "character": {"name": "Grace", "profession": "Lawyer"}, "status": "INNOCENT", "initially_revealed": False,
             "clue": {"id": "C_A3", "type": "AT_MOST", "params": {"k": 1}, "region": ("row", 3), "description": "Hàng 3 có tối đa 1 Criminal."}},
            {"coord": "B3", "character": {"name": "Henry", "profession": "Astronaut"}, "status": "INNOCENT", "initially_revealed": False,
             "clue": {"id": "C_B3", "type": "DIFFERENT", "params": {}, "region": ("cells", ["B3", "C3"]), "description": "Henry và Iris khác trạng thái nhau."}},
            {"coord": "C3", "character": {"name": "Iris", "profession": "Guard"}, "status": "CRIMINAL", "initially_revealed": False,
             "clue": {"id": "C_C3", "type": "FACT", "params": {}, "region": ("cells", ["C3"]), "description": "Iris là Criminal."}}
        ]
    }

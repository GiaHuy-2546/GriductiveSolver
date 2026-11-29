from __future__ import annotations
from dataclasses import dataclass, field
from enum import Enum
from typing import Optional


class Status(str, Enum):
    """Vai trò thật (ẩn) của nhân vật trong trò chơi."""
    CRIMINAL = "CRIMINAL"
    INNOCENT = "INNOCENT"


class Classification(str, Enum):
    """
    Kết quả phân loại ô do Logic Agent / bộ giải DPLL tính toán:
    - CRIMINAL: Bắt buộc là Tội phạm (KB ∧ ¬C_i vô nghiệm).
    - INNOCENT: Bắt buộc là Vô tội (KB ∧ C_i vô nghiệm).
    - UNKNOWN: Chưa thể kết luận (cả 2 nhánh đều có nghiệm).
    - INCONSISTENT: Cơ sở tri thức tự mâu thuẫn (KB vô nghiệm).
    """
    CRIMINAL = "CRIMINAL"
    INNOCENT = "INNOCENT"
    UNKNOWN = "UNKNOWN"
    INCONSISTENT = "INCONSISTENT"


class VerdictResult(str, Enum):
    """
    Kết quả Game Engine trả về khi người chơi phán đoán:
    - ACCEPTED: Phán đoán đúng và chứng minh được; thẻ sẽ được lật.
    - NOT_PROVABLE: Chưa đủ căn cứ suy ra từ tri thức hiện tại (không được đoán mò).
    - CONTRADICTED: Phán đoán mâu thuẫn với trạng thái bắt buộc.
    - ALREADY_SOLVED: Ô này đã được mở ở bước trước đó.
    """
    ACCEPTED = "ACCEPTED"
    NOT_PROVABLE = "NOT_PROVABLE"
    CONTRADICTED = "CONTRADICTED"
    ALREADY_SOLVED = "ALREADY_SOLVED"


class ClueValidationError(ValueError):
    """Lỗi ném ra khi tham số hoặc vùng tham chiếu của manh mối không hợp lệ."""


class StopReason(str, Enum):
    """
    Lý do Logic Agent dừng vòng suy diễn:
    - SOLVED: Đã mở hết toàn bộ ô trên bàn cờ.
    - STUCK: Tri thức nhất quán nhưng không còn ô nào suy ra được (còn ô UNKNOWN).
    - CONTRADICTION: KB vô nghiệm hoặc phán đoán bị Game Engine từ chối.
    """
    SOLVED = "SOLVED"
    STUCK = "STUCK"
    CONTRADICTION = "CONTRADICTION"


class ClueType(str, Enum):
    """Các loại manh mối."""
    FACT = "FACT"
    SAME = "SAME"
    DIFFERENT = "DIFFERENT"
    EXACTLY = "EXACTLY"
    AT_LEAST = "AT_LEAST"
    AT_MOST = "AT_MOST"
    IMPLIES = "IMPLIES"          # Nếu A là Criminal thì B là Criminal (C_a -> C_b)
    MAJORITY = "MAJORITY"        # Đa số ô trong vùng là Criminal
    PARITY = "PARITY"            # Số người mang trạng thái `status` trong vùng là chẵn/lẻ
    COMPARE = "COMPARE"          # X có nhiều/ít/bằng số hàng xóm mang `status` so với Y
    CONNECTED = "CONNECTED"      # Những người mang `status` trên một dãy đứng liền nhau
    COMPOUND = "COMPOUND"        # Kết hợp đồng thời nhiều manh mối con (params["parts"])
    COUNT_WHERE = "COUNT_WHERE"  # Có đúng m nhóm (params["members"]) chứa đúng k người mang `status`
    FLAVOR = "FLAVOR"            # Lời thoại chuyện phiếm, không mang thông tin logic

@dataclass
class Clue:
    """
    Biểu diễn một manh mối logic gắn với ô cờ.

    Thuộc tính:
        id: Mã định danh duy nhất của manh mối (vd: 'C_A1').
        clue_type: Loại ràng buộc (vd: 'FACT', 'SAME', 'EXACTLY', ...).
        description: Nội dung mô tả cho người chơi đọc.
        params: Tham số bổ sung (vd: {'k': 2}, {'status': 'CRIMINAL'}).
        region_spec: Đặc tả vùng áp dụng, vd: ('row', 1), ('col', 'A'), ('neighbors', 'A1').
        referenced_cells: Danh sách tọa độ được tham chiếu (dùng để mã hóa CNF và tô sáng UI).
    """
    id: str
    clue_type: ClueType
    description: str
    params: dict = field(default_factory=dict)
    region_spec: Optional[tuple] = None
    referenced_cells: list[str] = field(default_factory=list)

    def __init__(self, id: str,
                 clue_type: ClueType,
                 description: str,
                 params: dict,
                 region_spec: Optional[tuple],
                 referenced_cells: list[str] ):
        self.id = id
        self.clue_type = clue_type
        self.description = description
        self.params = params
        self.region_spec = region_spec
        self.referenced_cells = referenced_cells



@dataclass
class Character:
    """
    Thông tin nhân vật tại một ô trên bàn cờ.

    Thuộc tính:
        name: Tên nhân vật (vd: 'An').
        profession: Nghề nghiệp (vd: 'Guard', 'Detective').
    """
    name: str
    profession: str

    def __init__(self, name: str, profession: str):
        self.name = name
        self.profession = profession


    def get_name(self) -> str:
        """Lấy tên nhân vật."""
        return self.name


    def get_profession(self) -> str:
        """Lấy nghề nghiệp nhân vật."""
        return self.profession



@dataclass
class Cell:
    """
    Biểu diễn một ô trên bàn cờ N x N.

    Thuộc tính:
        coord: Tọa độ ô (vd: 'A1', 'C2').
        character: Nhân vật ở ô này.
        hidden_status: Vai trò thật (do GameEngine giữ bí mật).
        clue: Manh mối gắn với ô.
        is_revealed: Thẻ đã lật (công khai) hay đang úp.
        proved_status: Trạng thái đã chứng minh và công khai (None nếu chưa lật).
    """
    coord: str
    character: Character
    hidden_status: Status
    clue: Clue
    is_revealed: bool = False
    proved_status: Optional[Status] = None
    def __init__(self,
                 coord: str,
                 character: Character,
                 hidden_status: Status,
                 clue: Clue,
                 is_revealed: bool,
                 proved_status: Optional[Status] = None):
        self.coord = coord
        self.character = character
        self.hidden_status = hidden_status
        self.clue = clue
        self.is_revealed = is_revealed
        self.proved_status = proved_status


    def get_name(self) -> str:
        """Lấy tên nhân vật ở ô này."""
        return self.character.get_name()

    def get_profession(self) -> str:
        """Lấy nghề nghiệp nhân vật ở ô này."""
        return self.character.get_profession()

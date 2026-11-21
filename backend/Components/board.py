from backend.Components.components import Cell, ClueValidationError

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
        """
        Chuyển đổi đặc tả vùng thành danh sách các tọa độ cụ thể.
        Raise ClueValidationError nếu vùng không hợp lệ (loại lạ, hàng/cột/ô ngoài bàn, ô trùng).
        """
        if not region_spec:
            return []
        rtype, val = region_spec
        rtype = rtype.lower()
        valid = set(self.get_all_coords())
        if rtype == "row":
            if not isinstance(val, int) or not 1 <= val <= self.size:
                raise ClueValidationError(f"row {val!r} is outside 1..{self.size}")
            return [self.to_coord(val - 1, c) for c in range(self.size)]
        elif rtype in ("col", "column"):
            letter = str(val).upper()
            if len(letter) != 1 or not 0 <= ord(letter) - ord("A") < self.size:
                raise ClueValidationError(f"column {val!r} is outside A..{chr(ord('A') + self.size - 1)}")
            col_idx = ord(letter) - ord("A")
            return [self.to_coord(r, col_idx) for r in range(self.size)]
        elif rtype == "neighbors":
            target = self.name_to_coord.get(val, val)
            if target not in valid:
                raise ClueValidationError(f"neighbors target {val!r} is not a cell on the board")
            return self.get_neighbors(target)
        elif rtype == "cells":
            cells = [self.name_to_coord.get(x, x) for x in val]
            bad = [c for c in cells if c not in valid]
            if bad:
                raise ClueValidationError(f"cells not on the board: {bad}")
            if len(set(cells)) != len(cells):
                raise ClueValidationError(f"duplicate cells in region: {cells}")
            return cells
        raise ClueValidationError(f"unknown region type {region_spec[0]!r}")

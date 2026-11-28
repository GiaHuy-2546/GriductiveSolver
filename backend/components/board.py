from backend.components.components import Cell, ClueValidationError

class Board:
    """Quản lý lưới N x N, chuyển đổi tọa độ và xác định các vùng (region)."""
    def __init__(self, size: int):
        self.size = size
        self.cells: dict[str, Cell] = {}
        self.name_to_coord: dict[str, str] = {}
        self.profession_to_coords: dict[str, list[str]] = {}   # filled by GameEngine before clues are resolved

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
        elif rtype == "all":
            return self.get_all_coords()
        elif rtype == "edges":
            n = self.size
            return [self.to_coord(r, c) for r in range(n) for c in range(n)
                    if r in (0, n - 1) or c in (0, n - 1)]
        elif rtype in ("above", "below", "left", "right"):
            target = self.name_to_coord.get(val, val)
            if target not in valid:
                raise ClueValidationError(f"{rtype} target {val!r} is not a cell on the board")
            r, c = self.parse_coord(target)
            if rtype == "above":
                return [self.to_coord(i, c) for i in range(0, r)]
            if rtype == "below":
                return [self.to_coord(i, c) for i in range(r + 1, self.size)]
            if rtype == "left":
                return [self.to_coord(r, j) for j in range(0, c)]
            return [self.to_coord(r, j) for j in range(c + 1, self.size)]
        elif rtype == "between":
            a, b = (self.name_to_coord.get(x, x) for x in val)
            if a not in valid or b not in valid:
                raise ClueValidationError(f"between cells not on the board: {val!r}")
            (r1, c1), (r2, c2) = self.parse_coord(a), self.parse_coord(b)
            if r1 == r2:
                lo, hi = sorted((c1, c2))
                return [self.to_coord(r1, j) for j in range(lo + 1, hi)]
            if c1 == c2:
                lo, hi = sorted((r1, r2))
                return [self.to_coord(i, c1) for i in range(lo + 1, hi)]
            raise ClueValidationError(f"between needs two cells in one row or column, got {val!r}")
        elif rtype == "profession":
            cells = self.profession_to_coords.get(val)
            if not cells:
                raise ClueValidationError(f"unknown profession {val!r}")
            return list(cells)
        elif rtype == "adjacent":   # the single cell directly above/below/left/right of a person ([] at the border)
            who, direction = val
            target = self.name_to_coord.get(who, who)
            if target not in valid:
                raise ClueValidationError(f"adjacent target {who!r} is not a cell on the board")
            r, c = self.parse_coord(target)
            dr, dc = {"above": (-1, 0), "below": (1, 0), "left": (0, -1), "right": (0, 1)}[direction]
            r, c = r + dr, c + dc
            return [self.to_coord(r, c)] if 0 <= r < self.size and 0 <= c < self.size else []
        elif rtype == "intersect":
            parts = [set(self.resolve_region(spec)) for spec in val]
            common = set.intersection(*parts) if parts else set()
            first = self.resolve_region(val[0])
            return [c for c in first if c in common]
        elif rtype == "cells":
            cells = [self.name_to_coord.get(x, x) for x in val]
            bad = [c for c in cells if c not in valid]
            if bad:
                raise ClueValidationError(f"cells not on the board: {bad}")
            if len(set(cells)) != len(cells):
                raise ClueValidationError(f"duplicate cells in region: {cells}")
            return cells
        raise ClueValidationError(f"unknown region type {region_spec[0]!r}")

    def resolve_clue(self, c_info: dict) -> tuple[dict, list[str]]:
        """
        Resolve a clue dict from puzzle data into (params, referenced_cells).
        - COMPARE: params["groups"] = the two neighbor sets being compared; cells = [X, Y].
        - COMPOUND: params["parts"] = sub-clues with their regions resolved to "cells"; cells = union.
        Other clue types just resolve their region.
        """
        ctype = str(getattr(c_info["type"], "value", c_info["type"])).upper()
        params = dict(c_info.get("params", {}))
        if ctype == "COMPOUND":
            parts, cells = [], []
            for part in params.get("parts", []):
                pparams, pcells = self.resolve_clue(part)
                ptype = str(getattr(part["type"], "value", part["type"])).upper()
                parts.append({"type": ptype, "params": pparams, "cells": pcells})
                cells.extend(c for c in pcells if c not in cells)
            params["parts"] = parts
            return params, cells
        if ctype == "COUNT_WHERE":   # members: region specs -> cell lists (members with no cell can never hold a person)
            members = [self.resolve_region(spec) for spec in params.pop("member_regions")]
            if params.get("k", 0) > 0:
                members = [m for m in members if m]
            params["members"] = members
            cells = []
            for m in members:
                cells.extend(c for c in m if c not in cells)
            return params, cells
        if ctype == "COMPARE" and "group_regions" in params:   # compare two explicit regions (rows, columns, ...)
            groups = [self.resolve_region(spec) for spec in params.pop("group_regions")]
            params["groups"] = groups
            return params, list(dict.fromkeys(c for g in groups for c in g))
        cells = self.resolve_region(c_info.get("region"))
        if ctype == "COMPARE":
            if len(cells) != 2:
                raise ClueValidationError(f"COMPARE needs exactly 2 cells, got {len(cells)}")
            params["groups"] = [self.get_neighbors(c) for c in cells]
        return params, cells

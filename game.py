"""
game.py - Định nghĩa logic game Griductive (Phần 4.1)
=====================================================
Chỉ chứa các định nghĩa cốt lõi của Phần 4.1:
- Bàn cờ, tọa độ, ô cờ, nhân vật, clue và vùng (region).
- Phân tách rõ 2 vai trò: GameEngine (giữ đáp án ẩn) & LogicAgent (chỉ nhận tri thức công khai).
- Cơ chế xử lý phán đoán: ACCEPTED, NOT_PROVABLE, CONTRADICTED.
- Các điều khiển: Load, Restart, Hint, Auto Solve và Highlight clue.
"""

import time
from typing import Optional
import solver
from backend.Components.board import Board
from backend.Components.components import (
    Cell,
    Character,
    Classification,
    Clue,
    ClueType,
    Status,
    VerdictResult,
)
from backend.cnf_encoder import CNFEncoder


class LogicAgent:
    """
    Vai trò 1: Logic Agent (Mục 4.1 & 4.4).
    Chỉ nhận tri thức công khai (revealed clues và proved statuses).
    KHÔNG ĐƯỢC PHÉP xem trạng thái ẩn (hidden_status) hay clue chưa lật.
    """
    def __init__(self, all_coords: list[str], heuristic: str = "min_var"):
        self.all_coords = all_coords
        self.proved_statuses: dict[str, Status] = {}
        self.revealed_clues: list[Clue] = []
        self.encoder = CNFEncoder(all_coords)
        self.dpll = solver.DPLLSolver(self.encoder, heuristic=heuristic)

    def add_revealed_card(self, coord: str, status: Status, clue: Clue):
        self.proved_statuses[coord] = status
        self.revealed_clues.append(clue)

    def query_status(self, coord: str) -> Classification:
        """Kiểm tra xem ô coord có bị ép buộc là CRIMINAL hoặc INNOCENT hay không."""
        if coord in self.proved_statuses:
            return Classification(self.proved_statuses[coord].value)
        classification, _ = self.dpll.classify_coord(
            self.revealed_clues,
            self.proved_statuses,
            coord
        )
        return classification

    def find_forced_verdicts(self) -> list[tuple[str, Status]]:
        """Tìm các ô hiện đang bị ép buộc trạng thái theo thứ tự row-major."""
        forced = []
        for coord in self.all_coords:
            if coord not in self.proved_statuses:
                st = self.query_status(coord)
                if st == Classification.CRIMINAL:
                    forced.append((coord, Status.CRIMINAL))
                elif st == Classification.INNOCENT:
                    forced.append((coord, Status.INNOCENT))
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
    def __init__(self, puzzle_data: dict, heuristic: str = "min_var"):
        self.puzzle_data = puzzle_data
        self.heuristic = heuristic
        self.board: Optional[Board] = None
        self.logic_agent: Optional[LogicAgent] = None
        self.load_puzzle(puzzle_data, heuristic=heuristic)

    def load_puzzle(self, puzzle_data: dict, heuristic: Optional[str] = None):
        """Khởi tạo hoặc nạp một câu đố mới."""
        if heuristic is not None:
            self.heuristic = heuristic
        self.board = Board(puzzle_data["size"])
        for item in puzzle_data["cells"]:
            self.board.name_to_coord[item["character"]["name"]] = item["coord"]

        for item in puzzle_data["cells"]:
            coord = item["coord"]
            c_info = item["clue"]
            ref_cells = self.board.resolve_region(c_info.get("region"))
            clue = Clue(
                id=c_info.get("id", f"C_{coord}"),
                clue_type=ClueType(c_info["type"]),
                description=c_info["description"],
                params=c_info.get("params", {}),
                region_spec=c_info.get("region"),
                referenced_cells=ref_cells
            )
            is_rev = item.get("initially_revealed", False)
            h_stat = Status(item["status"])
            self.board.cells[coord] = Cell(
                coord=coord,
                character=Character(
                    name=item["character"]["name"],
                    profession=item["character"]["profession"]
                ),
                hidden_status=h_stat,
                clue=clue,
                is_revealed=is_rev,
                proved_status=h_stat if is_rev else None
            )

        # Khởi tạo LogicAgent độc lập và chỉ nạp dữ liệu công khai ban đầu
        self.logic_agent = LogicAgent(self.board.get_all_coords(), heuristic=self.heuristic)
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
            return VerdictResult.ALREADY_SOLVED, f"{cell.get_name()} ({coord}) đã được giải trước đó."

        forced_status = self.logic_agent.query_status(coord)

        if forced_status in (Classification.UNKNOWN, Classification.INCONSISTENT):
            return VerdictResult.NOT_PROVABLE, f"Từ chối: Chưa đủ chứng cứ cho {cell.get_name()} ({coord}). Tuyệt đối không đoán mò!"

        if forced_status.value != guessed_status.value:
            return VerdictResult.CONTRADICTED, f"Từ chối: Mâu thuẫn logic! {cell.get_name()} ({coord}) bắt buộc phải là {forced_status.value}."

        # Chấp nhận phán đoán đúng
        cell.is_revealed = True
        cell.proved_status = guessed_status
        self.logic_agent.add_revealed_card(coord, guessed_status, cell.clue)
        return VerdictResult.ACCEPTED, f"Chính xác! {cell.get_name()} ({coord}) là {guessed_status.value}. Clue mở ra: \"{cell.clue.description}\""

    def get_hint(self) -> Optional[dict]:
        """Gợi ý nước đi kế tiếp (không nhìn trộm lời giải)."""
        hint = self.logic_agent.get_hint()
        if not hint:
            return None
        coord, st, reason = hint
        cell = self.board.cells[coord]
        return {"coord": coord, "name": cell.get_name(), "status": st, "reason": reason}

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

    def solve_with_metrics(self, heuristic: str = "min_var", wave_mode: bool = False) -> dict:
        """
        Chạy giải tự động và thu thập đầy đủ 6 nhóm chỉ số thực nghiệm (Mục 4.5):
        1. Số biến chính và biến phụ (primary_vars, aux_vars)
        2. Số mệnh đề CNF (initial_clauses, final_clauses, avg_clauses)
        3. Số lần gọi bộ giải SAT (sat_calls)
        4. Số lần rẽ nhánh, lan truyền đơn vị, và quay lui (decisions, propagations, backtracks)
        5. Số bước suy diễn (deduction_steps) hoặc số đợt lật bài (reveal_waves)
        6. Thời gian chạy (runtime)
        """
        self.load_puzzle(self.puzzle_data, heuristic=heuristic)
        start_time = time.perf_counter()

        _, init_kb_info = self.logic_agent.encoder.build_kb(
            self.logic_agent.revealed_clues,
            self.logic_agent.proved_statuses
        )
        clause_counts = [init_kb_info["num_clauses"]]

        step_count = 0
        wave_count = 0

        while not self.is_game_won():
            forced = self.logic_agent.find_forced_verdicts()
            if not forced:
                break
            wave_count += 1
            if wave_mode:
                for coord, st in forced:
                    self.submit_verdict(coord, st)
                    step_count += 1
                _, cur_kb = self.logic_agent.encoder.build_kb(
                    self.logic_agent.revealed_clues,
                    self.logic_agent.proved_statuses
                )
                clause_counts.append(cur_kb["num_clauses"])
            else:
                coord, st = forced[0]
                self.submit_verdict(coord, st)
                step_count += 1
                _, cur_kb = self.logic_agent.encoder.build_kb(
                    self.logic_agent.revealed_clues,
                    self.logic_agent.proved_statuses
                )
                clause_counts.append(cur_kb["num_clauses"])

        total_runtime = time.perf_counter() - start_time
        dpll_stats = self.logic_agent.dpll.cumulative_stats

        return {
            "puzzle_id": self.puzzle_data.get("id", "unknown"),
            "puzzle_name": self.puzzle_data.get("name", "unknown"),
            "size": self.puzzle_data.get("size", self.board.size),
            "heuristic": heuristic,
            "mode": "wave" if wave_mode else "step",
            "solved": self.is_game_won(),
            "solved_count": sum(1 for c in self.board.cells.values() if c.is_revealed),
            "total_cells": len(self.board.cells),
            "primary_vars": self.logic_agent.encoder.num_primary_vars,
            "aux_vars": 0,
            "initial_clauses": clause_counts[0],
            "final_clauses": clause_counts[-1],
            "avg_clauses": round(sum(clause_counts) / len(clause_counts), 2),
            "sat_calls": self.logic_agent.dpll.sat_calls,
            "decisions": dpll_stats.decisions,
            "propagations": dpll_stats.propagations,
            "backtracks": dpll_stats.backtracks,
            "dpll_runtime": round(dpll_stats.runtime, 4),
            "total_runtime": round(total_runtime, 4),
            "deduction_steps": step_count,
            "reveal_waves": wave_count
        }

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
             "clue": {"id": "C_A2", "type": "FACT", "params": {"status": Status.INNOCENT}, "region": ("cells", ["A2"]), "description": "David là Innocent."}},
            {"coord": "B2", "character": {"name": "Emma", "profession": "Doctor"}, "status": "CRIMINAL", "initially_revealed": False,
             "clue": {"id": "C_B2", "type": "EXACTLY", "params": {"k": 1}, "region": ("col", "A"), "description": "Cột A có đúng 1 Criminal."}},
            {"coord": "C2", "character": {"name": "Frank", "profession": "Farmer"}, "status": "CRIMINAL", "initially_revealed": False,
             "clue": {"id": "C_C2", "type": "DIFFERENT", "params": {}, "region": ("cells", ["C2", "B3"]), "description": "Frank và Henry khác trạng thái nhau."}},
            {"coord": "A3", "character": {"name": "Grace", "profession": "Lawyer"}, "status": "INNOCENT", "initially_revealed": False,
             "clue": {"id": "C_A3", "type": "AT_MOST", "params": {"k": 1}, "region": ("row", 3), "description": "Hàng 3 có tối đa 1 Criminal."}},
            {"coord": "B3", "character": {"name": "Henry", "profession": "Astronaut"}, "status": "INNOCENT", "initially_revealed": False,
             "clue": {"id": "C_B3", "type": "DIFFERENT", "params": {}, "region": ("cells", ["B3", "C3"]), "description": "Henry và Iris khác trạng thái nhau."}},
            {"coord": "C3", "character": {"name": "Iris", "profession": "Guard"}, "status": "CRIMINAL", "initially_revealed": False,
             "clue": {"id": "C_C3", "type": "FACT", "params": {"status": Status.CRIMINAL}, "region": ("cells", ["C3"]), "description": "Iris là Criminal."}}
        ]
    }

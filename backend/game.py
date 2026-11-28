"""
game.py - Game Engine (Phần 4.1) và Logic Agent (Phần 4.4) của Griductive
=========================================================================
- Bàn cờ, tọa độ, ô cờ, nhân vật, clue và vùng (region); nạp và kiểm tra puzzle.
- Phân tách rõ 2 vai trò: GameEngine (giữ đáp án ẩn) & LogicAgent (chỉ nhận tri thức công khai).
- Cơ chế xử lý phán đoán: ACCEPTED, NOT_PROVABLE, CONTRADICTED, ALREADY_SOLVED.
- Các điều khiển: Load, Restart, Hint, Auto Solve và Highlight clue.
- Logic Agent: phân loại mọi ô úp, chỉ chọn verdict bị ép buộc, vòng suy diễn `run`
  với StepTrace từng bước, StopReason (SOLVED / STUCK / CONTRADICTION) và RunResult.
"""

import time
import tracemalloc
from dataclasses import dataclass, field
from typing import Callable, Optional
from backend import solver
from backend.components.board import Board
from backend.components.components import (
    Cell,
    Character,
    Classification,
    Clue,
    ClueType,
    ClueValidationError,
    Status,
    StopReason,
    VerdictResult,
)
from backend.cnf_encoder import CNFEncoder


@dataclass
class StepTrace:
    """Một bước suy diễn của Logic Agent (Mục 4.4): clue dùng, câu hỏi SAT, kết luận, clue mới."""
    step: int
    wave: int
    coord: str
    conclusion: Status
    clues_used: list[dict]          # tập clue tối thiểu đủ để suy ra kết luận: {"id", "description"}
    queries: list[dict]             # [{"query": "KB ∧ ¬C_B2", "result": "UNSAT"}, ...]
    kb_clauses: int
    new_clue: Optional[dict] = None  # clue mở ra sau khi lật thẻ: {"id", "description"}

    def to_dict(self) -> dict:
        return {
            "step": self.step,
            "wave": self.wave,
            "coord": self.coord,
            "conclusion": self.conclusion.value,
            "clues_used": self.clues_used,
            "queries": self.queries,
            "kb_clauses": self.kb_clauses,
            "new_clue": self.new_clue,
        }


@dataclass
class RunResult:
    """Kết quả một lần chạy vòng suy diễn của Logic Agent."""
    steps: list[StepTrace] = field(default_factory=list)
    stop_reason: StopReason = StopReason.STUCK
    final_classification: dict[str, Classification] = field(default_factory=dict)
    waves: int = 0
    clause_counts: list[int] = field(default_factory=list)  # số mệnh đề KB: ban đầu + sau mỗi đợt/bước
    messages: list[str] = field(default_factory=list)


# reveal_fn(coord, status) -> (VerdictResult, message, clue mở ra hoặc None). Do Game Engine cung cấp.
RevealFn = Callable[[str, Status], tuple[VerdictResult, str, Optional[Clue]]]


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
        # cờ SAT (KB∧¬C, KB∧C) của lần classify_all gần nhất, theo coord - dùng cho trace
        self.last_flags: dict[str, tuple[bool, bool]] = {}

    def add_revealed_card(self, coord: str, status: Status, clue: Clue):
        self.proved_statuses[coord] = status
        self.revealed_clues.append(clue)

    def hidden_coords(self) -> list[str]:
        return [c for c in self.all_coords if c not in self.proved_statuses]

    def kb_size(self) -> int:
        _, info = self.encoder.build_kb(self.revealed_clues, self.proved_statuses)
        return info["num_clauses"]

    def kb_consistent(self) -> bool:
        """KB công khai hiện tại còn thỏa được không (False = dữ liệu mâu thuẫn)."""
        kb, info = self.encoder.build_kb(self.revealed_clues, self.proved_statuses)
        num_vars = info["num_primary_vars"] + info.get("num_aux_vars", 0)
        sat, _, _ = solver.dpll_solve(kb, num_vars, heuristic=self.dpll.heuristic)
        return sat

    def query_status(self, coord: str) -> Classification:
        """Kiểm tra xem ô coord có bị ép buộc là CRIMINAL hoặc INNOCENT hay không."""
        if coord in self.proved_statuses:
            return Classification(self.proved_statuses[coord].value)
        classification, _ = self.dpll.classify_coord(
            self.revealed_clues,
            self.proved_statuses,
            coord
        )
        self.last_flags[coord] = self.dpll.last_sat_flags
        return classification

    def classify_all(self) -> dict[str, Classification]:
        """
        Phân loại mọi ô úp: CRIMINAL / INNOCENT / UNKNOWN (hoặc INCONSISTENT nếu KB mâu thuẫn).
        Tối ưu:
        - Xây dựng KB_t một lần duy nhất cho toàn bộ lượt phân loại.
        - Lưu các nghiệm (witness models) tìm được trong quá trình giải để bỏ qua
          các nhánh đã biết chắc là SAT, giúp giảm mạnh số lần gọi SAT solver.
        """
        result: dict[str, Classification] = {}
        hidden = self.hidden_coords()
        self.last_flags = {}
        if not hidden:
            return result

        kb_clauses, kb_info = self.encoder.build_kb(self.revealed_clues, self.proved_statuses)
        num_vars = kb_info["num_primary_vars"] + kb_info.get("num_aux_vars", 0)
        heuristic = self.dpll.heuristic
        witness_models: list[dict[int, bool]] = []

        for coord in hidden:
            target_var = self.encoder.coord_to_var[coord]

            # Kiểm tra xem các nghiệm KB đã biết có chứng minh sẵn nhánh nào là SAT không
            sat_when_false: Optional[bool] = True if any(not m.get(target_var, False) for m in witness_models) else None
            sat_when_true: Optional[bool] = True if any(m.get(target_var, False) for m in witness_models) else None

            if sat_when_false is None:
                sat_f, assign_f, stats_f = solver.dpll_solve(
                    kb_clauses + [[-target_var]], num_vars, heuristic=heuristic
                )
                self.dpll.sat_calls += 1
                self.dpll.cumulative_stats.merge(stats_f)
                sat_when_false = sat_f
                if sat_f and assign_f is not None:
                    witness_models.append(assign_f)
                    if sat_when_true is None and assign_f.get(target_var, False):
                        sat_when_true = True

            if sat_when_true is None:
                sat_t, assign_t, stats_t = solver.dpll_solve(
                    kb_clauses + [[target_var]], num_vars, heuristic=heuristic
                )
                self.dpll.sat_calls += 1
                self.dpll.cumulative_stats.merge(stats_t)
                sat_when_true = sat_t
                if sat_t and assign_t is not None:
                    witness_models.append(assign_t)

            self.last_flags[coord] = (bool(sat_when_false), bool(sat_when_true))
            cls = solver._classify_from_sat_flags(bool(sat_when_false), bool(sat_when_true))
            if cls == Classification.INCONSISTENT:
                return {c: Classification.INCONSISTENT for c in hidden}
            result[coord] = cls

        return result

    @staticmethod
    def _forced_from(classification: dict[str, Classification]) -> list[tuple[str, Status]]:
        forced = []
        for coord, cls in classification.items():
            if cls == Classification.CRIMINAL:
                forced.append((coord, Status.CRIMINAL))
            elif cls == Classification.INNOCENT:
                forced.append((coord, Status.INNOCENT))
        return forced

    def find_forced_verdicts(self) -> list[tuple[str, Status]]:
        """Tìm các ô hiện đang bị ép buộc trạng thái theo thứ tự row-major."""
        return self._forced_from(self.classify_all())

    def current_stop_reason(self) -> Optional[StopReason]:
        """Lý do agent sẽ dừng nếu chạy ngay bây giờ: xong / kẹt / mâu thuẫn; None nếu còn nước đi."""
        if not self.hidden_coords():
            # Hết ô úp chưa đủ: KB cuối phải còn thỏa được
            return StopReason.SOLVED if self.kb_consistent() else StopReason.CONTRADICTION
        cls = self.classify_all()
        if any(v == Classification.INCONSISTENT for v in cls.values()):
            return StopReason.CONTRADICTION
        return None if self._forced_from(cls) else StopReason.STUCK

    def explain(self, coord: str, status: Status) -> list[Clue]:
        """
        Tập clue (đã lật) TỐI THIỂU đủ để suy ra coord == status (deletion-based).
        Giữ nguyên các proved statuses trong KB. Dùng dpll_solve trực tiếp nên
        không cộng vào sat_calls của thực nghiệm.
        """
        var = self.encoder.coord_to_var[coord]
        negated = [-var] if status == Status.CRIMINAL else [var]
        num_vars = self.encoder.num_primary_vars   # dpll_solve extends this to cover aux vars found in the clauses
        heuristic = self.dpll.heuristic

        def entails(clues: list[Clue]) -> bool:
            kb, _ = self.encoder.build_kb(clues, self.proved_statuses)
            sat, _, _ = solver.dpll_solve(kb + [negated], num_vars, heuristic=heuristic)
            return not sat

        support = list(self.revealed_clues)
        for clue in list(support):
            trial = [c for c in support if c is not clue]
            if entails(trial):
                support = trial
        return support

    @staticmethod
    def _clue_dict(clue: Clue) -> dict:
        return {"id": clue.id, "description": clue.description}

    def get_hint_detail(self) -> Optional[dict]:
        """Gợi ý ô tiếp theo kèm đúng tập clue đã giúp suy ra (không nhìn trộm đáp án ẩn)."""
        forced = self.find_forced_verdicts()
        if not forced:
            return None
        coord, st = forced[0]
        support = self.explain(coord, st)
        cells: list[str] = []
        for clue in support:
            for rc in clue.referenced_cells:
                if rc not in cells:
                    cells.append(rc)
        if support:
            reason = " + ".join(c.description for c in support)
        else:
            reason = "Suy ra trực tiếp từ các trạng thái đã mở trên bàn cờ."
        return {
            "coord": coord,
            "status": st,
            "reason": reason,
            "clue_ids": [c.id for c in support],
            "highlight_cells": cells,
        }

    def get_hint(self) -> Optional[tuple[str, Status, str]]:
        """Gợi ý ô có thể chứng minh tiếp theo mà không nhìn trộm đáp án ẩn."""
        detail = self.get_hint_detail()
        if not detail:
            return None
        return detail["coord"], detail["status"], detail["reason"]

    def run(self, reveal_fn: RevealFn, wave_mode: bool = False, skip_explain: bool = False) -> RunResult:
        """
        Vòng suy diễn của agent (Mục 4.4): phân loại mọi ô úp, lấy ô bị ép buộc, nhờ Game Engine
        lật thẻ (reveal_fn), ghi trace từng bước, lặp đến khi xong / kẹt / mâu thuẫn.
        - step mode: mỗi vòng xử lý 1 ô đầu tiên (row-major).
        - wave mode: mỗi vòng xử lý tất cả ô đang bị ép buộc.
        - skip_explain: bỏ qua bước tìm tập clue tối thiểu (dùng khi benchmark đo tốc độ thuần).
        """
        result = RunResult()
        result.clause_counts.append(self.kb_size())
        step_no = 0

        while True:
            if not self.hidden_coords():
                result.stop_reason = StopReason.SOLVED if self.kb_consistent() else StopReason.CONTRADICTION
                result.final_classification = {}
                break
            classification = self.classify_all()
            result.final_classification = classification
            if any(v == Classification.INCONSISTENT for v in classification.values()):
                result.stop_reason = StopReason.CONTRADICTION
                break
            forced = self._forced_from(classification)
            if not forced:
                result.stop_reason = StopReason.STUCK
                break

            result.waves += 1
            flags = dict(self.last_flags)
            batch = forced if wave_mode else forced[:1]
            for coord, status in batch:
                support = [] if skip_explain else self.explain(coord, status)
                kb_before = self.kb_size()
                verdict, msg, new_clue = reveal_fn(coord, status)
                result.messages.append(msg)
                if verdict != VerdictResult.ACCEPTED:
                    result.stop_reason = StopReason.CONTRADICTION
                    return result
                step_no += 1
                sat_f, sat_t = flags.get(coord, (True, True))
                result.steps.append(StepTrace(
                    step=step_no,
                    wave=result.waves,
                    coord=coord,
                    conclusion=status,
                    clues_used=[self._clue_dict(c) for c in support],
                    queries=[
                        {"query": f"KB ∧ ¬C_{coord}", "result": "SAT" if sat_f else "UNSAT"},
                        {"query": f"KB ∧ C_{coord}", "result": "SAT" if sat_t else "UNSAT"},
                    ],
                    kb_clauses=kb_before,
                    new_clue=self._clue_dict(new_clue) if new_clue else None,
                ))
                if not wave_mode:
                    result.clause_counts.append(self.kb_size())
            if wave_mode:
                result.clause_counts.append(self.kb_size())

        return result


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
        self._check_grid(puzzle_data["cells"])
        for item in puzzle_data["cells"]:
            self.board.name_to_coord[item["character"]["name"]] = item["coord"]
            self.board.profession_to_coords.setdefault(item["character"]["profession"], []).append(item["coord"])

        validator = CNFEncoder(self.board.get_all_coords())
        for item in puzzle_data["cells"]:
            coord = item["coord"]
            c_info = item["clue"]
            try:
                params, ref_cells = self.board.resolve_clue(c_info)
            except ClueValidationError as exc:
                raise ClueValidationError(f"[{c_info.get('id', 'C_' + coord)}] at {coord}: {exc}") from exc
            clue = Clue(
                id=c_info.get("id", f"C_{coord}"),
                clue_type=ClueType(c_info["type"]),
                description=c_info["description"],
                params=params,
                region_spec=c_info.get("region"),
                referenced_cells=ref_cells
            )
            try:
                validator.validate_clue(clue)
            except ClueValidationError as exc:
                raise ClueValidationError(f"at {coord}: {exc}") from exc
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

        # Chỉ puzzle cố ý mâu thuẫn (ca thất bại khi thực nghiệm) mới được bỏ qua kiểm tra
        if not puzzle_data.get("expect_contradiction", False):
            self._check_hidden_solution()

        # Khởi tạo LogicAgent độc lập và chỉ nạp dữ liệu công khai ban đầu
        self.logic_agent = LogicAgent(self.board.get_all_coords(), heuristic=self.heuristic)
        for cell in self.board.cells.values():
            if cell.is_revealed:
                self.logic_agent.add_revealed_card(cell.coord, cell.proved_status, cell.clue)

    def _check_grid(self, items: list[dict]):
        """Mỗi ô của lưới phải được khai báo đúng một lần."""
        expected = self.board.get_all_coords()
        coords = [item["coord"] for item in items]
        missing = [c for c in expected if c not in coords]
        unknown = [c for c in coords if c not in expected]
        duplicated = sorted({c for c in coords if coords.count(c) > 1})
        if missing or unknown or duplicated:
            raise ClueValidationError(
                f"invalid board: missing cells {missing}, unknown cells {unknown}, duplicated cells {duplicated}"
            )

    def _check_hidden_solution(self):
        """
        Kiểm tra dữ liệu màn: đáp án ẩn phải thỏa mọi clue. Chỉ Game Engine làm việc này
        (Logic Agent không nhận đáp án). Khi đã thỏa, mọi verdict agent chứng minh được
        đều trùng đáp án ẩn.
        """
        solution = {coord: cell.hidden_status for coord, cell in self.board.cells.items()}
        encoder = CNFEncoder(self.board.get_all_coords())
        for coord, cell in self.board.cells.items():
            kb, info = encoder.build_kb([cell.clue], solution)
            num_vars = info["num_primary_vars"] + info.get("num_aux_vars", 0)
            sat, _, _ = solver.dpll_solve(kb, num_vars, heuristic=self.heuristic)
            if not sat:
                raise ClueValidationError(f"[{cell.clue.id}] at {coord}: clue is false for the hidden solution")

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
        """Gợi ý nước đi kế tiếp kèm đúng clue giúp suy ra (không nhìn trộm lời giải)."""
        hint = self.logic_agent.get_hint_detail()
        if not hint:
            return None
        cell = self.board.cells[hint["coord"]]
        return {"name": cell.get_name(), **hint}

    def stop_reason(self) -> Optional[StopReason]:
        """Lý do agent dừng nếu chạy lúc này: SOLVED / STUCK / CONTRADICTION; None nếu còn nước đi."""
        return self.logic_agent.current_stop_reason()

    def _reveal(self, coord: str, status: Status):
        """reveal_fn đưa cho Logic Agent: lật thẻ qua submit_verdict, trả thêm clue mới mở ra."""
        res, msg = self.submit_verdict(coord, status)
        new_clue = self.board.cells[coord].clue if res == VerdictResult.ACCEPTED else None
        return res, msg, new_clue

    def auto_solve_with_trace(self, wave_mode: bool = False) -> RunResult:
        """Chạy vòng suy diễn của Logic Agent đến khi xong / kẹt / mâu thuẫn, kèm trace từng bước."""
        return self.logic_agent.run(self._reveal, wave_mode=wave_mode)

    def auto_solve(self) -> list[str]:
        """Tự động giải toàn bộ bảng theo luồng suy luận logic."""
        return self.auto_solve_with_trace().messages

    def is_game_won(self) -> bool:
        """Kiểm tra toàn bộ ô đã được lật mở hay chưa."""
        return all(c.is_revealed for c in self.board.cells.values())

    def solve_with_metrics(self, heuristic: str = "min_var", wave_mode: bool = False) -> dict:
        """
        Chạy giải tự động và thu thập đầy đủ các nhóm chỉ số thực nghiệm (Mục 4.5 + so sánh thuật toán):
        1. Thời gian (solver_runtime_ms, total_runtime_ms, dpll_runtime, total_runtime)
        2. Bộ nhớ (peak_memory_kb, allocated_memory_kb) đo bằng tracemalloc
        3. Số bước & truy vấn (deduction_steps, reveal_waves, sat_calls)
        4. Thao tác nội tại (decisions, propagations, backtracks, total_operations, avg_ops_per_query)
        5. Quy mô KB (primary_vars, aux_vars, initial_clauses, final_clauses, avg_clauses)
        """
        # Bước 1: Đo thời gian thuần (không bật tracemalloc để tránh làm chậm gấp 3-4x)
        self.load_puzzle(self.puzzle_data, heuristic=heuristic)
        start_time = time.perf_counter()
        run = self.logic_agent.run(self._reveal, wave_mode=wave_mode, skip_explain=True)
        total_runtime = time.perf_counter() - start_time

        step_count = len(run.steps)
        wave_count = run.waves
        clause_counts = run.clause_counts
        dpll_stats = self.logic_agent.dpll.cumulative_stats
        sat_calls = self.logic_agent.dpll.sat_calls
        total_ops = dpll_stats.decisions + dpll_stats.propagations + dpll_stats.backtracks
        avg_ops = round(total_ops / sat_calls, 2) if sat_calls > 0 else 0.0

        # Bước 2: Đo bộ nhớ tiêu thụ đỉnh trên lượt phân loại KB ban đầu bằng tracemalloc
        mem_probe = GameEngine(self.puzzle_data, heuristic=heuristic)
        was_tracing = tracemalloc.is_tracing()
        if not was_tracing:
            tracemalloc.start()
        else:
            tracemalloc.reset_peak()
        mem_before, _ = tracemalloc.get_traced_memory()
        mem_probe.logic_agent.classify_all()
        mem_after, peak_mem = tracemalloc.get_traced_memory()
        if not was_tracing:
            tracemalloc.stop()

        peak_kb = round(max(0, peak_mem - mem_before) / 1024.0, 2) if was_tracing else round(peak_mem / 1024.0, 2)
        alloc_kb = round(max(0, mem_after - mem_before) / 1024.0, 2)

        algo_labels = {
            "min_var": "DPLL",
            "moms": "DPLL (MOMS)",
            "vuong_hao": "Vương Hạo",
            "wang": "Vương Hạo",
        }

        return {
            "algorithm": heuristic,
            "algorithm_name": algo_labels.get(heuristic, heuristic),
            "puzzle_id": self.puzzle_data.get("id", "unknown"),
            "puzzle_name": self.puzzle_data.get("name", "unknown"),
            "size": self.puzzle_data.get("size", self.board.size),
            "heuristic": heuristic,
            "mode": "wave" if wave_mode else "step",
            "solved": self.is_game_won(),
            "solved_count": sum(1 for c in self.board.cells.values() if c.is_revealed),
            "total_cells": len(self.board.cells),
            "primary_vars": self.logic_agent.encoder.num_primary_vars,
            "aux_vars": self.logic_agent.encoder.aux_var_counter - self.logic_agent.encoder.num_primary_vars - 1,
            "initial_clauses": clause_counts[0],
            "final_clauses": clause_counts[-1],
            "avg_clauses": round(sum(clause_counts) / len(clause_counts), 2),
            "sat_calls": sat_calls,
            "decisions": dpll_stats.decisions,
            "propagations": dpll_stats.propagations,
            "backtracks": dpll_stats.backtracks,
            "total_operations": total_ops,
            "avg_ops_per_query": avg_ops,
            "dpll_runtime": round(dpll_stats.runtime, 6),
            "solver_runtime_ms": round(dpll_stats.runtime * 1000.0, 3),
            "total_runtime": round(total_runtime, 6),
            "total_runtime_ms": round(total_runtime * 1000.0, 3),
            "peak_memory_kb": peak_kb,
            "allocated_memory_kb": alloc_kb,
            "deduction_steps": step_count,
            "reveal_waves": wave_count,
            "stop_reason": run.stop_reason.value,
            "verdict_sequence": [(t.coord, t.conclusion.value) for t in run.steps],
        }

    def compare_algorithms(
        self,
        wave_mode: bool = False,
        algorithms: Optional[list[str]] = None
    ) -> dict:
        """
        Chạy so sánh DPLL và Thuật giải Vương Hạo trên cùng puzzle hiện tại.
        Thực thi trên các GameEngine độc lập để không ảnh hưởng bàn cờ đang chơi.
        """
        targets = algorithms or ["min_var", "vuong_hao"]
        results: list[dict] = []
        sequences: list[list[tuple[str, str]]] = []

        for algo in targets:
            clone = GameEngine(self.puzzle_data, heuristic=algo)
            metrics = clone.solve_with_metrics(heuristic=algo, wave_mode=wave_mode)
            sequences.append(metrics.pop("verdict_sequence", []))
            results.append(metrics)

        consistent = len({tuple(seq) for seq in sequences}) <= 1 and all(r["solved"] for r in results)
        fastest = min(results, key=lambda r: r["total_runtime_ms"]) if results else None
        lowest_mem = min(results, key=lambda r: r["peak_memory_kb"]) if results else None
        fewest_ops = min(results, key=lambda r: r["total_operations"]) if results else None

        return {
            "puzzle_id": self.puzzle_data.get("id", "sample"),
            "puzzle_name": self.puzzle_data.get("name", "Griductive Puzzle"),
            "size": self.board.size,
            "mode": "wave" if wave_mode else "step",
            "consistent_verdicts": consistent,
            "summary": {
                "fastest_solver": fastest["algorithm_name"] if fastest else None,
                "lowest_memory": lowest_mem["algorithm_name"] if lowest_mem else None,
                "fewest_operations": fewest_ops["algorithm_name"] if fewest_ops else None,
            },
            "results": results,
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

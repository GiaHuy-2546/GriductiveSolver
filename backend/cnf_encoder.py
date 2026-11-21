from __future__ import annotations
import itertools
from backend.Components.components import Clue, ClueType, ClueValidationError, Status


class CNFEncoder:
    """
    Standard Propositional Logic Mapping:
    - Primary variable C_i corresponds to character/coordinate i.
    - C_i = True  (+var): Character i is a CRIMINAL.
    - C_i = False (-var): Character i is an INNOCENT.

    Converts all core clue templates to CNF clauses and builds KB_t.
    """

    def __init__(self, all_coords: list[str]):
        """
        Initializes the deterministic variable mapping.
        Coordinates are sorted lexicographically (e.g., A1, A2, ..., C3).
        """
        sorted_coords = sorted(all_coords)
        self.coord_to_var: dict[str, int] = {c: i + 1 for i, c in enumerate(sorted_coords)}
        self.var_to_coord: dict[int, str] = {i + 1: c for i, c in enumerate(sorted_coords)}
        self.num_primary_vars: int = len(sorted_coords)
        self.aux_var_counter: int = self.num_primary_vars + 1

    def _get_var(self, coord: str) -> int:
        """Returns the positive integer variable assigned to the given coordinate."""
        return self.coord_to_var[coord]


    def encode_fact(self, target_coord: str, is_criminal: bool) -> list[list[int]]:
        """
        FACT: A named person has a given status.
        - Criminal: Unit clause (+var)
        - Innocent: Unit clause (-var)
        """
        var = self._get_var(target_coord)
        return [[var if is_criminal else -var]]

    def encode_same(self, coord_a: str, coord_b: str) -> list[list[int]]:
        """
        SAME: Two named people have the same status (C_a <-> C_b).
        CNF: (C_a v ~C_b) ^ (~C_a v C_b)
        """
        va = self._get_var(coord_a)
        vb = self._get_var(coord_b)
        return [[va, -vb], [-va, vb]]

    def encode_different(self, coord_a: str, coord_b: str) -> list[list[int]]:
        """
        DIFFERENT: Two named people have different statuses (C_a xor C_b).
        CNF: (C_a v C_b) ^ (~C_a v ~C_b)
        """
        va = self._get_var(coord_a)
        vb = self._get_var(coord_b)
        return [[va, vb], [-va, -vb]]

    def encode_implies(self, coord_a: str, coord_b: str) -> list[list[int]]:
        """
        IMPLIES (Extension 1): If person A is criminal, then person B is criminal (C_a -> C_b).
        CNF: ~C_a v C_b
        """
        va = self._get_var(coord_a)
        vb = self._get_var(coord_b)
        return [[-va, vb]]

    def encode_majority(self, region_coords: list[str], is_criminal: bool = True) -> list[list[int]]:
        """
        MAJORITY (Extension 2): Majority of people in the region satisfy the target role.
        Equivalent to AT_LEAST(k) with k = len(region_coords) // 2 + 1.
        """
        k = len(region_coords) // 2 + 1
        return self.encode_at_least(region_coords, k, is_criminal)

    def encode_at_least(self, region_coords: list[str], k: int, is_criminal: bool = True) -> list[list[int]]:
        """
        AT_LEAST: At least k people in the region satisfy the target role.
        - is_criminal=True:  sum(C_i) >= k
        - is_criminal=False: sum(~C_i) >= k

        Direct combinatorial encoding:
        In every subset of size (|R| - k + 1), at least one person must have the target status.
        """
        vars_list = [self._get_var(c) for c in region_coords]
        n = len(vars_list)

        if k <= 0:
            return []  # Trivially satisfied
        if k > n:
            return [[]]  # Impossible (empty clause = UNSAT)

        subset_size = n - k + 1
        clauses: list[list[int]] = []
        for comb in itertools.combinations(vars_list, subset_size):
            clause = [v if is_criminal else -v for v in comb]
            clauses.append(clause)
        return clauses

    def encode_at_most(self, region_coords: list[str], k: int, is_criminal: bool = True) -> list[list[int]]:
        """
        AT_MOST: At most k people in the region satisfy the target role.
        - is_criminal=True:  sum(C_i) <= k
        - is_criminal=False: sum(~C_i) <= k

        Direct combinatorial encoding:
        In every subset of size (k + 1), they cannot all simultaneously have the target status.
        """
        vars_list = [self._get_var(c) for c in region_coords]
        n = len(vars_list)

        if k < 0:
            return [[]]  # Impossible (UNSAT)
        if k >= n:
            return []  # Trivially satisfied

        clauses: list[list[int]] = []
        for comb in itertools.combinations(vars_list, k + 1):
            clause = [-v if is_criminal else v for v in comb]
            clauses.append(clause)
        return clauses

    def encode_exactly(self, region_coords: list[str], k: int, is_criminal: bool = True) -> list[list[int]]:
        """
        EXACTLY: Exactly k people in the region satisfy the target role.
        CNF: AT_LEAST(k) ^ AT_MOST(k)
        """
        return (self.encode_at_least(region_coords, k, is_criminal) +
                self.encode_at_most(region_coords, k, is_criminal))

    def validate_clue(self, clue: Clue) -> None:
        """
        Validates clue parameters and referenced cells (Section 4.2).
        Raises ClueValidationError("[<clue id>] <reason>") on the first problem found.
        """
        def fail(reason: str):
            raise ClueValidationError(f"[{clue.id}] {reason}")

        try:
            ctype = ClueType(str(getattr(clue.clue_type, "value", clue.clue_type)).upper())
        except ValueError:
            fail(f"unsupported clue type: {clue.clue_type!r}")

        cells = clue.referenced_cells
        params = clue.params or {}
        if not cells:
            fail("clue references no cells")
        if len(set(cells)) != len(cells):
            fail(f"duplicate cells in region: {cells}")
        unknown = [c for c in cells if c not in self.coord_to_var]
        if unknown:
            fail(f"unknown cells: {unknown}")

        if "status" in params and params["status"] not in (Status.CRIMINAL, Status.INNOCENT):
            fail(f"invalid status {params['status']!r} (expected CRIMINAL or INNOCENT)")

        if ctype == ClueType.FACT:
            if len(cells) != 1:
                fail(f"FACT needs exactly 1 cell, got {len(cells)}")
            if "status" not in params:
                fail("FACT requires a 'status' parameter")
        elif ctype in (ClueType.SAME, ClueType.DIFFERENT, ClueType.IMPLIES):
            if len(cells) != 2:
                fail(f"{ctype.value} needs exactly 2 cells, got {len(cells)}")
        elif ctype in (ClueType.EXACTLY, ClueType.AT_LEAST, ClueType.AT_MOST):
            k = params.get("k")
            if not isinstance(k, int) or isinstance(k, bool):
                fail(f"{ctype.value} requires an integer 'k', got {k!r}")
            if not 0 <= k <= len(cells):
                fail(f"k={k} out of range 0..{len(cells)}")
        elif ctype == ClueType.MAJORITY and "k" in params:
            fail("MAJORITY derives k from the region; do not pass 'k'")

    def encode_clue(self, clue: Clue) -> list[list[int]]:
        """
        Dispatches a Clue object to its corresponding CNF encoder method.
        Validates the clue first (raises ClueValidationError).
        """
        self.validate_clue(clue)
        ctype = clue.clue_type.upper()
        cells = clue.referenced_cells
        params = clue.params

        is_crim = params.get("status", Status.CRIMINAL) == Status.CRIMINAL

        if ctype == ClueType.FACT:
            return self.encode_fact(cells[0], is_crim)
        elif ctype == ClueType.SAME:
            return self.encode_same(cells[0], cells[1])
        elif ctype == ClueType.DIFFERENT:
            return self.encode_different(cells[0], cells[1])
        elif ctype == ClueType.EXACTLY:
            return self.encode_exactly(cells, params["k"], is_crim)
        elif ctype == ClueType.AT_LEAST:
            return self.encode_at_least(cells, params["k"], is_crim)
        elif ctype == ClueType.AT_MOST:
            return self.encode_at_most(cells, params["k"], is_crim)
        elif ctype == ClueType.IMPLIES:
            return self.encode_implies(cells[0], cells[1])
        elif ctype == ClueType.MAJORITY:
            return self.encode_majority(cells, is_crim)
        else:
            raise ValueError(f"Unsupported clue type: {ctype}")

    # =========================================================================
    # KNOWLEDGE BASE CONSTRUCTION (Section 3.3 & 4.2)
    # =========================================================================

    def build_kb(self, revealed_clues: list[Clue], proved_statuses: dict[str, Status]) -> tuple[list[list[int]], dict]:
        """
        Builds the public knowledge base KB_t at deduction step t:
        KB_t = CNF(revealed clues) ^ (unit clauses for proved verdicts).

        Returns:
            Tuple of (kb_clauses, stats_dictionary).
        """
        kb_clauses: list[list[int]] = []

        # 1. Add CNF clauses from all revealed clues
        for clue in revealed_clues:
            kb_clauses.extend(self.encode_clue(clue))

        # 2. Add unit clauses for all proved verdicts
        for coord, status in proved_statuses.items():
            var = self._get_var(coord)
            if status == Status.CRIMINAL :
                kb_clauses.append([var])
            else:
                kb_clauses.append([-var])

        stats = {
            "num_primary_vars": self.num_primary_vars,
            "num_aux_vars": 0,
            "num_clauses": len(kb_clauses),
        }
        return kb_clauses, stats

    # =========================================================================
    # DIRECT SEMANTIC EVALUATOR (Section 4.2)
    # =========================================================================

    def evaluate_clue_semantically(self, clue: Clue, assignment: dict[str, bool]) -> bool:
        """
        Direct semantic evaluator.
        Given a complete assignment (coord -> True if Criminal, False if Innocent),
        evaluates whether the clue holds without calling the CNF encoder or solver.
        """
        ctype = clue.clue_type.upper()
        cells = clue.referenced_cells
        params = clue.params
        is_crim = params.get("status", Status.CRIMINAL) == Status.CRIMINAL

        if ctype == ClueType.FACT:
            return assignment[cells[0]] == is_crim
        elif ctype == ClueType.SAME:
            return assignment[cells[0]] == assignment[cells[1]]
        elif ctype == ClueType.DIFFERENT:
            return assignment[cells[0]] != assignment[cells[1]]
        elif ctype in (ClueType.EXACTLY, ClueType.AT_LEAST, ClueType.AT_MOST):
            count = sum(1 for c in cells if assignment[c] == is_crim)
            k = params["k"]
            if ctype == ClueType.EXACTLY:
                return count == k
            elif ctype == ClueType.AT_LEAST:
                return count >= k
            elif ctype == ClueType.AT_MOST:
                return count <= k
        elif ctype == ClueType.IMPLIES:
            return (not assignment[cells[0]]) or assignment[cells[1]]
        elif ctype == ClueType.MAJORITY:
            count = sum(1 for c in cells if assignment[c] == is_crim)
            k = len(cells) // 2 + 1
            return count >= k
        return False

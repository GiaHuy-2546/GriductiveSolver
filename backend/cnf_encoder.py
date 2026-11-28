from __future__ import annotations
import itertools
import math
from backend.components.components import Clue, ClueType, ClueValidationError, Status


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
        self._aux_cache: dict[tuple, list[int]] = {}   # (clue id, label) -> stable aux variable ids
        self._ctx: str = ""                            # id of the clue being encoded (aux key)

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

    BIG_COST = 3000           # above this many clauses a direct (combinatorial) count encoding switches to a counter
    MAX_BIG_CELLS = 25        # counter-based encodings (aux variables) handle regions up to a whole 5x5 board

    @property
    def total_vars(self) -> int:
        return self.aux_var_counter - 1

    def _aux(self, label, n: int) -> list[int]:
        """n fresh aux variables, stable across repeated encodings of the same clue (key: clue id + label)."""
        key = (self._ctx, label, n)
        if key not in self._aux_cache:
            self._aux_cache[key] = list(range(self.aux_var_counter, self.aux_var_counter + n))
            self.aux_var_counter += n
        return self._aux_cache[key]

    def _lits(self, cells: list[str], is_criminal: bool) -> list[int]:
        return [self._get_var(c) if is_criminal else -self._get_var(c) for c in cells]

    @staticmethod
    def _count_cost(n: int, k: int) -> int:
        return max(math.comb(n, max(n - k + 1, 0)), math.comb(n, min(k + 1, n)))

    def _counter(self, lits: list[int], upto: int, label) -> tuple[list, list[list[int]]]:
        """
        Unary counter (full definitional, so it is exact): returns (s, clauses) with s[j] (j=1..upto, s[0] unused)
        a literal that is true iff at least j of `lits` are true; None = constant False.
        """
        clauses: list[list[int]] = []
        pool = iter(self._aux(("cnt", label), len(lits) * upto))
        prev: list = [True] + [None] * upto
        for x in lits:
            new: list = [True] + [None] * upto
            for j in range(1, upto + 1):
                p, q = prev[j], prev[j - 1]
                if p is None and q is None:
                    continue
                if p is None and q is True:
                    new[j] = x
                    continue
                v = next(pool)
                new[j] = v
                if p is not None:
                    clauses.append([-p, v])
                clauses.append([-x, v] if q is True else [-x, -q, v])
                clauses.append([-v, x] + ([p] if p is not None else []))
                if q is not True:
                    clauses.append([-v] + ([p] if p is not None else []) + [q])
            prev = new
        return prev, clauses

    def _count_big(self, lits: list[int], op: str, k: int, label="c") -> list[list[int]]:
        """AT_LEAST / AT_MOST / EXACTLY k true literals via a counter (for regions too large to enumerate)."""
        n = len(lits)
        if (op in ("at_least", "exactly") and k > n) or (op in ("at_most", "exactly") and k < 0):
            return [[]]
        s, clauses = self._counter(lits, min(k + 1, n), label)
        if op in ("at_least", "exactly") and k > 0:
            clauses.append([s[k]])
        if op in ("at_most", "exactly") and k + 1 <= n:
            clauses.append([-s[k + 1]])
        return clauses

    def _count_lits(self, lits: list[int], op: str, k: int, label="c") -> list[list[int]]:
        """Count constraint on literals: combinatorial when small, counter when large."""
        n = len(lits)
        if self._count_cost(n, max(0, min(k, n))) <= self.BIG_COST:
            out: list[list[int]] = []
            if op in ("at_least", "exactly") and k > 0:
                out += [[]] if k > n else [list(c) for c in itertools.combinations(lits, n - k + 1)]
            if op in ("at_most", "exactly"):
                out += [[]] if k < 0 else ([] if k >= n else [[-l for l in c] for c in itertools.combinations(lits, k + 1)])
            return out
        return self._count_big(lits, op, k, label)

    def _xor_chain(self, lits: list[int], label) -> tuple[int, list[list[int]]]:
        """Literal that is true iff an odd number of `lits` are true (chain of XOR aux variables)."""
        cur, clauses = lits[0], []
        aux = iter(self._aux(("xor", label), len(lits)))
        for x in lits[1:]:
            v = next(aux)
            clauses += [[-v, cur, x], [-v, -cur, -x], [v, -cur, x], [v, cur, -x]]
            cur = v
        return cur, clauses

    def _compare_big(self, only_a: list[str], only_b: list[str], op: str, is_criminal: bool) -> list[list[int]]:
        """COMPARE for groups whose symmetric difference is too large for a truth table (two counters)."""
        if op == "fewer":
            only_a, only_b, op = only_b, only_a, "more"
        m = max(len(only_a), len(only_b))
        sa, ca = self._counter(self._lits(only_a, is_criminal), m, "A")
        sb, cb = self._counter(self._lits(only_b, is_criminal), m, "B")
        clauses = ca + cb
        if op == "equal":
            for j in range(1, m + 1):
                a, b = sa[j], sb[j]
                if a is None and b is None:
                    continue
                if a is None:
                    clauses.append([-b])
                elif b is None:
                    clauses.append([-a])
                else:
                    clauses += [[-a, b], [a, -b]]
            return clauses
        witnesses = []   # more: exists j with (A >= j) and not (B >= j)
        t = iter(self._aux("cmp", m))
        for j in range(1, m + 1):
            if sa[j] is None:
                continue
            w = next(t)
            witnesses.append(w)
            clauses.append([-w, sa[j]])
            if sb[j] is not None:
                clauses.append([-w, -sb[j]])
        return clauses + [witnesses]

    def _member_literals(self, members: list[list[str]], k: int, is_criminal: bool) -> tuple[list[int], list[list[int]]]:
        """For each member group: a literal that is true iff exactly k of its people have the target role."""
        lits, clauses = [], []
        for i, cells in enumerate(members):
            if len(cells) == 1 and k in (0, 1):
                v = self._get_var(cells[0])
                lits.append(v if (k == 1) == is_criminal else -v)
                continue
            a = self._aux(("mem", i), 1)[0]
            vs = [self._get_var(c) for c in cells]
            for bits in itertools.product((False, True), repeat=len(vs)):
                holds = sum(1 for b in bits if b == is_criminal) == k
                clauses.append([-v if b else v for v, b in zip(vs, bits)] + [a if holds else -a])
            lits.append(a)
        return lits, clauses

    MAX_TABLE_CELLS = 10      # truth-table encodings enumerate 2^n assignments of the scope
    MAX_CLAUSES = 20000       # reject combinatorial encodings that would explode

    def _truth_table(self, cells: list[str], predicate) -> list[list[int]]:
        """One blocking clause per assignment of `cells` that violates `predicate(bits)` (bits: tuple of bool)."""
        variables = [self._get_var(c) for c in cells]
        clauses: list[list[int]] = []
        for bits in itertools.product((False, True), repeat=len(variables)):
            if not predicate(bits):
                clauses.append([-v if b else v for v, b in zip(variables, bits)])
        return clauses

    @staticmethod
    def _compare_scope(groups: list[list[str]]) -> tuple[list[str], list[str], list[str]]:
        """Shared cells cancel out when comparing counts: only the symmetric difference matters."""
        a, b = set(groups[0]), set(groups[1])
        only_a, only_b = sorted(a - b), sorted(b - a)
        return only_a + only_b, only_a, only_b

    def encode_parity(self, cells: list[str], odd: bool, is_criminal: bool) -> list[list[int]]:
        """PARITY: the number of people in `cells` with the target role is odd / even."""
        return self._truth_table(cells, lambda bits: (sum(1 for b in bits if b == is_criminal) % 2 == 1) == odd)

    def encode_compare(self, groups: list[list[str]], op: str, is_criminal: bool) -> list[list[int]]:
        """COMPARE: count(group A) {more, fewer, equal} count(group B), counting the target role."""
        scope, only_a, only_b = self._compare_scope(groups)
        na = len(only_a)

        def predicate(bits):
            ca = sum(1 for b in bits[:na] if b == is_criminal)
            cb = sum(1 for b in bits[na:] if b == is_criminal)
            return {"more": ca > cb, "fewer": ca < cb, "equal": ca == cb}[op]
        return self._truth_table(scope, predicate)

    def encode_connected(self, ordered_cells: list[str], is_criminal: bool) -> list[list[int]]:
        """CONNECTED: no gap between two target-role people in the line (forbid s_i & ~s_j & s_k)."""
        lits = [self._get_var(c) if is_criminal else -self._get_var(c) for c in ordered_cells]
        return [[-lits[i], lits[j], -lits[k]]
                for i, j, k in itertools.combinations(range(len(lits)), 3)]

    @staticmethod
    def _part_clue(clue: Clue, index: int, part: dict) -> Clue:
        """Build a Clue object for one part of a COMPOUND clue."""
        return Clue(f"{clue.id}.{index + 1}", ClueType(part["type"]), "", part.get("params", {}), None, part["cells"])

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
        if not cells and ctype != ClueType.FLAVOR:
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
            if len(cells) > self.MAX_BIG_CELLS:
                fail(f"region too large ({len(cells)} > {self.MAX_BIG_CELLS} cells)")
        elif ctype == ClueType.MAJORITY:
            if "k" in params:
                fail("MAJORITY derives k from the region; do not pass 'k'")
            if len(cells) > self.MAX_BIG_CELLS:
                fail(f"MAJORITY region too large ({len(cells)} cells)")
        elif ctype == ClueType.PARITY:
            if not isinstance(params.get("odd"), bool):
                fail("PARITY requires a boolean 'odd'")
            if len(cells) > self.MAX_BIG_CELLS:
                fail(f"PARITY region too large ({len(cells)} > {self.MAX_BIG_CELLS} cells)")
        elif ctype == ClueType.COMPARE:
            groups = params.get("groups")
            if params.get("op") not in ("more", "fewer", "equal"):
                fail(f"COMPARE requires op in more/fewer/equal, got {params.get('op')!r}")
            if not (isinstance(groups, list) and len(groups) == 2):
                fail("COMPARE requires params['groups'] with exactly 2 cell lists")
            if any(c not in self.coord_to_var for g in groups for c in g):
                fail("COMPARE groups reference unknown cells")
            scope, _, _ = self._compare_scope(groups)
            if not scope:
                fail("COMPARE groups are identical (nothing to compare)")
            if len(scope) > self.MAX_BIG_CELLS:
                fail(f"COMPARE scope too large ({len(scope)} > {self.MAX_BIG_CELLS} cells)")
        elif ctype == ClueType.CONNECTED:
            k = params.get("k")
            if k is None and len(cells) < 3:
                fail("CONNECTED needs a line of at least 3 cells")
            if k is not None and (not isinstance(k, int) or not 0 <= k <= len(cells) or len(cells) < 2):
                fail(f"CONNECTED k={k!r} invalid for a line of {len(cells)} cells")
            if len(cells) > self.MAX_BIG_CELLS:
                fail("CONNECTED line too long")
        elif ctype == ClueType.COUNT_WHERE:
            members, k, m = params.get("members"), params.get("k"), params.get("m")
            if not (isinstance(members, list) and members and all(isinstance(x, list) and x for x in members)):
                fail("COUNT_WHERE requires params['members'] as non-empty lists of cells")
            if any(c not in self.coord_to_var for x in members for c in x):
                fail("COUNT_WHERE members reference unknown cells")
            if any(len(x) > self.MAX_TABLE_CELLS for x in members):
                fail(f"COUNT_WHERE member too large (> {self.MAX_TABLE_CELLS} cells)")
            if not isinstance(k, int) or not 0 <= k <= max(len(x) for x in members):
                fail(f"COUNT_WHERE requires an integer 'k', got {k!r}")
            if not isinstance(m, int) or not 0 <= m <= len(members):
                fail(f"COUNT_WHERE requires an integer 'm' in 0..{len(members)}, got {m!r}")
        elif ctype == ClueType.COMPOUND:
            parts = params.get("parts")
            if not isinstance(parts, list) or len(parts) < 2:
                fail("COMPOUND requires params['parts'] with at least 2 sub-clues")
            for i, part in enumerate(parts):
                try:
                    self.validate_clue(self._part_clue(clue, i, part))
                except ClueValidationError as exc:
                    fail(f"part {i + 1}: {exc}")

    def encode_clue(self, clue: Clue) -> list[list[int]]:
        """
        Dispatches a Clue object to its corresponding CNF encoder method.
        Validates the clue first (raises ClueValidationError).
        """
        self.validate_clue(clue)
        saved, self._ctx = self._ctx, clue.id
        try:
            return self._encode_validated(clue)
        finally:
            self._ctx = saved

    def _encode_validated(self, clue: Clue) -> list[list[int]]:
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
        elif ctype in (ClueType.EXACTLY, ClueType.AT_LEAST, ClueType.AT_MOST):
            op = {ClueType.EXACTLY: "exactly", ClueType.AT_LEAST: "at_least", ClueType.AT_MOST: "at_most"}[ClueType(ctype)]
            return self._count_lits(self._lits(cells, is_crim), op, params["k"])
        elif ctype == ClueType.IMPLIES:
            return self.encode_implies(cells[0], cells[1])
        elif ctype == ClueType.MAJORITY:
            return self._count_lits(self._lits(cells, is_crim), "at_least", len(cells) // 2 + 1)
        elif ctype == ClueType.PARITY:
            if len(cells) <= self.MAX_TABLE_CELLS:
                return self.encode_parity(cells, params["odd"], is_crim)
            odd_lit, clauses = self._xor_chain(self._lits(cells, is_crim), "p")
            return clauses + [[odd_lit if params["odd"] else -odd_lit]]
        elif ctype == ClueType.COMPARE:
            scope, only_a, only_b = self._compare_scope(params["groups"])
            if len(scope) <= 8:
                return self.encode_compare(params["groups"], params["op"], is_crim)
            return self._compare_big(only_a, only_b, params["op"], is_crim)
        elif ctype == ClueType.CONNECTED:
            clauses = self.encode_connected(cells, is_crim)
            if params.get("k") is not None:
                clauses += self._count_lits(self._lits(cells, is_crim), "exactly", params["k"], "k")
            return clauses
        elif ctype == ClueType.COUNT_WHERE:
            lits, clauses = self._member_literals(params["members"], params["k"], is_crim)
            return clauses + self._count_lits(lits, "exactly", params["m"], "m")
        elif ctype == ClueType.COMPOUND:
            clauses: list[list[int]] = []
            for i, part in enumerate(params["parts"]):
                clauses.extend(self.encode_clue(self._part_clue(clue, i, part)))
            return clauses
        elif ctype == ClueType.FLAVOR:
            return []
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
            "num_aux_vars": self.aux_var_counter - self.num_primary_vars - 1,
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
        elif ctype == ClueType.PARITY:
            count = sum(1 for c in cells if assignment[c] == is_crim)
            return (count % 2 == 1) == params["odd"]
        elif ctype == ClueType.COMPARE:
            ca, cb = (sum(1 for c in g if assignment[c] == is_crim) for g in params["groups"])
            return {"more": ca > cb, "fewer": ca < cb, "equal": ca == cb}[params["op"]]
        elif ctype == ClueType.CONNECTED:
            idx = [i for i, c in enumerate(cells) if assignment[c] == is_crim]
            if params.get("k") is not None and len(idx) != params["k"]:
                return False
            return not idx or len(idx) == idx[-1] - idx[0] + 1
        elif ctype == ClueType.COUNT_WHERE:
            holds = sum(1 for mem in params["members"]
                        if sum(1 for c in mem if assignment[c] == is_crim) == params["k"])
            return holds == params["m"]
        elif ctype == ClueType.COMPOUND:
            return all(self.evaluate_clue_semantically(self._part_clue(clue, i, part), assignment)
                       for i, part in enumerate(params["parts"]))
        elif ctype == ClueType.FLAVOR:
            return True
        return False

"""Clue pool in the style of the original Griductive (templates verified against the original week in analysis/).

Every sampler returns a spec {tid, type, params, region, desc} that is TRUE for the hidden solution `sol`
(coord -> True if criminal) or None. Texts are Vietnamese; "Criminal"/"Innocent" keep the game's own words.
Coordinates: letter = column, number = row.
"""
from __future__ import annotations

import random
from backend.Components.board import Board
from backend.Components.components import Clue, ClueType, ClueValidationError, Status
from backend.cnf_encoder import CNFEncoder

CRIM, INNO = Status.CRIMINAL, Status.INNOCENT
DIR_VI = {"above": "phía trên", "below": "phía dưới", "left": "bên trái", "right": "bên phải"}


class Ctx:
    """Board geometry + names + professions of one level under construction."""

    def __init__(self, n: int, names: dict[str, str], profs: dict[str, str]):
        self.n = n
        self.coords = [f"{chr(65 + c)}{r + 1}" for r in range(n) for c in range(n)]
        self.names, self.profs = names, profs
        self.board = Board(n)
        for co in self.coords:
            self.board.name_to_coord[names[co]] = co
            self.board.profession_to_coords.setdefault(profs[co], []).append(co)
        self.enc = CNFEncoder(self.coords)

    def nb(self, co):
        return self.board.get_neighbors(co)

    def region(self, spec):
        return self.board.resolve_region(spec)

    _seq = 0

    def clue(self, spec: dict, cid=None) -> Clue:
        if cid is None:   # unique ids: the encoder keys aux variables by clue id
            Ctx._seq += 1
            cid = f"G{Ctx._seq}"
        info = {"id": cid, "type": spec["type"], "params": spec["params"], "region": spec.get("region"), "description": spec["desc"]}
        import copy
        p, cells = self.board.resolve_clue(copy.deepcopy(info))
        return Clue(cid, ClueType(spec["type"]), spec["desc"], p, spec.get("region"), cells)

    def is_true(self, spec, sol) -> bool:
        try:
            cl = self.clue(spec)
            self.enc.validate_clue(cl)
        except ClueValidationError:
            return False
        return self.enc.evaluate_clue_semantically(cl, sol)


def lab(t):
    return "Criminal" if t == CRIM else "Innocent"


def cnt(sol, cells, t):
    return sum(1 for c in cells if sol[c] == (t == CRIM))


def _t(rng):
    return rng.choice((CRIM, INNO))


def _line(cx, rng):
    if rng.random() < 0.5:
        r = rng.randint(1, cx.n)
        return ("row", r), f"hàng {r}"
    L = chr(65 + rng.randrange(cx.n))
    return ("col", L), f"cột {L}"


def _who(cx, p, me):
    return "tôi" if p == me else cx.names[p]


def _pick_person(cx, rng, me, first_person=0.3):
    return me if rng.random() < first_person else rng.choice(cx.coords)


def _between(cx, rng):
    a = rng.choice(cx.coords)
    r, c = cx.board.parse_coord(a)
    cands = [co for co in cx.coords if co != a and (cx.board.parse_coord(co)[0] == r or cx.board.parse_coord(co)[1] == c)]
    b = rng.choice(cands)
    if len(cx.region(("between", [a, b]))) < 2:
        return None
    return a, b


def _spec(tid, type_, params, region, desc):
    return {"tid": tid, "type": type_, "params": params, "region": region, "desc": desc}


def _ex(t, k, region):
    return {"type": "EXACTLY", "params": {"status": t, "k": k}, "region": region}


# ---------------------------------------------------------------- samplers
def s_region_count(cx, rng, sol, me):
    t = _t(rng); reg, where = _line(cx, rng)
    k = cnt(sol, cx.region(reg), t)
    if k == 0:
        return None
    return _spec("REGION_COUNT", "EXACTLY", {"status": t, "k": k}, reg, f"Có đúng {k} {lab(t)} ở {where}.")


def s_nbr_exact(cx, rng, sol, me):
    t = _t(rng); p = rng.choice(cx.coords)
    k = cnt(sol, cx.nb(p), t)
    if k == 0:
        return None
    return _spec("NBR_EXACT", "EXACTLY", {"status": t, "k": k}, ("neighbors", p), f"{cx.names[p]} có đúng {k} {lab(t)} hàng xóm.")


def _pair(cx, rng, sol, t, rel):
    for _ in range(40):
        a, b = rng.sample(cx.coords, 2)
        ca, cb = cnt(sol, cx.nb(a), t), cnt(sol, cx.nb(b), t)
        if rel(ca, cb):
            return a, b
    return None


def s_nbr_equal(cx, rng, sol, me):
    t = _t(rng)
    pr = _pair(cx, rng, sol, t, lambda a, b: a == b)
    if not pr:
        return None
    a, b = pr
    return _spec("NBR_EQUAL", "COMPARE", {"status": t, "op": "equal"}, ("cells", [a, b]),
                 f"{cx.names[a]} và {cx.names[b]} có số {lab(t)} hàng xóm bằng nhau.")


def s_nbr_more(cx, rng, sol, me):
    t = _t(rng)
    pr = _pair(cx, rng, sol, t, lambda a, b: a > b)
    if not pr:
        return None
    a, b = pr
    return _spec("NBR_MORE", "COMPARE", {"status": t, "op": "more"}, ("cells", [a, b]),
                 f"{cx.names[a]} có nhiều {lab(t)} hàng xóm hơn {cx.names[b]}.")


def s_one_of_nbrs(cx, rng, sol, me):
    t = _t(rng); p = _pick_person(cx, rng, me, 0.15)
    xs = [x for x in cx.nb(p) if sol[x] == (t == CRIM) and x != me]
    if not xs:
        return None
    x = rng.choice(xs); k = cnt(sol, cx.nb(p), t)
    owner = "tôi" if p == me else f"{cx.names[p]}"
    return _spec("ONE_OF_NBRS", "COMPOUND", {"parts": [
        {"type": "FACT", "params": {"status": t}, "region": ("cells", [x])}, _ex(t, k, ("neighbors", p))]}, None,
        f"{cx.names[x]} là một trong {k} {lab(t)} hàng xóm của {owner}.")


def _common(cx, a, b):
    return [c for c in cx.nb(a) if c in cx.nb(b)]


def s_k_of_n_common(cx, rng, sol, me):
    t = _t(rng); p = _pick_person(cx, rng, me, 0.4); q = rng.choice([c for c in cx.coords if c != p])
    com = _common(cx, p, q)
    n, k = cnt(sol, cx.nb(p), t), cnt(sol, com, t)
    if not com or n < 2 or k < 1 or k >= n:
        return None
    return _spec("K_OF_N_COMMON", "COMPOUND", {"parts": [_ex(t, n, ("neighbors", p)),
                 _ex(t, k, ("intersect", [("neighbors", p), ("neighbors", q)]))]}, None,
                 f"Đúng {k} trong {n} {lab(t)} hàng xóm của {_who(cx, p, me)} cũng là hàng xóm của {cx.names[q]}.")


def s_only_k_of_n(cx, rng, sol, me):
    t = _t(rng); p = rng.choice(cx.coords); q = rng.choice([c for c in cx.coords if c != p])
    com = _common(cx, p, q)
    n, k = cnt(sol, cx.nb(p), t), cnt(sol, com, t)
    if not com or n < 2 or k != 1:
        return None
    return _spec("ONLY_K_OF_N", "COMPOUND", {"parts": [_ex(t, n, ("neighbors", p)),
                 _ex(t, 1, ("intersect", [("neighbors", p), ("neighbors", q)]))]}, None,
                 f"Chỉ 1 trong {n} {lab(t)} xung quanh {cx.names[p]} là hàng xóm của {cx.names[q]}.")


def s_neither(cx, rng, sol, me):
    t = _t(rng); p = rng.choice(cx.coords); q = rng.choice([c for c in cx.coords if c != p])
    com = _common(cx, p, q)
    n, k = cnt(sol, cx.nb(p), t), cnt(sol, com, t)
    if not com or n < 2 or k != 0:
        return None
    txt = (f"Cả 2 {lab(t)} xung quanh {cx.names[p]} đều không phải hàng xóm của {cx.names[q]}." if n == 2 else
           f"Không ai trong {n} {lab(t)} xung quanh {cx.names[p]} là hàng xóm của {cx.names[q]}.")
    return _spec("NEITHER", "COMPOUND", {"parts": [_ex(t, n, ("neighbors", p)),
                 _ex(t, 0, ("intersect", [("neighbors", p), ("neighbors", q)]))]}, None, txt)


def s_k_region_nbr(cx, rng, sol, me):
    t = _t(rng); p = _pick_person(cx, rng, me, 0.35)
    kind = rng.choice(("col", "edges", "between"))
    if kind == "col":
        L = chr(65 + rng.randrange(cx.n)); reg, where = ("col", L), f"ở cột {L}"
    elif kind == "edges":
        reg, where = ("edges", None), "ở rìa"
    else:
        ab = _between(cx, rng)
        if not ab:
            return None
        reg, where = ("between", list(ab)), f"nằm giữa {cx.names[ab[0]]} và {cx.names[ab[1]]}"
    com = [c for c in cx.region(reg) if c in cx.nb(p)]
    k = cnt(sol, com, t)
    if not com or k == 0 or p in cx.region(reg) and False:
        return None
    return _spec("K_REGION_NBR", "EXACTLY", {"status": t, "k": k}, ("intersect", [reg, ("neighbors", p)]),
                 f"Có đúng {k} {lab(t)} {where} đang là hàng xóm của {_who(cx, p, me)}.")


def s_only_one_subset(cx, rng, sol, me):
    t = _t(rng); p = _pick_person(cx, rng, me, 0.3)
    if rng.random() < 0.5:
        reg, where = ("edges", None), "ở rìa"
    else:
        L = chr(65 + rng.randrange(cx.n)); reg, where = ("col", L), f"ở cột {L}"
    com = [c for c in cx.region(reg) if c in cx.nb(p)]
    if len(com) < 2 or cnt(sol, com, t) != 1:
        return None
    return _spec("ONLY_ONE_NBR_SUBSET", "EXACTLY", {"status": t, "k": 1}, ("intersect", [reg, ("neighbors", p)]),
                 f"Trong số hàng xóm của {_who(cx, p, me)} {where}, chỉ có một người là {lab(t)}.")


def s_total(cx, rng, sol, me):
    t = _t(rng)
    k = cnt(sol, cx.coords, t)
    return _spec("TOTAL", "EXACTLY", {"status": t, "k": k}, ("all", None), f"Có tổng cộng {k} {lab(t)}.")


def s_line_more(cx, rng, sol, me):
    t = _t(rng); row = rng.random() < 0.6
    lines = [(("row", r), f"Hàng {r}", "hàng") if row else (("col", chr(64 + r)), f"Cột {chr(64 + r)}", "cột") for r in range(1, cx.n + 1)]
    counts = [cnt(sol, cx.region(l[0]), t) for l in lines]
    best = max(counts)
    if counts.count(best) != 1:
        return None
    i = counts.index(best)
    parts = [{"type": "COMPARE", "params": {"status": t, "op": "more", "group_regions": [lines[i][0], lines[j][0]]}, "region": None}
             for j in range(len(lines)) if j != i]
    return _spec("LINE_MORE", "COMPOUND", {"parts": parts}, None, f"{lines[i][1]} có nhiều {lab(t)} hơn mọi {lines[i][2]} khác.")


def s_connected_dir(cx, rng, sol, me):
    t = _t(rng); p = rng.choice(cx.coords); d = rng.choice(list(DIR_VI))
    cells = cx.region((d, p)); both = rng.random() < 0.6
    if len(cells) < (2 if both else 3):
        return None
    idx = [i for i, c in enumerate(cells) if sol[c] == (t == CRIM)]
    if not idx or len(idx) != idx[-1] - idx[0] + 1 or (both and len(idx) != 2) or (not both and len(idx) < 2):
        return None
    if both:
        return _spec("CONNECTED_DIR", "CONNECTED", {"status": t, "k": 2}, (d, p),
                     f"Cả hai {lab(t)} {DIR_VI[d]} {cx.names[p]} đứng liền kề nhau.")
    return _spec("CONNECTED_DIR", "COMPOUND", {"parts": [
        {"type": "CONNECTED", "params": {"status": t}, "region": (d, p)},
        {"type": "AT_LEAST", "params": {"status": t, "k": 1}, "region": (d, p)}]}, None,
        f"Tất cả {lab(t)} {DIR_VI[d]} {cx.names[p]} đứng liền nhau thành một dải.")


def s_connected_line(cx, rng, sol, me):
    t = _t(rng); reg, where = _line(cx, rng); cells = cx.region(reg); both = rng.random() < 0.6
    idx = [i for i, c in enumerate(cells) if sol[c] == (t == CRIM)]
    if len(cells) < 3 or not idx or len(idx) != idx[-1] - idx[0] + 1 or (both and len(idx) != 2) or (not both and len(idx) < 2):
        return None
    if both:
        return _spec("CONNECTED_LINE", "CONNECTED", {"status": t, "k": 2}, reg, f"Cả hai {lab(t)} ở {where} đứng liền kề nhau.")
    return _spec("CONNECTED_LINE", "COMPOUND", {"parts": [
        {"type": "CONNECTED", "params": {"status": t}, "region": reg},
        {"type": "AT_LEAST", "params": {"status": t, "k": 1}, "region": reg}]}, None,
        f"Tất cả {lab(t)} ở {where} đứng liền nhau thành một dải.")


def s_dir_count(cx, rng, sol, me):
    t = _t(rng); p = rng.choice(cx.coords); d = rng.choice(list(DIR_VI))
    cells = cx.region((d, p)); k = cnt(sol, cells, t)
    if len(cells) < 2 or k == 0:
        return None
    txt = (f"Chỉ có một {lab(t)} ở {DIR_VI[d]} {cx.names[p]}." if k == 1 else f"Có đúng {k} {lab(t)} ở {DIR_VI[d]} {cx.names[p]}.")
    return _spec("DIR_COUNT", "EXACTLY", {"status": t, "k": k}, (d, p), txt)


def s_parity(cx, rng, sol, me):
    t = _t(rng); kind = rng.choice(("line", "nbr", "between", "edgenb"))
    if kind == "line":
        reg, where = _line(cx, rng); txt = f"Số {lab(t)} ở {where} là số lẻ."
    elif kind == "nbr":
        p = rng.choice(cx.coords); reg = ("neighbors", p); txt = f"Số {lab(t)} xung quanh {cx.names[p]} là số lẻ."
    elif kind == "between":
        ab = _between(cx, rng)
        if not ab:
            return None
        reg = ("between", list(ab)); txt = f"Số {lab(t)} nằm giữa {cx.names[ab[0]]} và {cx.names[ab[1]]} là số lẻ."
    else:
        p = _pick_person(cx, rng, me, 0.5); reg = ("intersect", [("edges", None), ("neighbors", p)])
        txt = f"Số {lab(t)} ở rìa là hàng xóm của {_who(cx, p, me)} là số lẻ."
    cells = cx.region(reg)
    if len(cells) < 2 or cnt(sol, cells, t) % 2 == 0:
        return None
    return _spec("PARITY", "PARITY", {"status": t, "odd": True}, reg, txt)


def s_equal_lines(cx, rng, sol, me):
    t = _t(rng); row = rng.random() < 0.5
    a, b = rng.sample(range(1, cx.n + 1), 2)
    ra, rb = (("row", a), ("row", b)) if row else (("col", chr(64 + a)), ("col", chr(64 + b)))
    if cnt(sol, cx.region(ra), t) != cnt(sol, cx.region(rb), t):
        return None
    nm = (f"hàng {a} và hàng {b}") if row else (f"cột {chr(64 + a)} và cột {chr(64 + b)}")
    return _spec("EQUAL_LINES", "COMPARE", {"status": t, "op": "equal", "group_regions": [ra, rb]}, None,
                 f"{nm[0].upper() + nm[1:]} có số {lab(t)} bằng nhau.")


def s_only_one_line(cx, rng, sol, me):
    t = _t(rng); row = rng.random() < 0.5
    lines = [("row", r) for r in range(1, cx.n + 1)] if row else [("col", chr(65 + c)) for c in range(cx.n)]
    k = rng.randint(1, cx.n - 1)
    if sum(1 for l in lines if cnt(sol, cx.region(l), t) == k) != 1:
        return None
    return _spec("ONLY_ONE_LINE", "COUNT_WHERE", {"status": t, "k": k, "m": 1, "member_regions": lines}, None,
                 f"Chỉ có một {'hàng' if row else 'cột'} có đúng {k} {lab(t)}.")


def s_only_one_person(cx, rng, sol, me):
    t = _t(rng); reg, where = _line(cx, rng); cells = cx.region(reg)
    k = rng.randint(1, 5)
    if sum(1 for p in cells if cnt(sol, cx.nb(p), t) == k) != 1:
        return None
    return _spec("ONLY_ONE_PERSON", "COUNT_WHERE", {"status": t, "k": k, "m": 1, "member_regions": [("neighbors", p) for p in cells]}, None,
                 f"Chỉ một người ở {where} có đúng {k} {lab(t)} hàng xóm.")


def s_prof_direct(cx, rng, sol, me):
    t = _t(rng); d = rng.choice(("above", "below"))
    profs = [p for p, cs in cx.board.profession_to_coords.items() if len(cs) >= 2]
    if not profs:
        return None
    prof = rng.choice(profs); cells = cx.board.profession_to_coords[prof]
    adj = [cx.region(("adjacent", (c, d))) for c in cells]
    if sum(1 for a in adj if a and sol[a[0]] == (t == CRIM)) != 1:
        return None
    return _spec("PROF_DIRECT", "COUNT_WHERE", {"status": t, "k": 1, "m": 1,
                 "member_regions": [("adjacent", (c, d)) for c in cells]}, None,
                 f"Chỉ một {prof.lower()} có {lab(t)} đứng ngay {DIR_VI[d]} họ.")


def s_in_common(cx, rng, sol, me):
    t = _t(rng); a, b = rng.sample(cx.coords, 2)
    com = _common(cx, a, b); k = cnt(sol, com, t)
    if not com or k == 0:
        return None
    return _spec("IN_COMMON", "EXACTLY", {"status": t, "k": k}, ("intersect", [("neighbors", a), ("neighbors", b)]),
                 f"{cx.names[a]} và {cx.names[b]} có {k} {lab(t)} hàng xóm chung.")


def s_one_of_dir(cx, rng, sol, me):
    t = _t(rng); p = rng.choice(cx.coords); d = rng.choice(list(DIR_VI))
    cells = cx.region((d, p)); xs = [c for c in cells if sol[c] == (t == CRIM) and c != me]
    k = cnt(sol, cells, t)
    if not xs or k < 2:
        return None
    x = rng.choice(xs)
    return _spec("ONE_OF_DIR", "COMPOUND", {"parts": [
        {"type": "FACT", "params": {"status": t}, "region": ("cells", [x])}, _ex(t, k, (d, p))]}, None,
        f"{cx.names[x]} là một trong {k} {lab(t)} ở {DIR_VI[d]} {cx.names[p]}.")


def s_one_of_edges(cx, rng, sol, me):
    t = _t(rng); edges = cx.region(("edges", None))
    xs = [c for c in edges if sol[c] == (t == CRIM) and c != me]
    if not xs:
        return None
    x = rng.choice(xs); k = cnt(sol, edges, t)
    return _spec("ONE_OF_EDGES", "COMPOUND", {"parts": [
        {"type": "FACT", "params": {"status": t}, "region": ("cells", [x])}, _ex(t, k, ("edges", None))]}, None,
        f"{cx.names[x]} là một trong {k} {lab(t)} ở rìa.")


def s_only_k_region_nbr(cx, rng, sol, me):
    t = _t(rng); reg, where = _line(cx, rng); q = rng.choice(cx.coords)
    cells = cx.region(reg); com = [c for c in cells if c in cx.nb(q)]
    n, k = cnt(sol, cells, t), cnt(sol, com, t)
    if not com or n < 2 or k != 1:
        return None
    return _spec("ONLY_K_OF_N_REGION", "COMPOUND", {"parts": [_ex(t, n, reg), _ex(t, 1, ("intersect", [reg, ("neighbors", q)]))]}, None,
                 f"Chỉ 1 trong {n} {lab(t)} ở {where} là hàng xóm của {cx.names[q]}.")


def s_only_k_nbr_in_row(cx, rng, sol, me):
    t = _t(rng); p = rng.choice(cx.coords); r = rng.randint(1, cx.n)
    com = [c for c in cx.nb(p) if c in cx.region(("row", r))]
    n, k = cnt(sol, cx.nb(p), t), cnt(sol, com, t)
    if not com or n < 2 or k != 1:
        return None
    return _spec("ONLY_K_NBR_IN_ROW", "COMPOUND", {"parts": [_ex(t, n, ("neighbors", p)),
                 _ex(t, 1, ("intersect", [("neighbors", p), ("row", r)]))]}, None,
                 f"Chỉ 1 trong {n} {lab(t)} xung quanh {cx.names[p]} nằm ở hàng {r}.")


SAMPLERS = {
    "REGION_COUNT": (s_region_count, 1.0), "NBR_EXACT": (s_nbr_exact, 1.0), "NBR_EQUAL": (s_nbr_equal, 1.0),
    "NBR_MORE": (s_nbr_more, 1.0), "ONE_OF_NBRS": (s_one_of_nbrs, 1.2), "K_OF_N_COMMON": (s_k_of_n_common, 1.0),
    "ONLY_K_OF_N": (s_only_k_of_n, 0.8), "NEITHER": (s_neither, 0.8), "K_REGION_NBR": (s_k_region_nbr, 1.2),
    "ONLY_ONE_NBR_SUBSET": (s_only_one_subset, 0.6), "TOTAL": (s_total, 0.6), "LINE_MORE": (s_line_more, 0.8),
    "CONNECTED_DIR": (s_connected_dir, 0.8), "CONNECTED_LINE": (s_connected_line, 0.8), "DIR_COUNT": (s_dir_count, 0.8),
    "PARITY": (s_parity, 1.2), "EQUAL_LINES": (s_equal_lines, 0.6), "ONLY_ONE_LINE": (s_only_one_line, 0.5),
    "ONLY_ONE_PERSON": (s_only_one_person, 0.5), "PROF_DIRECT": (s_prof_direct, 0.5), "IN_COMMON": (s_in_common, 0.8),
    "ONE_OF_DIR": (s_one_of_dir, 0.6), "ONE_OF_EDGES": (s_one_of_edges, 0.5), "ONLY_K_OF_N_REGION": (s_only_k_region_nbr, 0.6),
    "ONLY_K_NBR_IN_ROW": (s_only_k_nbr_in_row, 0.5),
}


BOOST: dict = {}   # per-run multipliers on sampler weights (set by the generator for a tier)


def sample_clue(cx: Ctx, rng: random.Random, sol: dict, me: str, tries: int = 12) -> dict | None:
    names = list(SAMPLERS)
    weights = [SAMPLERS[n][1] * BOOST.get(n, 1.0) for n in names]
    for _ in range(tries):
        fn = SAMPLERS[rng.choices(names, weights)[0]][0]
        spec = fn(cx, rng, sol, me)
        if spec and cx.is_true(spec, sol):
            return spec
    return None

"""Constructive chain generator in the style of the original Griductive.

Starts from ONE face-up card that carries a real clue, then repeatedly reveals the easiest forced card and gives it
either a flavor card (no information) or a new clue chosen to hit the tier's difficulty profile.  Every card is
forced by earlier cards, so the finished puzzle has exactly one solution and is solvable by deduction alone.

  py -m tools.levelgen.gen --size 4 --tier medium --seed 1 --time 300 --theme cafe --out tools/levelgen/out
"""
from __future__ import annotations

import argparse
import itertools
import json
import os
import random
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))

import solver
from backend.Components.components import Status
from level_check import check_level, hardness
from tools.levelgen import pool
from tools.levelgen.pool import Ctx, sample_clue, CRIM
from tools.levelgen.themes import THEMES, NAMES

# per tier: distribution of the support size (number of clues combined) wanted for the next step, flavor fraction
TIERS = {
    "easy":      {"e": {1: 0.8, 2: 0.2},             "flavor": 0.47},
    "medium":    {"e": {1: 0.72, 2: 0.22, 3: 0.06},  "flavor": 0.48},
    "hard":      {"e": {1: 0.55, 2: 0.32, 3: 0.13},  "flavor": 0.48},
    "nightmare": {"e": {1: 0.85, 2: 0.15},          "flavor": 0.46, "crim": (0.62, 0.8), "wtarget": 4, "wweight": 0.5},
}


def pick_names(rng, n):
    letters = [chr(65 + i) for i in range(25)]
    out = []
    for L in letters[: n * n]:
        out.append(rng.choice(NAMES[L]))
    return out


class Chain:
    def __init__(self, cx: Ctx, sol: dict):
        self.cx, self.sol = cx, sol
        self.nv = cx.enc.num_primary_vars
        self.clauses: list[list[list[int]]] = []   # one clause list per revealed real clue
        self.units: list[list[int]] = []

    def lit(self, co, val):
        v = self.cx.enc.coord_to_var[co]
        return v if val else -v

    def sat(self, cl):
        return solver.dpll_solve(cl, self.nv)[0]

    @staticmethod
    def flat(lists):
        return [c for l in lists for c in l]

    def forced(self, lists, units, unrevealed):
        base = self.flat(lists) + units
        return [v for v in unrevealed if not self.sat(base + [[self.lit(v, not self.sol[v])]])]

    def support(self, lists, units, v):
        opp = [self.lit(v, not self.sol[v])]
        keep = list(range(len(lists)))
        for i in list(keep):
            trial = [j for j in keep if j != i]
            if not self.sat(self.flat([lists[j] for j in trial]) + units + [opp]):
                keep = trial
        return max(1, len(keep))

    def informative(self, spec, base_clauses) -> bool:
        """Every part of a compound clue must carry information given what is already known (and the other parts)."""
        cx = self.cx
        if spec["type"] != "COMPOUND":
            return True
        parts = [dict(p, desc="") for p in spec["params"]["parts"]]
        pid = f"I{id(spec)}_{time.time_ns()}"
        clues = [cx.clue(p, f"{pid}.{i}") for i, p in enumerate(parts)]
        encs = [cx.enc.encode_clue(c) for c in clues]
        for i, c in enumerate(clues):
            others = self.flat(encs[:i] + encs[i + 1:])
            kb = base_clauses + others
            found = False
            for _ in range(40):
                ok, a, _ = solver.dpll_solve(kb, self.nv)
                if not ok:
                    return False   # other parts already contradict -> degenerate
                model = {cx.enc.var_to_coord[v]: a[v] for v in range(1, self.nv + 1)}
                if not cx.enc.evaluate_clue_semantically(c, model):
                    found = True
                    break
                kb = kb + [[-v if a[v] else v for v in range(1, self.nv + 1)]]
            if not found:
                return False
        return True


def draw_e(rng, dist):
    r, acc = rng.random(), 0.0
    for e, p in dist.items():
        acc += p
        if r <= acc:
            return e
    return max(dist)


def attempt(cx, rng, tier, samples):
    n = cx.n
    N = n * n
    lo, hi = TIERS[tier].get("crim", (0.4, 0.6))
    ncrim = rng.randint(round(N * lo), round(N * hi))
    sol = {c: False for c in cx.coords}
    for c in rng.sample(cx.coords, ncrim):
        sol[c] = True
    ch = Chain(cx, sol)
    prof = TIERS[tier]
    n_flavor_target = round(N * prof["flavor"])
    clues: dict[str, dict] = {}
    flavor: set[str] = set()
    unrevealed = set(cx.coords)

    def candidates(me, k):
        out = []
        for _ in range(k * 4):
            sp = sample_clue(cx, rng, sol, me)
            if sp:
                out.append((sp, cx.enc.encode_clue(cx.clue(sp))))
                if len(out) >= k:
                    break
        return out

    start = rng.choice(cx.coords)
    unrevealed.discard(start)
    units = [[ch.lit(start, sol[start])]]
    best = None
    for sp, cl in candidates(start, samples):
        f = ch.forced([cl], units, sorted(unrevealed))
        if f and ch.informative(sp, units) and (best is None or len(f) < best[0]):
            best = (len(f), sp, cl)
    if best is None:
        return None
    clues[start] = best[1]
    ch.clauses, ch.units = [best[2]], units
    while unrevealed:
        f = ch.forced(ch.clauses, ch.units, sorted(unrevealed))
        if not f:
            return None
        sups = sorted((ch.support(ch.clauses, ch.units, v), v) for v in f)
        w = sups[0][1]
        unrevealed.discard(w)
        ch.units = ch.units + [[ch.lit(w, sol[w])]]
        if not unrevealed:
            flavor.add(w)
            break
        left = len(unrevealed) + 1
        need = n_flavor_target - len(flavor)
        others = [v for v in f if v != w]
        if others and need > 0 and rng.random() < min(1.0, 1.7 * need / left):
            flavor.add(w)
            continue
        target = draw_e(rng, prof["e"])
        pick = None
        base = ch.flat(ch.clauses) + ch.units
        for sp, cl in candidates(w, samples):
            f2 = ch.forced(ch.clauses + [cl], ch.units, sorted(unrevealed))
            if not f2:
                continue
            e2 = min(ch.support(ch.clauses + [cl], ch.units, v) for v in f2)
            score = (-abs(min(e2, 4) - target) * 2.0 - prof.get("wweight", 0.2) * abs(len(f2) - prof.get("wtarget", 3)) + rng.random() * 0.3, e2)
            if pick is None or score > pick[0]:
                if ch.informative(sp, base):
                    pick = (score, sp, cl)
        if pick is None:
            return None
        clues[w] = pick[1]
        ch.clauses = ch.clauses + [pick[2]]
    return sol, start, clues


def build_puzzle(cx, theme, sol, start, clues, rng, pid, meta):
    lines = THEMES[theme]["lines"][:]
    rng.shuffle(lines)
    fl = [c for c in cx.coords if c not in clues]
    ftext = {c: lines[i % len(lines)] for i, c in enumerate(fl)}
    cells = []
    for co in cx.coords:
        sp = clues.get(co)
        if sp is None:
            cl = {"id": "C_" + co, "type": "FLAVOR", "params": {}, "region": None, "description": ftext[co]}
        else:
            cl = {"id": "C_" + co, "type": sp["type"], "params": sp["params"], "region": sp.get("region"), "description": sp["desc"]}
        cells.append({"coord": co, "character": {"name": cx.names[co], "profession": cx.profs[co]},
                      "status": Status.CRIMINAL if sol[co] else Status.INNOCENT, "initially_revealed": co == start, "clue": cl})
    return {"id": pid, "size": cx.n, "cells": cells, **meta}


def run(size, tier, theme, seed, tlimit, samples, accept):
    rng = random.Random(seed)
    t0 = time.time()
    best = None
    tries = 0
    while time.time() - t0 < tlimit:
        tries += 1
        names = pick_names(rng, size)
        coords = [f"{chr(65 + c)}{r + 1}" for r in range(size) for c in range(size)]
        pr = THEMES[theme]["profs"]
        profs = {co: rng.choice(pr) for co in coords}
        cx = Ctx(size, dict(zip(coords, names)), profs)
        r = attempt(cx, rng, tier, samples)
        if r is None:
            continue
        sol, start, clues = r
        p = build_puzzle(cx, theme, sol, start, clues, rng, "gen", {})
        chk = check_level(p)
        if not (chk["valid"] and chk["unique"] and chk["matches_hidden"] and chk["no_guess_solvable"]):
            continue
        h = hardness(p)
        score, ok = accept(h, p)
        print(f"[{size}x{size} {tier}] try={tries} flav={sum(1 for c in clues.values() if c is None) or size*size-len(clues)} {h} score={score:.2f} t={time.time()-t0:.0f}s", flush=True)
        if best is None or score > best[0]:
            best = (score, h, p)
        if ok:
            break
    return best


def default_accept(tier, size):
    from tools.levelgen.targets import accept_fn
    return accept_fn(tier, size)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--size", type=int, required=True)
    ap.add_argument("--tier", required=True, choices=list(TIERS))
    ap.add_argument("--theme", required=True)
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--time", type=float, default=300)
    ap.add_argument("--samples", type=int, default=int(os.environ.get("SAMPLES", "30")))
    ap.add_argument("--out", default=os.path.join(os.path.dirname(os.path.abspath(__file__)), "out"))
    a = ap.parse_args()
    if a.tier == "nightmare":   # Sunday vocabulary: parity, only-one quantifiers, in-common, neither-of
        pool.BOOST.update({k: 2.0 for k in ("PARITY", "IN_COMMON", "NEITHER", "ONLY_ONE_PERSON", "ONLY_ONE_LINE", "ONLY_K_OF_N", "ONLY_K_OF_N_REGION", "PROF_DIRECT")})
    best = run(a.size, a.tier, a.theme, a.seed, a.time, a.samples, default_accept(a.tier, a.size))
    os.makedirs(a.out, exist_ok=True)
    if best:
        name = f"{a.size}x{a.size}_{a.tier}_{a.theme}_s{a.seed}"
        from tools.levelgen.render import dump
        dump(best[2], os.path.join(a.out, name + ".json"), best[1])
        print("BEST", name, best[0], best[1], flush=True)
    else:
        print("NONE", flush=True)

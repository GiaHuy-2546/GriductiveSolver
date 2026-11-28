"""Tests cho thư viện màn chơi (backend.levels.ALL_LEVELS). Chạy: python -m pytest tests/"""

import functools
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import pytest

from backend import levels as puzzles
from backend.components.components import Status
from backend.game import GameEngine
from backend.level_check import check_level, hardness

# Difficulty windows per tier (used to verify generated campaign level labels)
_TIER_WINDOWS = {
    "easy":      ((1.12, 1.30), (0.10, 0.30), (0, 0), (2.0, 3.4)),
    "medium":    ((1.10, 1.40), (0.10, 0.36), (0, 1), (2.0, 3.4)),
    "hard":      ((1.30, 1.52), (0.27, 0.42), (0, 2), (2.0, 3.4)),
    "nightmare": ((1.10, 1.30), (0.10, 0.30), (0, 0), (2.5, 3.6)),
}
_TIER_WINDOWS_3X3 = {
    "hard":      ((1.25, 1.55), (0.25, 0.50), (0, 2), (1.6, 3.4)),
    "nightmare": ((1.10, 1.35), (0.10, 0.35), (0, 0), (1.8, 3.6)),
}


def accept_fn(tier: str, size: int):
    (m0, m1), (g0, g1), (n0, n1), (w0, w1) = (_TIER_WINDOWS_3X3 if size == 3 and tier in _TIER_WINDOWS_3X3 else _TIER_WINDOWS)[tier]

    def out(x, lo, hi):
        return max(0.0, lo - x, x - hi)

    def accept(h, p):
        dist = out(h["mean_easiest"], m0, m1) * 3 + out(h["ge2"], g0, g1) * 2 + out(h["n3"], n0, n1) * 0.25 + out(h["mean_width"], w0, w1) * 0.3
        return -dist, dist == 0
    return accept

LEVELS = puzzles.ALL_LEVELS
NEW_IDS = ["level_4_3x3", "level_5_3x3", "level_6_4x4", "level_7_4x4", "level_8_5x5", "level_9_5x5"]
ORIGINAL_STYLE_IDS = [l["id"] for l in LEVELS if int(l["id"].split("_")[1]) >= 10]   # rebuilt in the original game's style
MEDIUM_HARD_IDS = ORIGINAL_STYLE_IDS
LABELS = {"Basic", "Easy", "Medium", "Hard", "Nightmare"}


@functools.cache
def _hardness(level_id):
    """hardness() is the slow part (minimal clue sets per step): compute once per level."""
    return hardness(puzzles.get_level_by_id(level_id))


def _ids(levels):
    return [lvl["id"] for lvl in levels]


@pytest.mark.parametrize("puzzle", LEVELS, ids=_ids(LEVELS))
def test_level_valid_unique_no_guess(puzzle):
    r = check_level(puzzle)
    assert r["valid"], r
    assert r["unique"] and r["matches_hidden"], r
    assert r["no_guess_solvable"] and r["stop_reason"] == "SOLVED", r


@pytest.mark.parametrize("puzzle", LEVELS, ids=_ids(LEVELS))
def test_every_clue_true_for_hidden_answer(puzzle):
    engine = GameEngine(puzzle)
    hidden = {c["coord"]: c["status"] == "CRIMINAL" for c in puzzle["cells"]}
    encoder = engine.logic_agent.encoder
    for cell in engine.board.cells.values():
        assert encoder.evaluate_clue_semantically(cell.clue, hidden), cell.clue.id


def _named_cells(region):
    """Cells a clue region names explicitly (people mentioned in the sentence)."""
    if not region:
        return []
    kind, val = region
    if kind == "cells" or kind == "between":
        return list(val)
    if kind in ("neighbors", "above", "below", "left", "right"):
        return [val]
    if kind == "intersect":
        return [c for sub in val for c in _named_cells(sub)]
    return []


def _spec_regions(clue):
    yield clue["region"]
    for part in clue["params"].get("parts", []):
        yield part["region"]


@pytest.mark.parametrize("puzzle", LEVELS, ids=_ids(LEVELS))
def test_clue_text_mentions_referenced_characters(puzzle):
    names = {c["coord"]: c["character"]["name"] for c in puzzle["cells"]}
    for c in puzzle["cells"]:
        for region in _spec_regions(c["clue"]):
            for t in _named_cells(region):
                # first person: the owner of the card may be written as "tôi"
                assert names[t] in c["clue"]["description"] or (t == c["coord"] and "tôi" in c["clue"]["description"]), (c["clue"]["id"], t)


@pytest.mark.parametrize("puzzle", LEVELS, ids=_ids(LEVELS))
def test_level_structure(puzzle):
    n = puzzle["size"]
    coords = [c["coord"] for c in puzzle["cells"]]
    assert len(coords) == n * n == len(set(coords))
    assert {f"{chr(65 + c)}{r + 1}" for r in range(n) for c in range(n)} == set(coords)
    assert len({c["character"]["name"] for c in puzzle["cells"]}) == n * n
    assert any(c["initially_revealed"] for c in puzzle["cells"])
    assert len({c["clue"]["id"] for c in puzzle["cells"]}) == n * n


def test_registry_sizes_labels_and_lookup():
    ids = _ids(LEVELS)
    assert len(ids) == len(set(ids))
    for size in (3, 4, 5):
        assert sum(1 for lvl in LEVELS if lvl["size"] == size) >= 3
        assert sum(1 for lvl in LEVELS if lvl["size"] == size and lvl["difficulty"] == "Hard") >= 1 or not ORIGINAL_STYLE_IDS
        labels = {lvl["difficulty"] for lvl in LEVELS if lvl["size"] == size}
    assert {lvl["difficulty"] for lvl in LEVELS} <= LABELS
    for nid in NEW_IDS:
        assert puzzles.get_level_by_id(nid)["id"] == nid
        assert any(m["id"] == nid for m in puzzles.get_all_levels())


def test_original_style_levels_structure():
    """Levels 10+: one face-up real clue, 35-60% flavor cards, professions on every card, no direct FACT/SAME/DIFFERENT."""
    for lid in ORIGINAL_STYLE_IDS:
        lvl = puzzles.get_level_by_id(lid)
        cells = lvl["cells"]
        flavor = [c for c in cells if c["clue"]["type"] == "FLAVOR"]
        assert 0.35 <= len(flavor) / len(cells) <= 0.60, lid
        revealed = [c for c in cells if c["initially_revealed"]]
        assert len(revealed) == 1 and revealed[0]["clue"]["type"] != "FLAVOR", lid
        assert all(not c["initially_revealed"] for c in flavor)
        profs = {c["character"]["profession"] for c in cells}
        assert 3 <= len(profs) <= 5 and all(profs), lid
        assert not {c["clue"]["type"] for c in cells} & {"FACT", "SAME", "DIFFERENT", "IMPLIES"}, lid
        assert len({c["clue"]["description"] for c in cells}) == len(cells), lid   # no repeated sentence


def test_old_levels_have_no_flavor():
    for lvl in LEVELS:
        if lvl["id"] not in ORIGINAL_STYLE_IDS:
            assert not [c for c in lvl["cells"] if c["clue"]["type"] == "FLAVOR"], lvl["id"]


@pytest.mark.parametrize("level_id", ORIGINAL_STYLE_IDS or ["none"])
def test_hardness_matches_label(level_id):
    if level_id == "none":
        pytest.skip("no original-style levels")
    lvl = puzzles.get_level_by_id(level_id)
    h = _hardness(level_id)
    tier = lvl["difficulty"].lower()
    score, ok = accept_fn(tier, lvl["size"])(h, lvl)
    assert score > -0.3, (lvl["difficulty"], h, score)  # small tolerance around the window


def test_basic_and_easy_levels_need_one_clue_per_step():
    for lvl in LEVELS:
        if lvl["id"] not in ORIGINAL_STYLE_IDS and lvl["difficulty"] in ("Basic", "Easy"):
            assert _hardness(lvl["id"])["mean_easiest"] == 1.0, lvl["id"]

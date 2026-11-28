"""
backend.levels - Multi-level Puzzle Registry for Griductive
===========================================================
Gộp thư viện màn chơi:
- classic.py  : Levels 1-9 (cơ bản / làm quen)
- campaign.py : Levels 10-30 (Easy, Medium, Hard, Nightmare theo phong cách game gốc)
"""

from backend.levels.classic import (
    get_level_1_3x3,
    get_level_2_4x4,
    get_level_3_5x5,
    get_level_4_3x3,
    get_level_5_3x3,
    get_level_6_4x4,
    get_level_7_4x4,
    get_level_8_5x5,
    get_level_9_5x5,
)
from backend.levels.campaign import NEW_LEVELS

CLASSIC_LEVELS = [
    get_level_1_3x3(),
    get_level_2_4x4(),
    get_level_3_5x5(),
    get_level_4_3x3(),
    get_level_5_3x3(),
    get_level_6_4x4(),
    get_level_7_4x4(),
    get_level_8_5x5(),
    get_level_9_5x5(),
]

ALL_LEVELS = CLASSIC_LEVELS + NEW_LEVELS


def get_all_levels() -> list[dict]:
    """Returns metadata for all available levels."""
    return [
        {
            "id": lvl["id"],
            "name": lvl["name"],
            "name_en": lvl["name_en"],
            "size": lvl["size"],
            "difficulty": lvl["difficulty"],
            "description": lvl["description"],
            "description_en": lvl["description_en"],
            "total_cells": lvl["size"] * lvl["size"],
        }
        for lvl in ALL_LEVELS
    ]


def get_level_by_id(level_id: str) -> dict:
    """Finds and returns full puzzle data for a given level_id."""
    for lvl in ALL_LEVELS:
        if lvl["id"] == level_id:
            return lvl
    return ALL_LEVELS[0]


__all__ = [
    "ALL_LEVELS",
    "CLASSIC_LEVELS",
    "NEW_LEVELS",
    "get_all_levels",
    "get_level_by_id",
    "get_level_1_3x3",
    "get_level_2_4x4",
    "get_level_3_5x5",
    "get_level_4_3x3",
    "get_level_5_3x3",
    "get_level_6_4x4",
    "get_level_7_4x4",
    "get_level_8_5x5",
    "get_level_9_5x5",
]

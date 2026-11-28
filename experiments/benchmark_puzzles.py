"""
benchmark_puzzles.py - Standard Benchmark Puzzle Suite for Experiments (Section 4.5)
=====================================================================================
Contains 12 verified solvable puzzles:
- 5 puzzles of size 3x3 (P1 to P5)
- 5 puzzles of size 4x4 (P6 to P10)
- 2 puzzles of size 5x5 (P11 to P12, including stress tests)

Full clue coverage:
- Core 6: FACT, SAME, DIFFERENT, EXACTLY, AT_LEAST, AT_MOST
- 2 Extensions: IMPLIES, MAJORITY
All puzzles are guaranteed to be 100% solvable without guessing.
"""

import copy
import sys
import os

# Ensure project root is in sys.path
PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)

from backend.components.components import Status
from backend.levels import get_level_1_3x3, get_level_2_4x4, get_level_3_5x5, ALL_LEVELS

# =============================================================================
# 3x3 PUZZLES (5 PUZZLES)
# =============================================================================

def get_p3x3_01():
    """3x3 Puzzle 1: Standard baseline."""
    p = get_level_1_3x3()
    p["id"] = "p3x3_01"
    p["name"] = "3x3-01: Chuẩn mực"
    return p

def get_p3x3_02():
    """3x3 Puzzle 2: AT_LEAST focus."""
    return {
        "id": "p3x3_02",
        "name": "3x3-02: Ràng buộc tối thiểu (AT_LEAST)",
        "size": 3,
        "difficulty": "Easy",
        "cells": [
            {"coord": "A1", "character": {"name": "An", "profession": "Guard"}, "status": "CRIMINAL", "initially_revealed": True,
             "clue": {"id": "C_A1", "type": "AT_MOST", "params": {"k": 1}, "region": ("row", 1), "description": "Hàng 1 có tối đa 1 Criminal."}},
            {"coord": "B1", "character": {"name": "Bình", "profession": "Cook"}, "status": "INNOCENT", "initially_revealed": False,
             "clue": {"id": "C_B1", "type": "SAME", "params": {}, "region": ("cells", ["B1", "A2"]), "description": "Bình và Dũng cùng trạng thái."}},
            {"coord": "C1", "character": {"name": "Chi", "profession": "Detective"}, "status": "INNOCENT", "initially_revealed": False,
             "clue": {"id": "C_C1", "type": "AT_LEAST", "params": {"k": 1}, "region": ("col", "B"), "description": "Cột B có ít nhất 1 Criminal."}},
            {"coord": "A2", "character": {"name": "Dũng", "profession": "Clerk"}, "status": "INNOCENT", "initially_revealed": False,
             "clue": {"id": "C_A2", "type": "EXACTLY", "params": {"k": 1}, "region": ("col", "A"), "description": "Cột A có đúng 1 Criminal."}},
            {"coord": "B2", "character": {"name": "Én", "profession": "Doctor"}, "status": "INNOCENT", "initially_revealed": False,
             "clue": {"id": "C_B2", "type": "FACT", "params": {"status": Status.INNOCENT}, "region": ("cells", ["B2"]), "description": "Én là Innocent."}},
            {"coord": "C2", "character": {"name": "Phi", "profession": "Farmer"}, "status": "CRIMINAL", "initially_revealed": False,
             "clue": {"id": "C_C2", "type": "DIFFERENT", "params": {}, "region": ("cells", ["C2", "B2"]), "description": "Phi và Én khác trạng thái."}},
            {"coord": "A3", "character": {"name": "Giang", "profession": "Lawyer"}, "status": "INNOCENT", "initially_revealed": False,
             "clue": {"id": "C_A3", "type": "DIFFERENT", "params": {}, "region": ("cells", ["A3", "B3"]), "description": "Giang và Huy khác trạng thái."}},
            {"coord": "B3", "character": {"name": "Huy", "profession": "Astronaut"}, "status": "CRIMINAL", "initially_revealed": False,
             "clue": {"id": "C_B3", "type": "EXACTLY", "params": {"k": 1}, "region": ("row", 3), "description": "Hàng 3 có đúng 1 Criminal."}},
            {"coord": "C3", "character": {"name": "Im", "profession": "Guard"}, "status": "INNOCENT", "initially_revealed": False,
             "clue": {"id": "C_C3", "type": "DIFFERENT", "params": {}, "region": ("cells", ["C3", "C2"]), "description": "Im và Phi khác trạng thái."}}
        ]
    }

def get_p3x3_03():
    """3x3 Puzzle 3: IMPLIES focus."""
    return {
        "id": "p3x3_03",
        "name": "3x3-03: Kéo theo logic (IMPLIES)",
        "size": 3,
        "difficulty": "Easy",
        "cells": [
            {"coord": "A1", "character": {"name": "An", "profession": "Guard"}, "status": "CRIMINAL", "initially_revealed": True,
             "clue": {"id": "C_A1", "type": "IMPLIES", "params": {}, "region": ("cells", ["A1", "B1"]), "description": "Nếu An là Criminal thì Bình là Criminal."}},
            {"coord": "B1", "character": {"name": "Bình", "profession": "Cook"}, "status": "CRIMINAL", "initially_revealed": False,
             "clue": {"id": "C_B1", "type": "DIFFERENT", "params": {}, "region": ("cells", ["B1", "C1"]), "description": "Bình và Chi khác trạng thái."}},
            {"coord": "C1", "character": {"name": "Chi", "profession": "Detective"}, "status": "INNOCENT", "initially_revealed": False,
             "clue": {"id": "C_C1", "type": "SAME", "params": {}, "region": ("cells", ["C1", "A2"]), "description": "Chi và Dũng cùng trạng thái."}},
            {"coord": "A2", "character": {"name": "Dũng", "profession": "Clerk"}, "status": "INNOCENT", "initially_revealed": False,
             "clue": {"id": "C_A2", "type": "EXACTLY", "params": {"k": 1}, "region": ("col", "A"), "description": "Cột A có đúng 1 Criminal."}},
            {"coord": "B2", "character": {"name": "Én", "profession": "Doctor"}, "status": "INNOCENT", "initially_revealed": False,
             "clue": {"id": "C_B2", "type": "DIFFERENT", "params": {}, "region": ("cells", ["B2", "C2"]), "description": "Én và Phi khác trạng thái."}},
            {"coord": "C2", "character": {"name": "Phi", "profession": "Farmer"}, "status": "CRIMINAL", "initially_revealed": False,
             "clue": {"id": "C_C2", "type": "IMPLIES", "params": {}, "region": ("cells", ["C2", "B3"]), "description": "Nếu Phi là Criminal thì Huy là Criminal."}},
            {"coord": "A3", "character": {"name": "Giang", "profession": "Lawyer"}, "status": "INNOCENT", "initially_revealed": False,
             "clue": {"id": "C_A3", "type": "SAME", "params": {}, "region": ("cells", ["A3", "B2"]), "description": "Giang và Én cùng trạng thái."}},
            {"coord": "B3", "character": {"name": "Huy", "profession": "Astronaut"}, "status": "CRIMINAL", "initially_revealed": False,
             "clue": {"id": "C_B3", "type": "DIFFERENT", "params": {}, "region": ("cells", ["B3", "C3"]), "description": "Huy và Im khác trạng thái."}},
            {"coord": "C3", "character": {"name": "Im", "profession": "Guard"}, "status": "INNOCENT", "initially_revealed": False,
             "clue": {"id": "C_C3", "type": "FACT", "params": {"status": Status.INNOCENT}, "region": ("cells", ["C3"]), "description": "Im là Innocent."}}
        ]
    }

def get_p3x3_04():
    """3x3 Puzzle 4: MAJORITY focus."""
    return {
        "id": "p3x3_04",
        "name": "3x3-04: Chiếm đa số (MAJORITY)",
        "size": 3,
        "difficulty": "Easy",
        "cells": [
            {"coord": "A1", "character": {"name": "An", "profession": "Guard"}, "status": "CRIMINAL", "initially_revealed": True,
             "clue": {"id": "C_A1", "type": "EXACTLY", "params": {"k": 1}, "region": ("row", 1), "description": "Hàng 1 có đúng 1 Criminal."}},
            {"coord": "B1", "character": {"name": "Bình", "profession": "Cook"}, "status": "INNOCENT", "initially_revealed": False,
             "clue": {"id": "C_B1", "type": "SAME", "params": {}, "region": ("cells", ["B1", "A2"]), "description": "Bình và Dũng cùng trạng thái."}},
            {"coord": "C1", "character": {"name": "Chi", "profession": "Detective"}, "status": "INNOCENT", "initially_revealed": False,
             "clue": {"id": "C_C1", "type": "MAJORITY", "params": {"status": Status.CRIMINAL}, "region": ("col", "B"), "description": "Cột B có đa số là Criminal."}},
            {"coord": "A2", "character": {"name": "Dũng", "profession": "Clerk"}, "status": "INNOCENT", "initially_revealed": False,
             "clue": {"id": "C_A2", "type": "EXACTLY", "params": {"k": 1}, "region": ("col", "A"), "description": "Cột A có đúng 1 Criminal."}},
            {"coord": "B2", "character": {"name": "Én", "profession": "Doctor"}, "status": "CRIMINAL", "initially_revealed": False,
             "clue": {"id": "C_B2", "type": "FACT", "params": {"status": Status.CRIMINAL}, "region": ("cells", ["B2"]), "description": "Én là Criminal."}},
            {"coord": "C2", "character": {"name": "Phi", "profession": "Farmer"}, "status": "INNOCENT", "initially_revealed": False,
             "clue": {"id": "C_C2", "type": "DIFFERENT", "params": {}, "region": ("cells", ["C2", "C3"]), "description": "Phi và Im khác trạng thái."}},
            {"coord": "A3", "character": {"name": "Giang", "profession": "Lawyer"}, "status": "INNOCENT", "initially_revealed": False,
             "clue": {"id": "C_A3", "type": "SAME", "params": {}, "region": ("cells", ["A3", "C2"]), "description": "Giang và Phi cùng trạng thái."}},
            {"coord": "B3", "character": {"name": "Huy", "profession": "Astronaut"}, "status": "CRIMINAL", "initially_revealed": False,
             "clue": {"id": "C_B3", "type": "FACT", "params": {"status": Status.CRIMINAL}, "region": ("cells", ["B3"]), "description": "Huy là Criminal."}},
            {"coord": "C3", "character": {"name": "Im", "profession": "Guard"}, "status": "CRIMINAL", "initially_revealed": False,
             "clue": {"id": "C_C3", "type": "SAME", "params": {}, "region": ("cells", ["C3", "B3"]), "description": "Im và Huy cùng trạng thái."}}
        ]
    }

def get_p3x3_05():
    """3x3 Puzzle 5: Full clue coverage."""
    return {
        "id": "p3x3_05",
        "name": "3x3-05: Toàn diện mọi Clue",
        "size": 3,
        "difficulty": "Medium",
        "cells": [
            {"coord": "A1", "character": {"name": "An", "profession": "Guard"}, "status": "CRIMINAL", "initially_revealed": True,
             "clue": {"id": "C_A1", "type": "EXACTLY", "params": {"k": 1}, "region": ("row", 1), "description": "Hàng 1 có đúng 1 Criminal."}},
            {"coord": "B1", "character": {"name": "Bình", "profession": "Cook"}, "status": "INNOCENT", "initially_revealed": False,
             "clue": {"id": "C_B1", "type": "SAME", "params": {}, "region": ("cells", ["B1", "A2"]), "description": "Bình và Dũng cùng trạng thái."}},
            {"coord": "C1", "character": {"name": "Chi", "profession": "Detective"}, "status": "INNOCENT", "initially_revealed": False,
             "clue": {"id": "C_C1", "type": "IMPLIES", "params": {}, "region": ("cells", ["A1", "B2"]), "description": "Nếu An là Criminal thì Én là Criminal."}},
            {"coord": "A2", "character": {"name": "Dũng", "profession": "Clerk"}, "status": "INNOCENT", "initially_revealed": False,
             "clue": {"id": "C_A2", "type": "AT_MOST", "params": {"k": 1}, "region": ("col", "A"), "description": "Cột A có tối đa 1 Criminal."}},
            {"coord": "B2", "character": {"name": "Én", "profession": "Doctor"}, "status": "CRIMINAL", "initially_revealed": False,
             "clue": {"id": "C_B2", "type": "DIFFERENT", "params": {}, "region": ("cells", ["B2", "C2"]), "description": "Én và Phi khác trạng thái."}},
            {"coord": "C2", "character": {"name": "Phi", "profession": "Farmer"}, "status": "INNOCENT", "initially_revealed": False,
             "clue": {"id": "C_C2", "type": "AT_LEAST", "params": {"k": 2}, "region": ("row", 3), "description": "Hàng 3 có ít nhất 2 Criminal."}},
            {"coord": "A3", "character": {"name": "Giang", "profession": "Lawyer"}, "status": "INNOCENT", "initially_revealed": False,
             "clue": {"id": "C_A3", "type": "SAME", "params": {}, "region": ("cells", ["A3", "A2"]), "description": "Giang và Dũng cùng trạng thái."}},
            {"coord": "B3", "character": {"name": "Huy", "profession": "Astronaut"}, "status": "CRIMINAL", "initially_revealed": False,
             "clue": {"id": "C_B3", "type": "MAJORITY", "params": {"status": Status.CRIMINAL}, "region": ("col", "B"), "description": "Cột B có đa số là Criminal."}},
            {"coord": "C3", "character": {"name": "Im", "profession": "Guard"}, "status": "CRIMINAL", "initially_revealed": False,
             "clue": {"id": "C_C3", "type": "FACT", "params": {"status": Status.CRIMINAL}, "region": ("cells", ["C3"]), "description": "Im là Criminal."}}
        ]
    }


# =============================================================================
# 4x4 PUZZLES (5 PUZZLES)
# =============================================================================

def get_p4x4_01():
    """4x4 Puzzle 1: Standard apprentice (level 2)."""
    p = get_level_2_4x4()
    p["id"] = "p4x4_01"
    p["name"] = "4x4-01: Khu phố 16 người"
    return p

def get_p4x4_02():
    """4x4 Puzzle 2: Neighbors & counting."""
    p = get_level_2_4x4()
    p["id"] = "p4x4_02"
    p["name"] = "4x4-02: Mạng lưới Hàng xóm (AT_LEAST, AT_MOST)"
    for cell in p["cells"]:
        if cell["coord"] == "C1":
            cell["clue"] = {"id": "C_C1", "type": "AT_MOST", "params": {"k": 2}, "region": ("neighbors", "C1"), "description": "Chi có tối đa 2 hàng xóm Criminal."}
        elif cell["coord"] == "C2":
            cell["clue"] = {"id": "C_C2", "type": "AT_LEAST", "params": {"k": 1}, "region": ("neighbors", "C2"), "description": "Giang có ít nhất 1 hàng xóm Criminal."}
    return p

def get_p4x4_03():
    """4x4 Puzzle 3: IMPLIES focus."""
    p = get_level_2_4x4()
    p["id"] = "p4x4_03"
    p["name"] = "4x4-03: Chuỗi suy luận IMPLIES"
    for cell in p["cells"]:
        if cell["coord"] == "C2":
            cell["clue"] = {"id": "C_C2", "type": "IMPLIES", "params": {}, "region": ("cells", ["B2", "C3"]), "description": "Nếu Phi là Criminal thì Khoa là Criminal."}
    return p

def get_p4x4_04():
    """4x4 Puzzle 4: MAJORITY focus."""
    p = get_level_2_4x4()
    p["id"] = "p4x4_04"
    p["name"] = "4x4-04: Đa số Hàng Cột (MAJORITY)"
    for cell in p["cells"]:
        if cell["coord"] == "D1":
            cell["clue"] = {"id": "C_D1", "type": "MAJORITY", "params": {"status": Status.INNOCENT}, "region": ("col", "A"), "description": "Cột A có đa số là Innocent (>= 3)."}
        elif cell["coord"] == "B3":
            cell["clue"] = {"id": "C_B3", "type": "MAJORITY", "params": {"status": Status.INNOCENT}, "region": ("row", 3), "description": "Hàng 3 có đa số là Innocent (>= 3)."}
    return p

def get_p4x4_05():
    """4x4 Puzzle 5: Complex combo with all extensions."""
    p = get_level_2_4x4()
    p["id"] = "p4x4_05"
    p["name"] = "4x4-05: Mạng lưới Phức hợp Toàn diện"
    for cell in p["cells"]:
        if cell["coord"] == "C1":
            cell["clue"] = {"id": "C_C1", "type": "AT_MOST", "params": {"k": 2}, "region": ("neighbors", "C1"), "description": "Chi có tối đa 2 hàng xóm Criminal."}
        elif cell["coord"] == "D1":
            cell["clue"] = {"id": "C_D1", "type": "MAJORITY", "params": {"status": Status.INNOCENT}, "region": ("col", "A"), "description": "Cột A có đa số Innocent."}
        elif cell["coord"] == "C2":
            cell["clue"] = {"id": "C_C2", "type": "IMPLIES", "params": {}, "region": ("cells", ["B2", "C3"]), "description": "Nếu Phi là Criminal thì Khoa là Criminal."}
    return p


# =============================================================================
# 5x5 PUZZLES (2 PUZZLES - STRESS CASES)
# =============================================================================

def get_p5x5_01():
    """5x5 Puzzle 1: Diagonal Criminals with structured 25-step chain."""
    p = get_level_3_5x5()
    p["id"] = "p5x5_01"
    p["name"] = "5x5-01: Đường chéo Đại án (25 ô)"
    return p

def get_p5x5_02():
    """5x5 Puzzle 2: Stress test with dense counting and extensions."""
    p = get_level_3_5x5()
    p["id"] = "p5x5_02"
    p["name"] = "5x5-02: Ma trận Chịu tải (Stress Test 25 ô)"
    for cell in p["cells"]:
        if cell["coord"] == "B1":
            cell["clue"] = {"id": "C_B1", "type": "IMPLIES", "params": {}, "region": ("cells", ["A1", "B2"]), "description": "Nếu An là Criminal thì Phi là Criminal."}
        elif cell["coord"] == "D1":
            cell["clue"] = {"id": "C_D1", "type": "MAJORITY", "params": {"status": Status.INNOCENT}, "region": ("row", 1), "description": "Hàng 1 có đa số là Innocent (>= 3)."}
        elif cell["coord"] == "C3":
            cell["clue"] = {"id": "C_C3", "type": "AT_LEAST", "params": {"k": 1}, "region": ("row", 3), "description": "Hàng 3 có ít nhất 1 Criminal."}
    return p


BENCHMARK_PUZZLES = [
    get_p3x3_01(),
    get_p3x3_02(),
    get_p3x3_03(),
    get_p3x3_04(),
    get_p3x3_05(),
    get_p4x4_01(),
    get_p4x4_02(),
    get_p4x4_03(),
    get_p4x4_04(),
    get_p4x4_05(),
    get_p5x5_01(),
    get_p5x5_02()
]


# =============================================================================
# FAILURE & EDGE TEST CASES (Mục 4.5: "Report failures and timeouts")
# =============================================================================

def get_p_contradiction() -> dict:
    """Failure Case 1: Mâu thuẫn tiên đề trong KB ban đầu (Inconsistent KB -> CONTRADICTION)."""
    return {
        "id": "fail_contra",
        "expect_contradiction": True,
        "name": "Thất bại: Mâu thuẫn logic (Contradiction)",
        "size": 3,
        "difficulty": "Invalid",
        "cells": [
            {"coord": "A1", "character": {"name": "An", "profession": "Guard"}, "status": "CRIMINAL", "initially_revealed": True,
             "clue": {"id": "C_A1_1", "type": "FACT", "params": {"status": Status.CRIMINAL}, "region": ("cells", ["B1"]), "description": "Bình là Criminal."}},
            {"coord": "B1", "character": {"name": "Bình", "profession": "Cook"}, "status": "INNOCENT", "initially_revealed": True,
             "clue": {"id": "C_B1_1", "type": "FACT", "params": {"status": Status.INNOCENT}, "region": ("cells", ["B1"]), "description": "Bình là Innocent."}},
            {"coord": "C1", "character": {"name": "Chi", "profession": "Detective"}, "status": "INNOCENT", "initially_revealed": False,
             "clue": {"id": "C_C1", "type": "SAME", "params": {}, "region": ("cells", ["C1", "A2"]), "description": "Chi và Dũng cùng trạng thái."}},
            {"coord": "A2", "character": {"name": "Dũng", "profession": "Clerk"}, "status": "INNOCENT", "initially_revealed": False,
             "clue": {"id": "C_A2", "type": "FACT", "params": {"status": Status.INNOCENT}, "region": ("cells", ["A2"]), "description": "Dũng là Innocent."}},
            {"coord": "B2", "character": {"name": "Én", "profession": "Doctor"}, "status": "INNOCENT", "initially_revealed": False,
             "clue": {"id": "C_B2", "type": "FACT", "params": {"status": Status.INNOCENT}, "region": ("cells", ["B2"]), "description": "Én là Innocent."}},
            {"coord": "C2", "character": {"name": "Phi", "profession": "Farmer"}, "status": "CRIMINAL", "initially_revealed": False,
             "clue": {"id": "C_C2", "type": "FACT", "params": {"status": Status.CRIMINAL}, "region": ("cells", ["C2"]), "description": "Phi là Criminal."}},
            {"coord": "A3", "character": {"name": "Giang", "profession": "Lawyer"}, "status": "INNOCENT", "initially_revealed": False,
             "clue": {"id": "C_A3", "type": "FACT", "params": {"status": Status.INNOCENT}, "region": ("cells", ["A3"]), "description": "Giang là Innocent."}},
            {"coord": "B3", "character": {"name": "Huy", "profession": "Astronaut"}, "status": "CRIMINAL", "initially_revealed": False,
             "clue": {"id": "C_B3", "type": "FACT", "params": {"status": Status.CRIMINAL}, "region": ("cells", ["B3"]), "description": "Huy là Criminal."}},
            {"coord": "C3", "character": {"name": "Im", "profession": "Guard"}, "status": "INNOCENT", "initially_revealed": False,
             "clue": {"id": "C_C3", "type": "FACT", "params": {"status": Status.INNOCENT}, "region": ("cells", ["C3"]), "description": "Im là Innocent."}}
        ]
    }

def get_p_underconstrained() -> dict:
    """Failure Case 2: Thiếu manh mối suy diễn (Under-constrained -> STUCK / No-guess)."""
    return {
        "id": "fail_stuck",
        "name": "Thất bại: Thiếu dữ kiện suy diễn (Stuck / Ambiguous)",
        "size": 3,
        "difficulty": "Ambiguous",
        "cells": [
            {"coord": "A1", "character": {"name": "An", "profession": "Guard"}, "status": "CRIMINAL", "initially_revealed": True,
             "clue": {"id": "C_A1", "type": "AT_MOST", "params": {"k": 3}, "region": ("row", 3), "description": "Hàng 3 có tối đa 3 Criminal."}},
            {"coord": "B1", "character": {"name": "Bình", "profession": "Cook"}, "status": "INNOCENT", "initially_revealed": False,
             "clue": {"id": "C_B1", "type": "SAME", "params": {}, "region": ("cells", ["B1", "C1"]), "description": "Bình và Chi cùng trạng thái."}},
            {"coord": "C1", "character": {"name": "Chi", "profession": "Detective"}, "status": "INNOCENT", "initially_revealed": False,
             "clue": {"id": "C_C1", "type": "SAME", "params": {}, "region": ("cells", ["C1", "B1"]), "description": "Chi và Bình cùng trạng thái."}},
            {"coord": "A2", "character": {"name": "Dũng", "profession": "Clerk"}, "status": "INNOCENT", "initially_revealed": False,
             "clue": {"id": "C_A2", "type": "SAME", "params": {}, "region": ("cells", ["A2", "B2"]), "description": "Dũng và Én cùng trạng thái."}},
            {"coord": "B2", "character": {"name": "Én", "profession": "Doctor"}, "status": "INNOCENT", "initially_revealed": False,
             "clue": {"id": "C_B2", "type": "SAME", "params": {}, "region": ("cells", ["B2", "A2"]), "description": "Én và Dũng cùng trạng thái."}},
            {"coord": "C2", "character": {"name": "Phi", "profession": "Farmer"}, "status": "CRIMINAL", "initially_revealed": False,
             "clue": {"id": "C_C2", "type": "SAME", "params": {}, "region": ("cells", ["C2", "A3"]), "description": "Phi và Giang cùng trạng thái."}},
            {"coord": "A3", "character": {"name": "Giang", "profession": "Lawyer"}, "status": "CRIMINAL", "initially_revealed": False,
             "clue": {"id": "C_A3", "type": "SAME", "params": {}, "region": ("cells", ["A3", "C2"]), "description": "Giang và Phi cùng trạng thái."}},
            {"coord": "B3", "character": {"name": "Huy", "profession": "Astronaut"}, "status": "INNOCENT", "initially_revealed": False,
             "clue": {"id": "C_B3", "type": "SAME", "params": {}, "region": ("cells", ["B3", "C3"]), "description": "Huy và Im cùng trạng thái."}},
            {"coord": "C3", "character": {"name": "Im", "profession": "Guard"}, "status": "INNOCENT", "initially_revealed": False,
             "clue": {"id": "C_C3", "type": "SAME", "params": {}, "region": ("cells", ["C3", "B3"]), "description": "Im và Huy cùng trạng thái."}}
        ]
    }

def get_p_timeout() -> dict:
    """Failure Case 3: Quá thời gian quy định (Watchdog Timeout)."""
    p = copy.deepcopy(get_p5x5_02())
    p["id"] = "fail_timeout"
    p["name"] = "Thất bại: Hết thời gian (Watchdog Timeout)"
    p["_force_timeout"] = True
    return p

FAILURE_PUZZLES = [
    get_p_contradiction(),
    get_p_underconstrained(),
    get_p_timeout()
]


def get_all_benchmark_puzzles(include_failures: bool = True) -> list[dict]:
    """Returns a fresh deep-copy of all 12 benchmark puzzles + optional failure cases."""
    puzzles = copy.deepcopy(BENCHMARK_PUZZLES)
    if include_failures:
        puzzles.extend(copy.deepcopy(FAILURE_PUZZLES))
    return puzzles


def get_puzzles_by_suite(suite: str = "benchmark", include_failures: bool = True) -> list[dict]:
    """
    Returns puzzle list according to the chosen suite:
    - 'benchmark': 12 standard benchmark puzzles + 3 failure test cases
    - 'levels': 30 official game levels (Level 1 to 30) from puzzles.py
    - 'all': All 30 official levels + 12 benchmarks + 3 failure test cases (45 puzzles total)
    """
    if suite == "benchmark":
        return get_all_benchmark_puzzles(include_failures=include_failures)
    elif suite == "levels":
        return copy.deepcopy(ALL_LEVELS)
    elif suite == "all":
        return copy.deepcopy(ALL_LEVELS) + get_all_benchmark_puzzles(include_failures=include_failures)
    else:
        raise ValueError(f"Unknown puzzle suite: {suite}. Choose from 'benchmark', 'levels', 'all'.")

"""
puzzles.py - Multi-level Puzzle Library for Griductive
======================================================
Contains verified solvable levels:
- Level 1: 3x3 (Tân binh / Novice - 9 cells: Alice to Iris)
- Level 2: 4x4 (Thám tử tập sự / Apprentice Detective - 16 cells: Alice to Priya)
- Level 3: 5x5 (Bậc thầy phá án / Mastermind - 25 cells: Alice to Yara, A through Y)
"""

from backend.Components.components import Status


def get_level_1_3x3() -> dict:
    """Level 1: 3x3 Puzzle (Novice) - 9 characters (A to I)."""
    return {
        "id": "level_1_3x3",
        "name": "Vụ án 1: Tân binh",
        "name_en": "Case 1: Novice",
        "size": 3,
        "difficulty": "Easy",
        "description": "Bắt đầu với vụ án mạng nhỏ tại thị trấn 9 cư dân.",
        "description_en": "Start with a small mystery in a town of 9 residents.",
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


def get_level_2_4x4() -> dict:
    """Level 2: 4x4 Puzzle (Apprentice Detective) - 16 characters (A to P)."""
    return {
        "id": "level_2_4x4",
        "name": "Vụ án 2: Thám tử tập sự",
        "name_en": "Case 2: Apprentice Detective",
        "size": 4,
        "difficulty": "Medium",
        "description": "Vụ án mở rộng lên khu phố 16 người với mạng lưới manh mối phức tạp.",
        "description_en": "The case expands to a district of 16 suspects with chained clues.",
        "cells": [
            # Row 1
            {"coord": "A1", "character": {"name": "Alice", "profession": "Guard"}, "status": "CRIMINAL", "initially_revealed": True,
             "clue": {"id": "C_A1", "type": "EXACTLY", "params": {"k": 1}, "region": ("row", 1), "description": "Hàng 1 có đúng 1 Criminal."}},
            {"coord": "B1", "character": {"name": "Bob", "profession": "Cook"}, "status": "INNOCENT", "initially_revealed": False,
             "clue": {"id": "C_B1", "type": "SAME", "params": {}, "region": ("cells", ["B1", "A2"]), "description": "Bob và Emma cùng trạng thái."}},
            {"coord": "C1", "character": {"name": "Clara", "profession": "Detective"}, "status": "INNOCENT", "initially_revealed": False,
             "clue": {"id": "C_C1", "type": "SAME", "params": {}, "region": ("cells", ["C1", "D1"]), "description": "Clara và David cùng trạng thái."}},
            {"coord": "D1", "character": {"name": "David", "profession": "Clerk"}, "status": "INNOCENT", "initially_revealed": False,
             "clue": {"id": "C_D1", "type": "EXACTLY", "params": {"k": 1}, "region": ("col", "A"), "description": "Cột A có đúng 1 Criminal."}},
            
            # Row 2
            {"coord": "A2", "character": {"name": "Emma", "profession": "Doctor"}, "status": "INNOCENT", "initially_revealed": False,
             "clue": {"id": "C_A2", "type": "DIFFERENT", "params": {}, "region": ("cells", ["A2", "B2"]), "description": "Emma và Frank khác trạng thái."}},
            {"coord": "B2", "character": {"name": "Frank", "profession": "Farmer"}, "status": "CRIMINAL", "initially_revealed": False,
             "clue": {"id": "C_B2", "type": "EXACTLY", "params": {"k": 1}, "region": ("row", 2), "description": "Hàng 2 có đúng 1 Criminal."}},
            {"coord": "C2", "character": {"name": "Grace", "profession": "Lawyer"}, "status": "INNOCENT", "initially_revealed": False,
             "clue": {"id": "C_C2", "type": "SAME", "params": {}, "region": ("cells", ["C2", "D2"]), "description": "Grace và Henry cùng trạng thái."}},
            {"coord": "D2", "character": {"name": "Henry", "profession": "Astronaut"}, "status": "INNOCENT", "initially_revealed": False,
             "clue": {"id": "C_D2", "type": "EXACTLY", "params": {"k": 1}, "region": ("col", "B"), "description": "Cột B có đúng 1 Criminal."}},
            
            # Row 3
            {"coord": "A3", "character": {"name": "Iris", "profession": "Guard"}, "status": "INNOCENT", "initially_revealed": False,
             "clue": {"id": "C_A3", "type": "DIFFERENT", "params": {}, "region": ("cells", ["A3", "C3"]), "description": "Iris và Karl khác trạng thái."}},
            {"coord": "B3", "character": {"name": "Jonas", "profession": "Farmer"}, "status": "INNOCENT", "initially_revealed": False,
             "clue": {"id": "C_B3", "type": "EXACTLY", "params": {"k": 1}, "region": ("row", 3), "description": "Hàng 3 có đúng 1 Criminal."}},
            {"coord": "C3", "character": {"name": "Karl", "profession": "Farmer"}, "status": "CRIMINAL", "initially_revealed": False,
             "clue": {"id": "C_C3", "type": "DIFFERENT", "params": {}, "region": ("cells", ["C3", "D3"]), "description": "Karl và Leo khác trạng thái."}},
            {"coord": "D3", "character": {"name": "Leo", "profession": "Farmer"}, "status": "INNOCENT", "initially_revealed": False,
             "clue": {"id": "C_D3", "type": "EXACTLY", "params": {"k": 1}, "region": ("col", "C"), "description": "Cột C có đúng 1 Criminal."}},
            
            # Row 4
            {"coord": "A4", "character": {"name": "Mara", "profession": "Astronaut"}, "status": "INNOCENT", "initially_revealed": False,
             "clue": {"id": "C_A4", "type": "SAME", "params": {}, "region": ("cells", ["A4", "B4"]), "description": "Mara và Noah cùng trạng thái."}},
            {"coord": "B4", "character": {"name": "Noah", "profession": "Clerk"}, "status": "INNOCENT", "initially_revealed": False,
             "clue": {"id": "C_B4", "type": "SAME", "params": {}, "region": ("cells", ["B4", "C4"]), "description": "Noah và Owen cùng trạng thái."}},
            {"coord": "C4", "character": {"name": "Owen", "profession": "Clerk"}, "status": "INNOCENT", "initially_revealed": False,
             "clue": {"id": "C_C4", "type": "DIFFERENT", "params": {}, "region": ("cells", ["C4", "D4"]), "description": "Owen và Priya khác trạng thái."}},
            {"coord": "D4", "character": {"name": "Priya", "profession": "Farmer"}, "status": "CRIMINAL", "initially_revealed": False,
             "clue": {"id": "C_D4", "type": "FACT", "params": {"status": Status.CRIMINAL}, "region": ("cells", ["D4"]), "description": "Priya là Criminal."}}
        ]
    }


def get_level_3_5x5() -> dict:
    """Level 3: 5x5 Puzzle (Mastermind) - 25 characters (Alice to Yara, A to Y)."""
    chars = [
        ["Alice", "Guard"], ["Bob", "Cook"], ["Clara", "Detective"], ["David", "Clerk"], ["Emma", "Doctor"],
        ["Frank", "Farmer"], ["Grace", "Lawyer"], ["Henry", "Astronaut"], ["Iris", "Guard"], ["Jonas", "Farmer"],
        ["Karl", "Farmer"], ["Leo", "Farmer"], ["Mara", "Astronaut"], ["Noah", "Clerk"], ["Owen", "Clerk"],
        ["Priya", "Farmer"], ["Quinn", "Doctor"], ["Roy", "Guard"], ["Sophia", "Doctor"], ["Tom", "Lawyer"],
        ["Uma", "Astronaut"], ["Victor", "Lawyer"], ["Wendy", "Detective"], ["Xander", "Guard"], ["Yara", "Cook"]
    ]
    cells = []
    for r in range(5):
        for c in range(5):
            col_char = chr(ord("A") + c)
            row_num = r + 1
            coord = f"{col_char}{row_num}"
            idx = r * 5 + c
            name, prof = chars[idx]
            is_crim = (r == c)  # Diagonal criminals: A1, B2, C3, D4, E5
            status = "CRIMINAL" if is_crim else "INNOCENT"
            init_rev = (coord == "A1")

            # Structured clues creating a deterministic chain
            if coord == "A1":
                clue = {"id": "C_A1", "type": "EXACTLY", "params": {"k": 1}, "region": ("row", 1), "description": "Hàng 1 có đúng 1 Criminal."}
            elif coord == "B1":
                clue = {"id": "C_B1", "type": "SAME", "params": {}, "region": ("cells", ["B1", "A2"]), "description": "Bob và Frank cùng trạng thái."}
            elif coord == "C1":
                clue = {"id": "C_C1", "type": "SAME", "params": {}, "region": ("cells", ["C1", "D1"]), "description": "Clara và David cùng trạng thái."}
            elif coord == "D1":
                clue = {"id": "C_D1", "type": "SAME", "params": {}, "region": ("cells", ["D1", "E1"]), "description": "David và Emma cùng trạng thái."}
            elif coord == "E1":
                clue = {"id": "C_E1", "type": "EXACTLY", "params": {"k": 1}, "region": ("col", "A"), "description": "Cột A có đúng 1 Criminal."}
            
            elif coord == "A2":
                clue = {"id": "C_A2", "type": "DIFFERENT", "params": {}, "region": ("cells", ["A2", "B2"]), "description": "Frank và Grace khác trạng thái."}
            elif coord == "B2":
                clue = {"id": "C_B2", "type": "EXACTLY", "params": {"k": 1}, "region": ("row", 2), "description": "Hàng 2 có đúng 1 Criminal."}
            elif coord == "C2":
                clue = {"id": "C_C2", "type": "SAME", "params": {}, "region": ("cells", ["C2", "D2"]), "description": "Henry và Iris cùng trạng thái."}
            elif coord == "D2":
                clue = {"id": "C_D2", "type": "SAME", "params": {}, "region": ("cells", ["D2", "E2"]), "description": "Iris và Jonas cùng trạng thái."}
            elif coord == "E2":
                clue = {"id": "C_E2", "type": "EXACTLY", "params": {"k": 1}, "region": ("col", "B"), "description": "Cột B có đúng 1 Criminal."}
                
            elif coord == "A3":
                clue = {"id": "C_A3", "type": "DIFFERENT", "params": {}, "region": ("cells", ["A3", "C3"]), "description": "Karl và Mara khác trạng thái."}
            elif coord == "B3":
                clue = {"id": "C_B3", "type": "EXACTLY", "params": {"k": 1}, "region": ("row", 3), "description": "Hàng 3 có đúng 1 Criminal."}
            elif coord == "C3":
                clue = {"id": "C_C3", "type": "DIFFERENT", "params": {}, "region": ("cells", ["C3", "D3"]), "description": "Mara và Noah khác trạng thái."}
            elif coord == "D3":
                clue = {"id": "C_D3", "type": "SAME", "params": {}, "region": ("cells", ["D3", "E3"]), "description": "Noah và Owen cùng trạng thái."}
            elif coord == "E3":
                clue = {"id": "C_E3", "type": "EXACTLY", "params": {"k": 1}, "region": ("col", "C"), "description": "Cột C có đúng 1 Criminal."}
                
            elif coord == "A4":
                clue = {"id": "C_A4", "type": "DIFFERENT", "params": {}, "region": ("cells", ["A4", "D4"]), "description": "Priya và Sophia khác trạng thái."}
            elif coord == "B4":
                clue = {"id": "C_B4", "type": "EXACTLY", "params": {"k": 1}, "region": ("row", 4), "description": "Hàng 4 có đúng 1 Criminal."}
            elif coord == "C4":
                clue = {"id": "C_C4", "type": "SAME", "params": {}, "region": ("cells", ["C4", "E4"]), "description": "Roy và Tom cùng trạng thái."}
            elif coord == "D4":
                clue = {"id": "C_D4", "type": "DIFFERENT", "params": {}, "region": ("cells", ["D4", "E4"]), "description": "Sophia và Tom khác trạng thái."}
            elif coord == "E4":
                clue = {"id": "C_E4", "type": "EXACTLY", "params": {"k": 1}, "region": ("col", "D"), "description": "Cột D có đúng 1 Criminal."}
                
            elif coord == "A5":
                clue = {"id": "C_A5", "type": "SAME", "params": {}, "region": ("cells", ["A5", "B5"]), "description": "Uma và Victor cùng trạng thái."}
            elif coord == "B5":
                clue = {"id": "C_B5", "type": "SAME", "params": {}, "region": ("cells", ["B5", "C5"]), "description": "Victor và Wendy cùng trạng thái."}
            elif coord == "C5":
                clue = {"id": "C_C5", "type": "SAME", "params": {}, "region": ("cells", ["C5", "D5"]), "description": "Wendy và Xander cùng trạng thái."}
            elif coord == "D5":
                clue = {"id": "C_D5", "type": "DIFFERENT", "params": {}, "region": ("cells", ["D5", "E5"]), "description": "Xander và Yara khác trạng thái."}
            elif coord == "E5":
                clue = {"id": "C_E5", "type": "FACT", "params": {"status": Status.CRIMINAL}, "region": ("cells", ["E5"]), "description": "Yara là Criminal."}

            cells.append({
                "coord": coord,
                "character": {"name": name, "profession": prof},
                "status": status,
                "initially_revealed": init_rev,
                "clue": clue
            })

    return {
        "id": "level_3_5x5",
        "name": "Vụ án 3: Bậc thầy phá án",
        "name_en": "Case 3: Mastermind",
        "size": 5,
        "difficulty": "Hard",
        "description": "Đại án mạng toàn thành phố 25 nghi phạm. Thách thức năng lực suy diễn đỉnh cao.",
        "description_en": "A city-wide conspiracy of 25 suspects. The ultimate test of pure deductive logic.",
        "cells": cells
    }


ALL_LEVELS = [
    get_level_1_3x3(),
    get_level_2_4x4(),
    get_level_3_5x5()
]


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
            "total_cells": lvl["size"] * lvl["size"]
        }
        for lvl in ALL_LEVELS
    ]


def get_level_by_id(level_id: str) -> dict:
    """Finds and returns full puzzle data for a given level_id."""
    for lvl in ALL_LEVELS:
        if lvl["id"] == level_id:
            return lvl
    return ALL_LEVELS[0]

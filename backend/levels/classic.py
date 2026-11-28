"""
classic.py - Classic Puzzle Library (Levels 1-9) for Griductive
===============================================================
Contains verified solvable levels with Vietnamese character names:
- Level 1: 3x3 (Tân binh / Novice - 9 cells: An to Im)
- Level 2: 4x4 (Thám tử tập sự / Apprentice Detective - 16 cells: An to Phương)
- Level 3: 5x5 (Bậc thầy phá án / Mastermind - 25 cells: An to Yến, A through Y)
- Levels 4-9: two extra levels per size (3x3, 4x4, 5x5); like levels 1-3 every step needs a single clue.
  Labelled Basic (3x3) / Easy (4x4, 5x5).
"""

from backend.components.components import Status


def get_level_1_3x3() -> dict:
    """Level 1: 3x3 Puzzle (Novice) - 9 characters (A to I)."""
    return {
        "id": "level_1_3x3",
        "name": "Vụ án 1: Tân binh",
        "name_en": "Case 1: Novice",
        "size": 3,
        "difficulty": "Basic",
        "description": "Bắt đầu với vụ án mạng nhỏ tại thị trấn 9 cư dân.",
        "description_en": "Start with a small mystery in a town of 9 residents.",
        "cells": [
            {"coord": "A1", "character": {"name": "An", "profession": "Guard"}, "status": "CRIMINAL", "initially_revealed": True,
             "clue": {"id": "C_A1", "type": "EXACTLY", "params": {"k": 1}, "region": ("row", 1), "description": "Hàng 1 có đúng 1 Criminal."}},
            {"coord": "B1", "character": {"name": "Bình", "profession": "Cook"}, "status": "INNOCENT", "initially_revealed": False,
             "clue": {"id": "C_B1", "type": "EXACTLY", "params": {"k": 3}, "region": ("neighbors", "B1"), "description": "Bình có đúng 3 hàng xóm là Criminal."}},
            {"coord": "C1", "character": {"name": "Chi", "profession": "Detective"}, "status": "INNOCENT", "initially_revealed": False,
             "clue": {"id": "C_C1", "type": "SAME", "params": {}, "region": ("cells", ["C1", "A2"]), "description": "Chi và Dũng có cùng trạng thái."}},
            {"coord": "A2", "character": {"name": "Dũng", "profession": "Clerk"}, "status": "INNOCENT", "initially_revealed": False,
             "clue": {"id": "C_A2", "type": "FACT", "params": {"status": Status.INNOCENT}, "region": ("cells", ["A2"]), "description": "Dũng là Innocent."}},
            {"coord": "B2", "character": {"name": "Én", "profession": "Doctor"}, "status": "CRIMINAL", "initially_revealed": False,
             "clue": {"id": "C_B2", "type": "EXACTLY", "params": {"k": 1}, "region": ("col", "A"), "description": "Cột A có đúng 1 Criminal."}},
            {"coord": "C2", "character": {"name": "Phi", "profession": "Farmer"}, "status": "CRIMINAL", "initially_revealed": False,
             "clue": {"id": "C_C2", "type": "DIFFERENT", "params": {}, "region": ("cells", ["C2", "B3"]), "description": "Phi và Huy khác trạng thái nhau."}},
            {"coord": "A3", "character": {"name": "Giang", "profession": "Lawyer"}, "status": "INNOCENT", "initially_revealed": False,
             "clue": {"id": "C_A3", "type": "AT_MOST", "params": {"k": 1}, "region": ("row", 3), "description": "Hàng 3 có tối đa 1 Criminal."}},
            {"coord": "B3", "character": {"name": "Huy", "profession": "Astronaut"}, "status": "INNOCENT", "initially_revealed": False,
             "clue": {"id": "C_B3", "type": "DIFFERENT", "params": {}, "region": ("cells", ["B3", "C3"]), "description": "Huy và Im khác trạng thái nhau."}},
            {"coord": "C3", "character": {"name": "Im", "profession": "Guard"}, "status": "CRIMINAL", "initially_revealed": False,
             "clue": {"id": "C_C3", "type": "FACT", "params": {"status": Status.CRIMINAL}, "region": ("cells", ["C3"]), "description": "Im là Criminal."}}
        ]
    }


def get_level_2_4x4() -> dict:
    """Level 2: 4x4 Puzzle (Apprentice Detective) - 16 characters (A to P)."""
    return {
        "id": "level_2_4x4",
        "name": "Vụ án 2: Thám tử tập sự",
        "name_en": "Case 2: Apprentice Detective",
        "size": 4,
        "difficulty": "Basic",
        "description": "Vụ án mở rộng lên khu phố 16 người với mạng lưới manh mối phức tạp.",
        "description_en": "The case expands to a district of 16 suspects with chained clues.",
        "cells": [
            # Row 1
            {"coord": "A1", "character": {"name": "An", "profession": "Guard"}, "status": "CRIMINAL", "initially_revealed": True,
             "clue": {"id": "C_A1", "type": "EXACTLY", "params": {"k": 1}, "region": ("row", 1), "description": "Hàng 1 có đúng 1 Criminal."}},
            {"coord": "B1", "character": {"name": "Bình", "profession": "Cook"}, "status": "INNOCENT", "initially_revealed": False,
             "clue": {"id": "C_B1", "type": "SAME", "params": {}, "region": ("cells", ["B1", "A2"]), "description": "Bình và Én cùng trạng thái."}},
            {"coord": "C1", "character": {"name": "Chi", "profession": "Detective"}, "status": "INNOCENT", "initially_revealed": False,
             "clue": {"id": "C_C1", "type": "SAME", "params": {}, "region": ("cells", ["C1", "D1"]), "description": "Chi và Dũng cùng trạng thái."}},
            {"coord": "D1", "character": {"name": "Dũng", "profession": "Clerk"}, "status": "INNOCENT", "initially_revealed": False,
             "clue": {"id": "C_D1", "type": "EXACTLY", "params": {"k": 1}, "region": ("col", "A"), "description": "Cột A có đúng 1 Criminal."}},
            
            # Row 2
            {"coord": "A2", "character": {"name": "Én", "profession": "Doctor"}, "status": "INNOCENT", "initially_revealed": False,
             "clue": {"id": "C_A2", "type": "DIFFERENT", "params": {}, "region": ("cells", ["A2", "B2"]), "description": "Én và Phi khác trạng thái."}},
            {"coord": "B2", "character": {"name": "Phi", "profession": "Farmer"}, "status": "CRIMINAL", "initially_revealed": False,
             "clue": {"id": "C_B2", "type": "EXACTLY", "params": {"k": 1}, "region": ("row", 2), "description": "Hàng 2 có đúng 1 Criminal."}},
            {"coord": "C2", "character": {"name": "Giang", "profession": "Lawyer"}, "status": "INNOCENT", "initially_revealed": False,
             "clue": {"id": "C_C2", "type": "SAME", "params": {}, "region": ("cells", ["C2", "D2"]), "description": "Giang và Huy cùng trạng thái."}},
            {"coord": "D2", "character": {"name": "Huy", "profession": "Astronaut"}, "status": "INNOCENT", "initially_revealed": False,
             "clue": {"id": "C_D2", "type": "EXACTLY", "params": {"k": 1}, "region": ("col", "B"), "description": "Cột B có đúng 1 Criminal."}},
            
            # Row 3
            {"coord": "A3", "character": {"name": "Im", "profession": "Guard"}, "status": "INNOCENT", "initially_revealed": False,
             "clue": {"id": "C_A3", "type": "DIFFERENT", "params": {}, "region": ("cells", ["A3", "C3"]), "description": "Im và Khoa khác trạng thái."}},
            {"coord": "B3", "character": {"name": "Jin", "profession": "Farmer"}, "status": "INNOCENT", "initially_revealed": False,
             "clue": {"id": "C_B3", "type": "EXACTLY", "params": {"k": 1}, "region": ("row", 3), "description": "Hàng 3 có đúng 1 Criminal."}},
            {"coord": "C3", "character": {"name": "Khoa", "profession": "Farmer"}, "status": "CRIMINAL", "initially_revealed": False,
             "clue": {"id": "C_C3", "type": "DIFFERENT", "params": {}, "region": ("cells", ["C3", "D3"]), "description": "Khoa và Linh khác trạng thái."}},
            {"coord": "D3", "character": {"name": "Linh", "profession": "Farmer"}, "status": "INNOCENT", "initially_revealed": False,
             "clue": {"id": "C_D3", "type": "EXACTLY", "params": {"k": 1}, "region": ("col", "C"), "description": "Cột C có đúng 1 Criminal."}},
            
            # Row 4
            {"coord": "A4", "character": {"name": "Mai", "profession": "Astronaut"}, "status": "INNOCENT", "initially_revealed": False,
             "clue": {"id": "C_A4", "type": "SAME", "params": {}, "region": ("cells", ["A4", "B4"]), "description": "Mai và Nam cùng trạng thái."}},
            {"coord": "B4", "character": {"name": "Nam", "profession": "Clerk"}, "status": "INNOCENT", "initially_revealed": False,
             "clue": {"id": "C_B4", "type": "SAME", "params": {}, "region": ("cells", ["B4", "C4"]), "description": "Nam và Oanh cùng trạng thái."}},
            {"coord": "C4", "character": {"name": "Oanh", "profession": "Clerk"}, "status": "INNOCENT", "initially_revealed": False,
             "clue": {"id": "C_C4", "type": "DIFFERENT", "params": {}, "region": ("cells", ["C4", "D4"]), "description": "Oanh và Phương khác trạng thái."}},
            {"coord": "D4", "character": {"name": "Phương", "profession": "Farmer"}, "status": "CRIMINAL", "initially_revealed": False,
             "clue": {"id": "C_D4", "type": "FACT", "params": {"status": Status.CRIMINAL}, "region": ("cells", ["D4"]), "description": "Phương là Criminal."}}
        ]
    }


def get_level_3_5x5() -> dict:
    """Level 3: 5x5 Puzzle (Mastermind) - 25 characters (An to Yến, A to Y)."""
    chars = [
        ["An", "Guard"], ["Bình", "Cook"], ["Chi", "Detective"], ["Dũng", "Clerk"], ["Én", "Doctor"],
        ["Phi", "Farmer"], ["Giang", "Lawyer"], ["Huy", "Astronaut"], ["Im", "Guard"], ["Jin", "Farmer"],
        ["Khoa", "Farmer"], ["Linh", "Farmer"], ["Mai", "Astronaut"], ["Nam", "Clerk"], ["Oanh", "Clerk"],
        ["Phương", "Farmer"], ["Quân", "Doctor"], ["Rạng", "Guard"], ["Sơn", "Doctor"], ["Tuấn", "Lawyer"],
        ["Uyên", "Astronaut"], ["Việt", "Lawyer"], ["Win", "Detective"], ["Xuân", "Guard"], ["Yến", "Cook"]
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
                clue = {"id": "C_B1", "type": "SAME", "params": {}, "region": ("cells", ["B1", "A2"]), "description": "Bình và Phi cùng trạng thái."}
            elif coord == "C1":
                clue = {"id": "C_C1", "type": "SAME", "params": {}, "region": ("cells", ["C1", "D1"]), "description": "Chi và Dũng cùng trạng thái."}
            elif coord == "D1":
                clue = {"id": "C_D1", "type": "SAME", "params": {}, "region": ("cells", ["D1", "E1"]), "description": "Dũng và Én cùng trạng thái."}
            elif coord == "E1":
                clue = {"id": "C_E1", "type": "EXACTLY", "params": {"k": 1}, "region": ("col", "A"), "description": "Cột A có đúng 1 Criminal."}
            
            elif coord == "A2":
                clue = {"id": "C_A2", "type": "DIFFERENT", "params": {}, "region": ("cells", ["A2", "B2"]), "description": "Phi và Giang khác trạng thái."}
            elif coord == "B2":
                clue = {"id": "C_B2", "type": "EXACTLY", "params": {"k": 1}, "region": ("row", 2), "description": "Hàng 2 có đúng 1 Criminal."}
            elif coord == "C2":
                clue = {"id": "C_C2", "type": "SAME", "params": {}, "region": ("cells", ["C2", "D2"]), "description": "Huy và Im cùng trạng thái."}
            elif coord == "D2":
                clue = {"id": "C_D2", "type": "SAME", "params": {}, "region": ("cells", ["D2", "E2"]), "description": "Im và Jin cùng trạng thái."}
            elif coord == "E2":
                clue = {"id": "C_E2", "type": "EXACTLY", "params": {"k": 1}, "region": ("col", "B"), "description": "Cột B có đúng 1 Criminal."}
                
            elif coord == "A3":
                clue = {"id": "C_A3", "type": "DIFFERENT", "params": {}, "region": ("cells", ["A3", "C3"]), "description": "Khoa và Mai khác trạng thái."}
            elif coord == "B3":
                clue = {"id": "C_B3", "type": "EXACTLY", "params": {"k": 1}, "region": ("row", 3), "description": "Hàng 3 có đúng 1 Criminal."}
            elif coord == "C3":
                clue = {"id": "C_C3", "type": "DIFFERENT", "params": {}, "region": ("cells", ["C3", "D3"]), "description": "Mai và Nam khác trạng thái."}
            elif coord == "D3":
                clue = {"id": "C_D3", "type": "SAME", "params": {}, "region": ("cells", ["D3", "E3"]), "description": "Nam và Oanh cùng trạng thái."}
            elif coord == "E3":
                clue = {"id": "C_E3", "type": "EXACTLY", "params": {"k": 1}, "region": ("col", "C"), "description": "Cột C có đúng 1 Criminal."}
                
            elif coord == "A4":
                clue = {"id": "C_A4", "type": "DIFFERENT", "params": {}, "region": ("cells", ["A4", "D4"]), "description": "Phương và Sơn khác trạng thái."}
            elif coord == "B4":
                clue = {"id": "C_B4", "type": "EXACTLY", "params": {"k": 1}, "region": ("row", 4), "description": "Hàng 4 có đúng 1 Criminal."}
            elif coord == "C4":
                clue = {"id": "C_C4", "type": "SAME", "params": {}, "region": ("cells", ["C4", "E4"]), "description": "Rạng và Tuấn cùng trạng thái."}
            elif coord == "D4":
                clue = {"id": "C_D4", "type": "DIFFERENT", "params": {}, "region": ("cells", ["D4", "E4"]), "description": "Sơn và Tuấn khác trạng thái."}
            elif coord == "E4":
                clue = {"id": "C_E4", "type": "EXACTLY", "params": {"k": 1}, "region": ("col", "D"), "description": "Cột D có đúng 1 Criminal."}
                
            elif coord == "A5":
                clue = {"id": "C_A5", "type": "SAME", "params": {}, "region": ("cells", ["A5", "B5"]), "description": "Uyên và Việt cùng trạng thái."}
            elif coord == "B5":
                clue = {"id": "C_B5", "type": "SAME", "params": {}, "region": ("cells", ["B5", "C5"]), "description": "Việt và Win cùng trạng thái."}
            elif coord == "C5":
                clue = {"id": "C_C5", "type": "SAME", "params": {}, "region": ("cells", ["C5", "D5"]), "description": "Win và Xuân cùng trạng thái."}
            elif coord == "D5":
                clue = {"id": "C_D5", "type": "DIFFERENT", "params": {}, "region": ("cells", ["D5", "E5"]), "description": "Xuân và Yến khác trạng thái."}
            elif coord == "E5":
                clue = {"id": "C_E5", "type": "FACT", "params": {"status": Status.CRIMINAL}, "region": ("cells", ["E5"]), "description": "Yến là Criminal."}

            cells.append({
                "coord": coord,
                "character": {"name": name, "profession": prof},
                "status": status,
                "initially_revealed": init_rev,
                "clue": clue
            })

    return {
        "id": "level_3_5x5",
        "name": "Vụ án 3: Đại án thành phố",
        "name_en": "Case 3: City-wide Case",
        "size": 5,
        "difficulty": "Basic",
        "description": "Đại án toàn thành phố với 25 nghi phạm. Manh mối còn trực tiếp, hợp để khởi động.",
        "description_en": "A city-wide case with 25 suspects. Clues are still direct, a good warm-up.",
        "cells": cells
    }


def get_level_4_3x3() -> dict:
    """Level 4: 3x3 puzzle (Easy)."""
    return {
        "id": "level_4_3x3",
        "name": "Vụ án 4: Manh mối đầu tiên",
        "name_en": "Case 4: First Leads",
        "size": 3,
        "difficulty": "Basic",
        "description": "Thị trấn 9 cư dân, 2 người đã lộ diện; mỗi bước chỉ cần một manh mối.",
        "description_en": "A town of 9 residents with 2 revealed from the start; every step needs one clue.",
        "cells": [
            {"coord": "A1", "character": {"name": "An", "profession": "Guard"}, "status": "CRIMINAL", "initially_revealed": False,
             "clue": {"id": "C_A1", "type": "EXACTLY", "params": {"status": Status.CRIMINAL, "k": 0}, "region": ("neighbors", "C1"), "description": "Hàng xóm của Chi có đúng 0 người là Criminal."}},
            {"coord": "B1", "character": {"name": "Bình", "profession": "Cook"}, "status": "INNOCENT", "initially_revealed": False,
             "clue": {"id": "C_B1", "type": "DIFFERENT", "params": {}, "region": ("cells", ["C2", "A1"]), "description": "Phi và An khác trạng thái nhau."}},
            {"coord": "C1", "character": {"name": "Chi", "profession": "Detective"}, "status": "CRIMINAL", "initially_revealed": False,
             "clue": {"id": "C_C1", "type": "EXACTLY", "params": {"status": Status.CRIMINAL, "k": 2}, "region": ("row", 3), "description": "Hàng 3 có đúng 2 Criminal."}},
            {"coord": "A2", "character": {"name": "Dũng", "profession": "Clerk"}, "status": "INNOCENT", "initially_revealed": False,
             "clue": {"id": "C_A2", "type": "SAME", "params": {}, "region": ("cells", ["B3", "B1"]), "description": "Huy và Bình có cùng trạng thái."}},
            {"coord": "B2", "character": {"name": "Én", "profession": "Doctor"}, "status": "INNOCENT", "initially_revealed": False,
             "clue": {"id": "C_B2", "type": "EXACTLY", "params": {"status": Status.CRIMINAL, "k": 2}, "region": ("row", 1), "description": "Hàng 1 có đúng 2 Criminal."}},
            {"coord": "C2", "character": {"name": "Phi", "profession": "Farmer"}, "status": "INNOCENT", "initially_revealed": False,
             "clue": {"id": "C_C2", "type": "FACT", "params": {"status": Status.INNOCENT}, "region": ("cells", ["B3"]), "description": "Huy là Innocent."}},
            {"coord": "A3", "character": {"name": "Giang", "profession": "Lawyer"}, "status": "CRIMINAL", "initially_revealed": False,
             "clue": {"id": "C_A3", "type": "EXACTLY", "params": {"status": Status.CRIMINAL, "k": 0}, "region": ("neighbors", "A3"), "description": "Hàng xóm của Giang có đúng 0 người là Criminal."}},
            {"coord": "B3", "character": {"name": "Huy", "profession": "Astronaut"}, "status": "INNOCENT", "initially_revealed": True,
             "clue": {"id": "C_B3", "type": "FACT", "params": {"status": Status.CRIMINAL}, "region": ("cells", ["A1"]), "description": "An là Criminal."}},
            {"coord": "C3", "character": {"name": "Im", "profession": "Guard"}, "status": "CRIMINAL", "initially_revealed": True,
             "clue": {"id": "C_C3", "type": "EXACTLY", "params": {"status": Status.CRIMINAL, "k": 0}, "region": ("neighbors", "C3"), "description": "Hàng xóm của Im có đúng 0 người là Criminal."}},
        ]
    }


def get_level_5_3x3() -> dict:
    """Level 5: 3x3 puzzle (Medium)."""
    return {
        "id": "level_5_3x3",
        "name": "Vụ án 5: Chuỗi suy luận ngắn",
        "name_en": "Case 5: Short Chain",
        "size": 3,
        "difficulty": "Basic",
        "description": "Chỉ 1 người lộ diện; manh mối đa dạng (IMPLIES, AT_LEAST...), mỗi bước một manh mối.",
        "description_en": "Only 1 revealed; varied clue types (IMPLIES, AT_LEAST...), one clue per step.",
        "cells": [
            {"coord": "A1", "character": {"name": "An", "profession": "Guard"}, "status": "CRIMINAL", "initially_revealed": False,
             "clue": {"id": "C_A1", "type": "EXACTLY", "params": {"status": Status.CRIMINAL, "k": 1}, "region": ("neighbors", "A3"), "description": "Hàng xóm của Giang có đúng 1 người là Criminal."}},
            {"coord": "B1", "character": {"name": "Bình", "profession": "Cook"}, "status": "INNOCENT", "initially_revealed": False,
             "clue": {"id": "C_B1", "type": "SAME", "params": {}, "region": ("cells", ["B3", "C2"]), "description": "Huy và Phi có cùng trạng thái."}},
            {"coord": "C1", "character": {"name": "Chi", "profession": "Detective"}, "status": "CRIMINAL", "initially_revealed": False,
             "clue": {"id": "C_C1", "type": "DIFFERENT", "params": {}, "region": ("cells", ["B2", "A2"]), "description": "Én và Dũng khác trạng thái nhau."}},
            {"coord": "A2", "character": {"name": "Dũng", "profession": "Clerk"}, "status": "INNOCENT", "initially_revealed": False,
             "clue": {"id": "C_A2", "type": "EXACTLY", "params": {"status": Status.CRIMINAL, "k": 2}, "region": ("row", 1), "description": "Hàng 1 có đúng 2 Criminal."}},
            {"coord": "B2", "character": {"name": "Én", "profession": "Doctor"}, "status": "CRIMINAL", "initially_revealed": False,
             "clue": {"id": "C_B2", "type": "EXACTLY", "params": {"status": Status.CRIMINAL, "k": 1}, "region": ("neighbors", "C1"), "description": "Hàng xóm của Chi có đúng 1 người là Criminal."}},
            {"coord": "C2", "character": {"name": "Phi", "profession": "Farmer"}, "status": "INNOCENT", "initially_revealed": False,
             "clue": {"id": "C_C2", "type": "SAME", "params": {}, "region": ("cells", ["A3", "A1"]), "description": "Giang và An có cùng trạng thái."}},
            {"coord": "A3", "character": {"name": "Giang", "profession": "Lawyer"}, "status": "CRIMINAL", "initially_revealed": False,
             "clue": {"id": "C_A3", "type": "IMPLIES", "params": {}, "region": ("cells", ["A2", "B3"]), "description": "Nếu Dũng là Criminal thì Huy cũng là Criminal."}},
            {"coord": "B3", "character": {"name": "Huy", "profession": "Astronaut"}, "status": "INNOCENT", "initially_revealed": True,
             "clue": {"id": "C_B3", "type": "EXACTLY", "params": {"status": Status.CRIMINAL, "k": 2}, "region": ("row", 3), "description": "Hàng 3 có đúng 2 Criminal."}},
            {"coord": "C3", "character": {"name": "Im", "profession": "Guard"}, "status": "CRIMINAL", "initially_revealed": False,
             "clue": {"id": "C_C3", "type": "SAME", "params": {}, "region": ("cells", ["B2", "C3"]), "description": "Én và Im có cùng trạng thái."}},
        ]
    }


def get_level_6_4x4() -> dict:
    """Level 6: 4x4 puzzle (Medium)."""
    return {
        "id": "level_6_4x4",
        "name": "Vụ án 6: Khu phố bí ẩn",
        "name_en": "Case 6: Hidden District",
        "size": 4,
        "difficulty": "Easy",
        "description": "16 nghi phạm, 2 người lộ diện; nhiều lối đi, mỗi bước một manh mối.",
        "description_en": "16 suspects, 2 revealed; several ways forward, one clue per step.",
        "cells": [
            {"coord": "A1", "character": {"name": "An", "profession": "Guard"}, "status": "CRIMINAL", "initially_revealed": False,
             "clue": {"id": "C_A1", "type": "DIFFERENT", "params": {}, "region": ("cells", ["D4", "B2"]), "description": "Phương và Phi khác trạng thái nhau."}},
            {"coord": "B1", "character": {"name": "Bình", "profession": "Cook"}, "status": "INNOCENT", "initially_revealed": False,
             "clue": {"id": "C_B1", "type": "AT_MOST", "params": {"status": Status.CRIMINAL, "k": 3}, "region": ("row", 2), "description": "Hàng 2 có tối đa 3 Criminal."}},
            {"coord": "C1", "character": {"name": "Chi", "profession": "Detective"}, "status": "INNOCENT", "initially_revealed": False,
             "clue": {"id": "C_C1", "type": "SAME", "params": {}, "region": ("cells", ["D1", "B3"]), "description": "Dũng và Jin có cùng trạng thái."}},
            {"coord": "D1", "character": {"name": "Dũng", "profession": "Clerk"}, "status": "INNOCENT", "initially_revealed": False,
             "clue": {"id": "C_D1", "type": "EXACTLY", "params": {"status": Status.CRIMINAL, "k": 2}, "region": ("neighbors", "C3"), "description": "Hàng xóm của Khoa có đúng 2 người là Criminal."}},
            {"coord": "A2", "character": {"name": "Én", "profession": "Doctor"}, "status": "CRIMINAL", "initially_revealed": False,
             "clue": {"id": "C_A2", "type": "IMPLIES", "params": {}, "region": ("cells", ["D1", "B2"]), "description": "Nếu Dũng là Criminal thì Phi cũng là Criminal."}},
            {"coord": "B2", "character": {"name": "Phi", "profession": "Farmer"}, "status": "INNOCENT", "initially_revealed": False,
             "clue": {"id": "C_B2", "type": "IMPLIES", "params": {}, "region": ("cells", ["C3", "B3"]), "description": "Nếu Khoa là Criminal thì Jin cũng là Criminal."}},
            {"coord": "C2", "character": {"name": "Giang", "profession": "Lawyer"}, "status": "CRIMINAL", "initially_revealed": True,
             "clue": {"id": "C_C2", "type": "AT_MOST", "params": {"status": Status.CRIMINAL, "k": 1}, "region": ("neighbors", "A1"), "description": "Hàng xóm của An có tối đa 1 người là Criminal."}},
            {"coord": "D2", "character": {"name": "Huy", "profession": "Astronaut"}, "status": "INNOCENT", "initially_revealed": False,
             "clue": {"id": "C_D2", "type": "IMPLIES", "params": {}, "region": ("cells", ["C3", "D1"]), "description": "Nếu Khoa là Criminal thì Dũng cũng là Criminal."}},
            {"coord": "A3", "character": {"name": "Im", "profession": "Guard"}, "status": "CRIMINAL", "initially_revealed": False,
             "clue": {"id": "C_A3", "type": "AT_MOST", "params": {"status": Status.CRIMINAL, "k": 2}, "region": ("row", 4), "description": "Hàng 4 có tối đa 2 Criminal."}},
            {"coord": "B3", "character": {"name": "Jin", "profession": "Farmer"}, "status": "INNOCENT", "initially_revealed": False,
             "clue": {"id": "C_B3", "type": "EXACTLY", "params": {"status": Status.CRIMINAL, "k": 0}, "region": ("neighbors", "D4"), "description": "Hàng xóm của Phương có đúng 0 người là Criminal."}},
            {"coord": "C3", "character": {"name": "Khoa", "profession": "Farmer"}, "status": "INNOCENT", "initially_revealed": False,
             "clue": {"id": "C_C3", "type": "EXACTLY", "params": {"status": Status.CRIMINAL, "k": 4}, "region": ("col", "A"), "description": "Cột A có đúng 4 Criminal."}},
            {"coord": "D3", "character": {"name": "Linh", "profession": "Farmer"}, "status": "INNOCENT", "initially_revealed": False,
             "clue": {"id": "C_D3", "type": "AT_MOST", "params": {"status": Status.CRIMINAL, "k": 1}, "region": ("neighbors", "C2"), "description": "Hàng xóm của Giang có tối đa 1 người là Criminal."}},
            {"coord": "A4", "character": {"name": "Mai", "profession": "Astronaut"}, "status": "CRIMINAL", "initially_revealed": False,
             "clue": {"id": "C_A4", "type": "IMPLIES", "params": {}, "region": ("cells", ["C1", "B3"]), "description": "Nếu Chi là Criminal thì Jin cũng là Criminal."}},
            {"coord": "B4", "character": {"name": "Nam", "profession": "Clerk"}, "status": "INNOCENT", "initially_revealed": False,
             "clue": {"id": "C_B4", "type": "IMPLIES", "params": {}, "region": ("cells", ["C3", "B3"]), "description": "Nếu Khoa là Criminal thì Jin cũng là Criminal."}},
            {"coord": "C4", "character": {"name": "Oanh", "profession": "Clerk"}, "status": "INNOCENT", "initially_revealed": False,
             "clue": {"id": "C_C4", "type": "SAME", "params": {}, "region": ("cells", ["B3", "C1"]), "description": "Jin và Chi có cùng trạng thái."}},
            {"coord": "D4", "character": {"name": "Phương", "profession": "Farmer"}, "status": "CRIMINAL", "initially_revealed": True,
             "clue": {"id": "C_D4", "type": "AT_MOST", "params": {"status": Status.CRIMINAL, "k": 1}, "region": ("col", "D"), "description": "Cột D có tối đa 1 Criminal."}},
        ]
    }


def get_level_7_4x4() -> dict:
    """Level 7: 4x4 puzzle (Hard)."""
    return {
        "id": "level_7_4x4",
        "name": "Vụ án 7: Đa số thầm lặng",
        "name_en": "Case 7: Silent Majority",
        "size": 4,
        "difficulty": "Easy",
        "description": "16 nghi phạm, chỉ 1 người lộ diện; manh mối đa số, hàng xóm và IMPLIES.",
        "description_en": "16 suspects, 1 revealed; majority, neighbor and IMPLIES clues.",
        "cells": [
            {"coord": "A1", "character": {"name": "An", "profession": "Guard"}, "status": "CRIMINAL", "initially_revealed": False,
             "clue": {"id": "C_A1", "type": "EXACTLY", "params": {"status": Status.CRIMINAL, "k": 1}, "region": ("row", 3), "description": "Hàng 3 có đúng 1 Criminal."}},
            {"coord": "B1", "character": {"name": "Bình", "profession": "Cook"}, "status": "INNOCENT", "initially_revealed": False,
             "clue": {"id": "C_B1", "type": "AT_MOST", "params": {"status": Status.CRIMINAL, "k": 1}, "region": ("row", 1), "description": "Hàng 1 có tối đa 1 Criminal."}},
            {"coord": "C1", "character": {"name": "Chi", "profession": "Detective"}, "status": "INNOCENT", "initially_revealed": False,
             "clue": {"id": "C_C1", "type": "AT_MOST", "params": {"status": Status.CRIMINAL, "k": 2}, "region": ("row", 4), "description": "Hàng 4 có tối đa 2 Criminal."}},
            {"coord": "D1", "character": {"name": "Dũng", "profession": "Clerk"}, "status": "INNOCENT", "initially_revealed": False,
             "clue": {"id": "C_D1", "type": "IMPLIES", "params": {}, "region": ("cells", ["A4", "D4"]), "description": "Nếu Mai là Criminal thì Phương cũng là Criminal."}},
            {"coord": "A2", "character": {"name": "Én", "profession": "Doctor"}, "status": "CRIMINAL", "initially_revealed": False,
             "clue": {"id": "C_A2", "type": "IMPLIES", "params": {}, "region": ("cells", ["B3", "A1"]), "description": "Nếu Jin là Criminal thì An cũng là Criminal."}},
            {"coord": "B2", "character": {"name": "Phi", "profession": "Farmer"}, "status": "INNOCENT", "initially_revealed": False,
             "clue": {"id": "C_B2", "type": "EXACTLY", "params": {"status": Status.CRIMINAL, "k": 3}, "region": ("neighbors", "C3"), "description": "Hàng xóm của Khoa có đúng 3 người là Criminal."}},
            {"coord": "C2", "character": {"name": "Giang", "profession": "Lawyer"}, "status": "CRIMINAL", "initially_revealed": False,
             "clue": {"id": "C_C2", "type": "AT_LEAST", "params": {"status": Status.CRIMINAL, "k": 4}, "region": ("neighbors", "B2"), "description": "Hàng xóm của Phi có tối thiểu 4 người là Criminal."}},
            {"coord": "D2", "character": {"name": "Huy", "profession": "Astronaut"}, "status": "CRIMINAL", "initially_revealed": False,
             "clue": {"id": "C_D2", "type": "MAJORITY", "params": {"status": Status.INNOCENT}, "region": ("neighbors", "C3"), "description": "Hàng xóm của Khoa: đa số là Innocent."}},
            {"coord": "A3", "character": {"name": "Im", "profession": "Guard"}, "status": "CRIMINAL", "initially_revealed": False,
             "clue": {"id": "C_A3", "type": "EXACTLY", "params": {"status": Status.CRIMINAL, "k": 1}, "region": ("col", "C"), "description": "Cột C có đúng 1 Criminal."}},
            {"coord": "B3", "character": {"name": "Jin", "profession": "Farmer"}, "status": "INNOCENT", "initially_revealed": False,
             "clue": {"id": "C_B3", "type": "IMPLIES", "params": {}, "region": ("cells", ["C4", "B2"]), "description": "Nếu Oanh là Criminal thì Phi cũng là Criminal."}},
            {"coord": "C3", "character": {"name": "Khoa", "profession": "Farmer"}, "status": "INNOCENT", "initially_revealed": False,
             "clue": {"id": "C_C3", "type": "EXACTLY", "params": {"status": Status.CRIMINAL, "k": 3}, "region": ("neighbors", "B1"), "description": "Hàng xóm của Bình có đúng 3 người là Criminal."}},
            {"coord": "D3", "character": {"name": "Linh", "profession": "Farmer"}, "status": "INNOCENT", "initially_revealed": False,
             "clue": {"id": "C_D3", "type": "AT_LEAST", "params": {"status": Status.CRIMINAL, "k": 1}, "region": ("neighbors", "B4"), "description": "Hàng xóm của Nam có tối thiểu 1 người là Criminal."}},
            {"coord": "A4", "character": {"name": "Mai", "profession": "Astronaut"}, "status": "CRIMINAL", "initially_revealed": True,
             "clue": {"id": "C_A4", "type": "EXACTLY", "params": {"status": Status.CRIMINAL, "k": 0}, "region": ("col", "B"), "description": "Cột B có đúng 0 Criminal."}},
            {"coord": "B4", "character": {"name": "Nam", "profession": "Clerk"}, "status": "INNOCENT", "initially_revealed": False,
             "clue": {"id": "C_B4", "type": "AT_MOST", "params": {"status": Status.CRIMINAL, "k": 3}, "region": ("row", 4), "description": "Hàng 4 có tối đa 3 Criminal."}},
            {"coord": "C4", "character": {"name": "Oanh", "profession": "Clerk"}, "status": "INNOCENT", "initially_revealed": False,
             "clue": {"id": "C_C4", "type": "EXACTLY", "params": {"status": Status.CRIMINAL, "k": 4}, "region": ("col", "A"), "description": "Cột A có đúng 4 Criminal."}},
            {"coord": "D4", "character": {"name": "Phương", "profession": "Farmer"}, "status": "CRIMINAL", "initially_revealed": False,
             "clue": {"id": "C_D4", "type": "MAJORITY", "params": {"status": Status.CRIMINAL}, "region": ("row", 2), "description": "Hàng 2: đa số là Criminal."}},
        ]
    }


def get_level_8_5x5() -> dict:
    """Level 8: 5x5 puzzle (Hard)."""
    return {
        "id": "level_8_5x5",
        "name": "Vụ án 8: Mạng lưới ngầm",
        "name_en": "Case 8: Underground Network",
        "size": 5,
        "difficulty": "Easy",
        "description": "25 nghi phạm, 2 người lộ diện; bàn cờ lớn nhưng suy luận vẫn trực tiếp.",
        "description_en": "25 suspects, 2 revealed; a big board but direct deductions.",
        "cells": [
            {"coord": "A1", "character": {"name": "An", "profession": "Guard"}, "status": "INNOCENT", "initially_revealed": False,
             "clue": {"id": "C_A1", "type": "EXACTLY", "params": {"status": Status.INNOCENT, "k": 2}, "region": ("row", 4), "description": "Hàng 4 có đúng 2 Innocent."}},
            {"coord": "B1", "character": {"name": "Bình", "profession": "Cook"}, "status": "CRIMINAL", "initially_revealed": False,
             "clue": {"id": "C_B1", "type": "EXACTLY", "params": {"status": Status.CRIMINAL, "k": 2}, "region": ("col", "B"), "description": "Cột B có đúng 2 Criminal."}},
            {"coord": "C1", "character": {"name": "Chi", "profession": "Detective"}, "status": "INNOCENT", "initially_revealed": False,
             "clue": {"id": "C_C1", "type": "EXACTLY", "params": {"status": Status.CRIMINAL, "k": 1}, "region": ("row", 5), "description": "Hàng 5 có đúng 1 Criminal."}},
            {"coord": "D1", "character": {"name": "Dũng", "profession": "Clerk"}, "status": "INNOCENT", "initially_revealed": False,
             "clue": {"id": "C_D1", "type": "EXACTLY", "params": {"status": Status.CRIMINAL, "k": 1}, "region": ("neighbors", "C5"), "description": "Hàng xóm của Win có đúng 1 người là Criminal."}},
            {"coord": "E1", "character": {"name": "Én", "profession": "Doctor"}, "status": "INNOCENT", "initially_revealed": False,
             "clue": {"id": "C_E1", "type": "SAME", "params": {}, "region": ("cells", ["E1", "A5"]), "description": "Én và Uyên có cùng trạng thái."}},
            {"coord": "A2", "character": {"name": "Phi", "profession": "Farmer"}, "status": "INNOCENT", "initially_revealed": False,
             "clue": {"id": "C_A2", "type": "AT_MOST", "params": {"status": Status.CRIMINAL, "k": 2}, "region": ("neighbors", "A1"), "description": "Hàng xóm của An có tối đa 2 người là Criminal."}},
            {"coord": "B2", "character": {"name": "Giang", "profession": "Lawyer"}, "status": "INNOCENT", "initially_revealed": False,
             "clue": {"id": "C_B2", "type": "AT_MOST", "params": {"status": Status.CRIMINAL, "k": 5}, "region": ("neighbors", "D4"), "description": "Hàng xóm của Sơn có tối đa 5 người là Criminal."}},
            {"coord": "C2", "character": {"name": "Huy", "profession": "Astronaut"}, "status": "INNOCENT", "initially_revealed": False,
             "clue": {"id": "C_C2", "type": "EXACTLY", "params": {"status": Status.CRIMINAL, "k": 2}, "region": ("col", "B"), "description": "Cột B có đúng 2 Criminal."}},
            {"coord": "D2", "character": {"name": "Im", "profession": "Guard"}, "status": "CRIMINAL", "initially_revealed": False,
             "clue": {"id": "C_D2", "type": "SAME", "params": {}, "region": ("cells", ["A2", "E3"]), "description": "Phi và Oanh có cùng trạng thái."}},
            {"coord": "E2", "character": {"name": "Jin", "profession": "Farmer"}, "status": "CRIMINAL", "initially_revealed": False,
             "clue": {"id": "C_E2", "type": "DIFFERENT", "params": {}, "region": ("cells", ["D5", "C3"]), "description": "Xuân và Mai khác trạng thái nhau."}},
            {"coord": "A3", "character": {"name": "Khoa", "profession": "Farmer"}, "status": "INNOCENT", "initially_revealed": False,
             "clue": {"id": "C_A3", "type": "DIFFERENT", "params": {}, "region": ("cells", ["E4", "D1"]), "description": "Tuấn và Dũng khác trạng thái nhau."}},
            {"coord": "B3", "character": {"name": "Linh", "profession": "Farmer"}, "status": "INNOCENT", "initially_revealed": True,
             "clue": {"id": "C_B3", "type": "DIFFERENT", "params": {}, "region": ("cells", ["C1", "E5"]), "description": "Chi và Yến khác trạng thái nhau."}},
            {"coord": "C3", "character": {"name": "Mai", "profession": "Astronaut"}, "status": "CRIMINAL", "initially_revealed": False,
             "clue": {"id": "C_C3", "type": "EXACTLY", "params": {"status": Status.INNOCENT, "k": 3}, "region": ("row", 3), "description": "Hàng 3 có đúng 3 Innocent."}},
            {"coord": "D3", "character": {"name": "Nam", "profession": "Clerk"}, "status": "CRIMINAL", "initially_revealed": False,
             "clue": {"id": "C_D3", "type": "IMPLIES", "params": {}, "region": ("cells", ["B3", "D4"]), "description": "Nếu Linh là Criminal thì Sơn cũng là Criminal."}},
            {"coord": "E3", "character": {"name": "Oanh", "profession": "Clerk"}, "status": "INNOCENT", "initially_revealed": False,
             "clue": {"id": "C_E3", "type": "SAME", "params": {}, "region": ("cells", ["E5", "D2"]), "description": "Yến và Im có cùng trạng thái."}},
            {"coord": "A4", "character": {"name": "Phương", "profession": "Farmer"}, "status": "CRIMINAL", "initially_revealed": False,
             "clue": {"id": "C_A4", "type": "AT_LEAST", "params": {"status": Status.CRIMINAL, "k": 1}, "region": ("neighbors", "D1"), "description": "Hàng xóm của Dũng có tối thiểu 1 người là Criminal."}},
            {"coord": "B4", "character": {"name": "Quân", "profession": "Doctor"}, "status": "CRIMINAL", "initially_revealed": False,
             "clue": {"id": "C_B4", "type": "IMPLIES", "params": {}, "region": ("cells", ["E1", "E4"]), "description": "Nếu Én là Criminal thì Tuấn cũng là Criminal."}},
            {"coord": "C4", "character": {"name": "Rạng", "profession": "Guard"}, "status": "INNOCENT", "initially_revealed": False,
             "clue": {"id": "C_C4", "type": "IMPLIES", "params": {}, "region": ("cells", ["A2", "B1"]), "description": "Nếu Phi là Criminal thì Bình cũng là Criminal."}},
            {"coord": "D4", "character": {"name": "Sơn", "profession": "Doctor"}, "status": "INNOCENT", "initially_revealed": True,
             "clue": {"id": "C_D4", "type": "EXACTLY", "params": {"status": Status.CRIMINAL, "k": 0}, "region": ("neighbors", "B1"), "description": "Hàng xóm của Bình có đúng 0 người là Criminal."}},
            {"coord": "E4", "character": {"name": "Tuấn", "profession": "Lawyer"}, "status": "CRIMINAL", "initially_revealed": False,
             "clue": {"id": "C_E4", "type": "SAME", "params": {}, "region": ("cells", ["A5", "C1"]), "description": "Uyên và Chi có cùng trạng thái."}},
            {"coord": "A5", "character": {"name": "Uyên", "profession": "Astronaut"}, "status": "INNOCENT", "initially_revealed": False,
             "clue": {"id": "C_A5", "type": "DIFFERENT", "params": {}, "region": ("cells", ["E1", "B4"]), "description": "Én và Quân khác trạng thái nhau."}},
            {"coord": "B5", "character": {"name": "Việt", "profession": "Lawyer"}, "status": "INNOCENT", "initially_revealed": False,
             "clue": {"id": "C_B5", "type": "AT_MOST", "params": {"status": Status.CRIMINAL, "k": 1}, "region": ("row", 5), "description": "Hàng 5 có tối đa 1 Criminal."}},
            {"coord": "C5", "character": {"name": "Win", "profession": "Detective"}, "status": "INNOCENT", "initially_revealed": False,
             "clue": {"id": "C_C5", "type": "AT_LEAST", "params": {"status": Status.CRIMINAL, "k": 3}, "region": ("neighbors", "C4"), "description": "Hàng xóm của Rạng có tối thiểu 3 người là Criminal."}},
            {"coord": "D5", "character": {"name": "Xuân", "profession": "Guard"}, "status": "INNOCENT", "initially_revealed": False,
             "clue": {"id": "C_D5", "type": "AT_MOST", "params": {"status": Status.CRIMINAL, "k": 2}, "region": ("row", 5), "description": "Hàng 5 có tối đa 2 Criminal."}},
            {"coord": "E5", "character": {"name": "Yến", "profession": "Cook"}, "status": "CRIMINAL", "initially_revealed": False,
             "clue": {"id": "C_E5", "type": "AT_LEAST", "params": {"status": Status.CRIMINAL, "k": 4}, "region": ("neighbors", "E3"), "description": "Hàng xóm của Oanh có tối thiểu 4 người là Criminal."}},
        ]
    }


def get_level_9_5x5() -> dict:
    """Level 9: 5x5 puzzle (Expert)."""
    return {
        "id": "level_9_5x5",
        "name": "Vụ án 9: Mạng lưới chằng chịt",
        "name_en": "Case 9: Tangled Web",
        "size": 5,
        "difficulty": "Easy",
        "description": "25 nghi phạm, chỉ 1 người lộ diện; chuỗi suy luận dài nhưng mỗi bước chỉ cần một manh mối.",
        "description_en": "25 suspects, 1 revealed; a long chain, but each step needs just one clue.",
        "cells": [
            {"coord": "A1", "character": {"name": "An", "profession": "Guard"}, "status": "INNOCENT", "initially_revealed": False,
             "clue": {"id": "C_A1", "type": "AT_MOST", "params": {"status": Status.CRIMINAL, "k": 3}, "region": ("col", "E"), "description": "Cột E có tối đa 3 Criminal."}},
            {"coord": "B1", "character": {"name": "Bình", "profession": "Cook"}, "status": "CRIMINAL", "initially_revealed": False,
             "clue": {"id": "C_B1", "type": "IMPLIES", "params": {}, "region": ("cells", ["C1", "D1"]), "description": "Nếu Chi là Criminal thì Dũng cũng là Criminal."}},
            {"coord": "C1", "character": {"name": "Chi", "profession": "Detective"}, "status": "INNOCENT", "initially_revealed": False,
             "clue": {"id": "C_C1", "type": "IMPLIES", "params": {}, "region": ("cells", ["D4", "B1"]), "description": "Nếu Sơn là Criminal thì Bình cũng là Criminal."}},
            {"coord": "D1", "character": {"name": "Dũng", "profession": "Clerk"}, "status": "INNOCENT", "initially_revealed": False,
             "clue": {"id": "C_D1", "type": "MAJORITY", "params": {"status": Status.CRIMINAL}, "region": ("neighbors", "A5"), "description": "Hàng xóm của Uyên: đa số là Criminal."}},
            {"coord": "E1", "character": {"name": "Én", "profession": "Doctor"}, "status": "INNOCENT", "initially_revealed": False,
             "clue": {"id": "C_E1", "type": "IMPLIES", "params": {}, "region": ("cells", ["E1", "E4"]), "description": "Nếu Én là Criminal thì Tuấn cũng là Criminal."}},
            {"coord": "A2", "character": {"name": "Phi", "profession": "Farmer"}, "status": "INNOCENT", "initially_revealed": False,
             "clue": {"id": "C_A2", "type": "AT_MOST", "params": {"status": Status.CRIMINAL, "k": 2}, "region": ("col", "D"), "description": "Cột D có tối đa 2 Criminal."}},
            {"coord": "B2", "character": {"name": "Giang", "profession": "Lawyer"}, "status": "INNOCENT", "initially_revealed": False,
             "clue": {"id": "C_B2", "type": "IMPLIES", "params": {}, "region": ("cells", ["E1", "E5"]), "description": "Nếu Én là Criminal thì Yến cũng là Criminal."}},
            {"coord": "C2", "character": {"name": "Huy", "profession": "Astronaut"}, "status": "INNOCENT", "initially_revealed": False,
             "clue": {"id": "C_C2", "type": "EXACTLY", "params": {"status": Status.CRIMINAL, "k": 4}, "region": ("neighbors", "E3"), "description": "Hàng xóm của Oanh có đúng 4 người là Criminal."}},
            {"coord": "D2", "character": {"name": "Im", "profession": "Guard"}, "status": "CRIMINAL", "initially_revealed": False,
             "clue": {"id": "C_D2", "type": "AT_LEAST", "params": {"status": Status.CRIMINAL, "k": 4}, "region": ("neighbors", "C2"), "description": "Hàng xóm của Huy có tối thiểu 4 người là Criminal."}},
            {"coord": "E2", "character": {"name": "Jin", "profession": "Farmer"}, "status": "CRIMINAL", "initially_revealed": False,
             "clue": {"id": "C_E2", "type": "SAME", "params": {}, "region": ("cells", ["C5", "D1"]), "description": "Win và Dũng có cùng trạng thái."}},
            {"coord": "A3", "character": {"name": "Khoa", "profession": "Farmer"}, "status": "INNOCENT", "initially_revealed": False,
             "clue": {"id": "C_A3", "type": "EXACTLY", "params": {"status": Status.CRIMINAL, "k": 3}, "region": ("neighbors", "B4"), "description": "Hàng xóm của Quân có đúng 3 người là Criminal."}},
            {"coord": "B3", "character": {"name": "Linh", "profession": "Farmer"}, "status": "CRIMINAL", "initially_revealed": False,
             "clue": {"id": "C_B3", "type": "SAME", "params": {}, "region": ("cells", ["B3", "C3"]), "description": "Linh và Mai có cùng trạng thái."}},
            {"coord": "C3", "character": {"name": "Mai", "profession": "Astronaut"}, "status": "CRIMINAL", "initially_revealed": False,
             "clue": {"id": "C_C3", "type": "IMPLIES", "params": {}, "region": ("cells", ["A3", "B5"]), "description": "Nếu Khoa là Criminal thì Việt cũng là Criminal."}},
            {"coord": "D3", "character": {"name": "Nam", "profession": "Clerk"}, "status": "CRIMINAL", "initially_revealed": False,
             "clue": {"id": "C_D3", "type": "MAJORITY", "params": {"status": Status.INNOCENT}, "region": ("col", "D"), "description": "Cột D: đa số là Innocent."}},
            {"coord": "E3", "character": {"name": "Oanh", "profession": "Clerk"}, "status": "INNOCENT", "initially_revealed": False,
             "clue": {"id": "C_E3", "type": "AT_MOST", "params": {"status": Status.CRIMINAL, "k": 4}, "region": ("row", 3), "description": "Hàng 3 có tối đa 4 Criminal."}},
            {"coord": "A4", "character": {"name": "Phương", "profession": "Farmer"}, "status": "CRIMINAL", "initially_revealed": False,
             "clue": {"id": "C_A4", "type": "SAME", "params": {}, "region": ("cells", ["E4", "B3"]), "description": "Tuấn và Linh có cùng trạng thái."}},
            {"coord": "B4", "character": {"name": "Quân", "profession": "Doctor"}, "status": "CRIMINAL", "initially_revealed": False,
             "clue": {"id": "C_B4", "type": "EXACTLY", "params": {"status": Status.CRIMINAL, "k": 1}, "region": ("col", "C"), "description": "Cột C có đúng 1 Criminal."}},
            {"coord": "C4", "character": {"name": "Rạng", "profession": "Guard"}, "status": "INNOCENT", "initially_revealed": False,
             "clue": {"id": "C_C4", "type": "EXACTLY", "params": {"status": Status.CRIMINAL, "k": 3}, "region": ("row", 4), "description": "Hàng 4 có đúng 3 Criminal."}},
            {"coord": "D4", "character": {"name": "Sơn", "profession": "Doctor"}, "status": "INNOCENT", "initially_revealed": True,
             "clue": {"id": "C_D4", "type": "SAME", "params": {}, "region": ("cells", ["D4", "C4"]), "description": "Sơn và Rạng có cùng trạng thái."}},
            {"coord": "E4", "character": {"name": "Tuấn", "profession": "Lawyer"}, "status": "CRIMINAL", "initially_revealed": False,
             "clue": {"id": "C_E4", "type": "EXACTLY", "params": {"status": Status.CRIMINAL, "k": 1}, "region": ("col", "A"), "description": "Cột A có đúng 1 Criminal."}},
            {"coord": "A5", "character": {"name": "Uyên", "profession": "Astronaut"}, "status": "INNOCENT", "initially_revealed": False,
             "clue": {"id": "C_A5", "type": "EXACTLY", "params": {"status": Status.CRIMINAL, "k": 1}, "region": ("row", 1), "description": "Hàng 1 có đúng 1 Criminal."}},
            {"coord": "B5", "character": {"name": "Việt", "profession": "Lawyer"}, "status": "INNOCENT", "initially_revealed": False,
             "clue": {"id": "C_B5", "type": "EXACTLY", "params": {"status": Status.CRIMINAL, "k": 1}, "region": ("row", 5), "description": "Hàng 5 có đúng 1 Criminal."}},
            {"coord": "C5", "character": {"name": "Win", "profession": "Detective"}, "status": "INNOCENT", "initially_revealed": False,
             "clue": {"id": "C_C5", "type": "SAME", "params": {}, "region": ("cells", ["A2", "E3"]), "description": "Phi và Oanh có cùng trạng thái."}},
            {"coord": "D5", "character": {"name": "Xuân", "profession": "Guard"}, "status": "INNOCENT", "initially_revealed": False,
             "clue": {"id": "C_D5", "type": "EXACTLY", "params": {"status": Status.CRIMINAL, "k": 2}, "region": ("row", 2), "description": "Hàng 2 có đúng 2 Criminal."}},
            {"coord": "E5", "character": {"name": "Yến", "profession": "Cook"}, "status": "CRIMINAL", "initially_revealed": False,
             "clue": {"id": "C_E5", "type": "AT_MOST", "params": {"status": Status.CRIMINAL, "k": 4}, "region": ("row", 4), "description": "Hàng 4 có tối đa 4 Criminal."}},
        ]
    }


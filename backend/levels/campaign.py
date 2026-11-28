"""Campaign levels (10-30) in the style of the original Griductive."""
from backend.components.components import Status

def get_level_10_3x3() -> dict:
    return {
        "id": "level_10_3x3",
        "name": "Vụ án 10: Chiếc đồng hồ chạy nhanh",
        "name_en": "Case 10: The Fast Clock",
        "size": 3,
        "difficulty": "Easy",
        "description": "9 nghi phạm, chỉ 1 thẻ mở sẵn; manh mối viết theo kiểu game gốc, mỗi bước thường chỉ cần 1 manh mối.",
        "description_en": "9 suspects, one face-up card; clues in the original game's wording, most steps need a single clue.",
        "cells": [
            {"coord": "A1", "character": {"name": "An", "profession": "Khách quen"}, "status": Status.INNOCENT, "initially_revealed": False, "clue": {"id": "C_A1", "type": "FLAVOR", "params": {}, "region": None, "description": "Chiếc đồng hồ chạy nhanh bảy phút. Tôi bảo nó chỉ đang sốt ruột hộ chúng tôi."}},
            {"coord": "B1", "character": {"name": "Bình", "profession": "Bán dây"}, "status": Status.CRIMINAL, "initially_revealed": False, "clue": {"id": "C_B1", "type": "COMPARE", "params": {"status": Status.INNOCENT, "op": "more"}, "region": ("cells", ["C3", "C2"]), "description": "Im có nhiều Innocent hàng xóm hơn Phi."}},
            {"coord": "C1", "character": {"name": "Chi", "profession": "Bán dây"}, "status": Status.CRIMINAL, "initially_revealed": False, "clue": {"id": "C_C1", "type": "FLAVOR", "params": {}, "region": None, "description": "Cái đồng hồ treo tường đã chỉ đúng giờ một lần. Tôi chụp ảnh lưu niệm."}},
            {"coord": "A2", "character": {"name": "Dũng", "profession": "Thợ đồng hồ"}, "status": Status.CRIMINAL, "initially_revealed": False, "clue": {"id": "C_A2", "type": "FLAVOR", "params": {}, "region": None, "description": "Tôi khắc tên lên mặt kính. Kim giờ lập tức che mất chữ cái đầu."}},
            {"coord": "B2", "character": {"name": "Én", "profession": "Thợ khắc"}, "status": Status.INNOCENT, "initially_revealed": False, "clue": {"id": "C_B2", "type": "COMPARE", "params": {"status": Status.INNOCENT, "op": "equal", "group_regions": [("col", "A"), ("col", "B")]}, "region": None, "description": "Cột A và cột B có số Innocent bằng nhau."}},
            {"coord": "C2", "character": {"name": "Phi", "profession": "Thợ đồng hồ"}, "status": Status.INNOCENT, "initially_revealed": False, "clue": {"id": "C_C2", "type": "COUNT_WHERE", "params": {"status": Status.CRIMINAL, "k": 2, "m": 1, "member_regions": [("col", "A"), ("col", "B"), ("col", "C")]}, "region": None, "description": "Chỉ có một cột có đúng 2 Criminal."}},
            {"coord": "A3", "character": {"name": "Giang", "profession": "Khách quen"}, "status": Status.INNOCENT, "initially_revealed": False, "clue": {"id": "C_A3", "type": "FLAVOR", "params": {}, "region": None, "description": "Ai hỏi mấy giờ tôi cũng trả lời 'tầm đó'. Khách hàng thấy rất hợp lý."}},
            {"coord": "B3", "character": {"name": "Huy", "profession": "Thợ khắc"}, "status": Status.INNOCENT, "initially_revealed": True, "clue": {"id": "C_B3", "type": "COMPOUND", "params": {"parts": [{"type": "FACT", "params": {"status": Status.INNOCENT}, "region": ("cells", ["B2"])}, {"type": "EXACTLY", "params": {"status": Status.INNOCENT, "k": 4}, "region": ("neighbors", "A2")}]}, "region": None, "description": "Én là một trong 4 Innocent hàng xóm của Dũng."}},
            {"coord": "C3", "character": {"name": "Im", "profession": "Khách quen"}, "status": Status.CRIMINAL, "initially_revealed": False, "clue": {"id": "C_C3", "type": "FLAVOR", "params": {}, "region": None, "description": "Tôi lên dây cót cho nó ba lần. Nó cảm ơn bằng cách nhanh thêm một phút."}},
        ]
    }


def get_level_11_4x4() -> dict:
    return {
        "id": "level_11_4x4",
        "name": "Vụ án 11: Cuộn phim chạy ngược",
        "name_en": "Case 11: The Backwards Reel",
        "size": 4,
        "difficulty": "Easy",
        "description": "16 nghi phạm, chỉ 1 thẻ mở sẵn; manh mối viết theo kiểu game gốc, mỗi bước thường chỉ cần 1 manh mối.",
        "description_en": "16 suspects, one face-up card; clues in the original game's wording, most steps need a single clue.",
        "cells": [
            {"coord": "A1", "character": {"name": "An", "profession": "Chiếu phim"}, "status": Status.INNOCENT, "initially_revealed": False, "clue": {"id": "C_A1", "type": "FLAVOR", "params": {}, "region": None, "description": "Tôi đóng vai người đi bộ trong cảnh cuối. Cảnh đó hóa ra là cảnh đầu."}},
            {"coord": "B1", "character": {"name": "Bình", "profession": "Bán bắp"}, "status": Status.CRIMINAL, "initially_revealed": True, "clue": {"id": "C_B1", "type": "COMPOUND", "params": {"parts": [{"type": "FACT", "params": {"status": Status.CRIMINAL}, "region": ("cells", ["D3"])}, {"type": "EXACTLY", "params": {"status": Status.CRIMINAL, "k": 4}, "region": ("edges", None)}]}, "region": None, "description": "Linh là một trong 4 Criminal ở rìa."}},
            {"coord": "C1", "character": {"name": "Chi", "profession": "Bán bắp"}, "status": Status.INNOCENT, "initially_revealed": False, "clue": {"id": "C_C1", "type": "FLAVOR", "params": {}, "region": None, "description": "Tôi quét rạp xong rồi phim mới bắt đầu. Hóa ra phim cũng chạy ngược theo giờ giấc."}},
            {"coord": "D1", "character": {"name": "Dũng", "profession": "Diễn viên"}, "status": Status.INNOCENT, "initially_revealed": False, "clue": {"id": "C_D1", "type": "COMPARE", "params": {"status": Status.CRIMINAL, "op": "more"}, "region": ("cells", ["C1", "A1"]), "description": "Chi có nhiều Criminal hàng xóm hơn An."}},
            {"coord": "A2", "character": {"name": "Én", "profession": "Dọn rạp"}, "status": Status.INNOCENT, "initially_revealed": False, "clue": {"id": "C_A2", "type": "FLAVOR", "params": {}, "region": None, "description": "Cuộn phim chạy ngược từ đầu buổi. Khán giả cứ tưởng đó là kết cấu nghệ thuật."}},
            {"coord": "B2", "character": {"name": "Phi", "profession": "Dọn rạp"}, "status": Status.CRIMINAL, "initially_revealed": False, "clue": {"id": "C_B2", "type": "FLAVOR", "params": {}, "region": None, "description": "Tôi tra cuộn phim vào máy hết ba mươi lần. Lần nào máy cũng nói 'tôi hiểu rồi'."}},
            {"coord": "C2", "character": {"name": "Giang", "profession": "Bán bắp"}, "status": Status.INNOCENT, "initially_revealed": False, "clue": {"id": "C_C2", "type": "FLAVOR", "params": {}, "region": None, "description": "Trên màn hình, nhân vật chính đi lùi vào hoàng hôn. Tôi thấy vậy là hợp lý."}},
            {"coord": "D2", "character": {"name": "Huy", "profession": "Bán bắp"}, "status": Status.CRIMINAL, "initially_revealed": False, "clue": {"id": "C_D2", "type": "FLAVOR", "params": {}, "region": None, "description": "Tiếng quạt trần át cả lời thoại. Có lẽ nó cũng muốn có vai diễn."}},
            {"coord": "A3", "character": {"name": "Im", "profession": "Bán bắp"}, "status": Status.INNOCENT, "initially_revealed": False, "clue": {"id": "C_A3", "type": "EXACTLY", "params": {"status": Status.CRIMINAL, "k": 1}, "region": ("intersect", [("neighbors", "B2"), ("neighbors", "A4")]), "description": "Phi và Mai có 1 Criminal hàng xóm chung."}},
            {"coord": "B3", "character": {"name": "Jin", "profession": "Soát vé"}, "status": Status.CRIMINAL, "initially_revealed": False, "clue": {"id": "C_B3", "type": "FLAVOR", "params": {}, "region": None, "description": "Tôi bán bắp cho cả rạp. Bắp nổ giòn hơn cả cốt truyện."}},
            {"coord": "C3", "character": {"name": "Khoa", "profession": "Chiếu phim"}, "status": Status.INNOCENT, "initially_revealed": False, "clue": {"id": "C_C3", "type": "FLAVOR", "params": {}, "region": None, "description": "Khán giả vỗ tay lúc phim hết, nhưng đó là lúc phim bắt đầu. Tôi chưa dám nói gì."}},
            {"coord": "D3", "character": {"name": "Linh", "profession": "Bán bắp"}, "status": Status.CRIMINAL, "initially_revealed": False, "clue": {"id": "C_D3", "type": "COMPOUND", "params": {"parts": [{"type": "FACT", "params": {"status": Status.CRIMINAL}, "region": ("cells", ["C4"])}, {"type": "EXACTLY", "params": {"status": Status.CRIMINAL, "k": 2}, "region": ("neighbors", "D3")}]}, "region": None, "description": "Oanh là một trong 2 Criminal hàng xóm của tôi."}},
            {"coord": "A4", "character": {"name": "Mai", "profession": "Bán bắp"}, "status": Status.INNOCENT, "initially_revealed": False, "clue": {"id": "C_A4", "type": "FLAVOR", "params": {}, "region": None, "description": "Tôi soát vé hai lần mà vẫn không hiểu ai ngồi ghế nào. Ghế cũng không hiểu."}},
            {"coord": "B4", "character": {"name": "Nam", "profession": "Bán bắp"}, "status": Status.INNOCENT, "initially_revealed": False, "clue": {"id": "C_B4", "type": "EXACTLY", "params": {"status": Status.INNOCENT, "k": 1}, "region": ("col", "B"), "description": "Có đúng 1 Innocent ở cột B."}},
            {"coord": "C4", "character": {"name": "Oanh", "profession": "Bán bắp"}, "status": Status.CRIMINAL, "initially_revealed": False, "clue": {"id": "C_C4", "type": "EXACTLY", "params": {"status": Status.CRIMINAL, "k": 1}, "region": ("row", 1), "description": "Có đúng 1 Criminal ở hàng 1."}},
            {"coord": "D4", "character": {"name": "Phương", "profession": "Dọn rạp"}, "status": Status.INNOCENT, "initially_revealed": False, "clue": {"id": "C_D4", "type": "EXACTLY", "params": {"status": Status.CRIMINAL, "k": 1}, "region": ("col", "C"), "description": "Có đúng 1 Criminal ở cột C."}},
        ]
    }


def get_level_12_5x5() -> dict:
    return {
        "id": "level_12_5x5",
        "name": "Vụ án 12: Chiếc đèn lồng bay mất",
        "name_en": "Case 12: The Escaped Lantern",
        "size": 5,
        "difficulty": "Easy",
        "description": "25 nghi phạm, chỉ 1 thẻ mở sẵn; manh mối viết theo kiểu game gốc, mỗi bước thường chỉ cần 1 manh mối.",
        "description_en": "25 suspects, one face-up card; clues in the original game's wording, most steps need a single clue.",
        "cells": [
            {"coord": "A1", "character": {"name": "An", "profession": "Bảo vệ"}, "status": Status.CRIMINAL, "initially_revealed": False, "clue": {"id": "C_A1", "type": "FLAVOR", "params": {}, "region": None, "description": "Tôi thắp sáng hai trăm cái đèn. Chỉ một cái quyết định đi xa hơn các cái còn lại."}},
            {"coord": "B1", "character": {"name": "Bình", "profession": "Làm đèn"}, "status": Status.INNOCENT, "initially_revealed": False, "clue": {"id": "C_B1", "type": "FLAVOR", "params": {}, "region": None, "description": "Tôi làm cái đèn đó mất ba tuần. Nó rời đi chỉ trong ba giây."}},
            {"coord": "C1", "character": {"name": "Chi", "profession": "Làm đèn"}, "status": Status.INNOCENT, "initially_revealed": False, "clue": {"id": "C_C1", "type": "FLAVOR", "params": {}, "region": None, "description": "Ban tổ chức dán thông báo: 'đèn bay là hợp lệ'. Thông báo dán lệch nhưng rất chân thành."}},
            {"coord": "D1", "character": {"name": "Dũng", "profession": "Bảo vệ"}, "status": Status.CRIMINAL, "initially_revealed": False, "clue": {"id": "C_D1", "type": "FLAVOR", "params": {}, "region": None, "description": "Có người đề nghị treo cái đèn khác thế vào. Cả sân đồng thanh bảo là không thể thay thế."}},
            {"coord": "E1", "character": {"name": "Én", "profession": "Dọn dẹp"}, "status": Status.INNOCENT, "initially_revealed": False, "clue": {"id": "C_E1", "type": "COMPOUND", "params": {"parts": [{"type": "FACT", "params": {"status": Status.CRIMINAL}, "region": ("cells", ["A2"])}, {"type": "EXACTLY", "params": {"status": Status.CRIMINAL, "k": 10}, "region": ("edges", None)}]}, "region": None, "description": "Phi là một trong 10 Criminal ở rìa."}},
            {"coord": "A2", "character": {"name": "Phi", "profession": "Thắp đèn"}, "status": Status.CRIMINAL, "initially_revealed": False, "clue": {"id": "C_A2", "type": "FLAVOR", "params": {}, "region": None, "description": "Chiếc đèn lồng lớn nhất lễ hội tự bay lên lúc chín giờ. Tôi ngờ nó chán đứng yên."}},
            {"coord": "B2", "character": {"name": "Giang", "profession": "Làm đèn"}, "status": Status.INNOCENT, "initially_revealed": False, "clue": {"id": "C_B2", "type": "FLAVOR", "params": {}, "region": None, "description": "Tôi hỏi bác bảo vệ cái đèn đi đâu. Bác chỉ về phía có mây."}},
            {"coord": "C2", "character": {"name": "Huy", "profession": "Bảo vệ"}, "status": Status.CRIMINAL, "initially_revealed": False, "clue": {"id": "C_C2", "type": "FLAVOR", "params": {}, "region": None, "description": "Ánh sáng của nó nhỏ dần rồi lẫn vào mấy vì sao. Tôi bắt đầu thấy hãnh diện."}},
            {"coord": "D2", "character": {"name": "Im", "profession": "Thắp đèn"}, "status": Status.INNOCENT, "initially_revealed": False, "clue": {"id": "C_D2", "type": "CONNECTED", "params": {"status": Status.INNOCENT, "k": 2}, "region": ("above", "B5"), "description": "Cả hai Innocent phía trên Việt đứng liền kề nhau."}},
            {"coord": "E2", "character": {"name": "Jin", "profession": "Làm đèn"}, "status": Status.CRIMINAL, "initially_revealed": False, "clue": {"id": "C_E2", "type": "COMPOUND", "params": {"parts": [{"type": "FACT", "params": {"status": Status.CRIMINAL}, "region": ("cells", ["C2"])}, {"type": "EXACTLY", "params": {"status": Status.CRIMINAL, "k": 5}, "region": ("neighbors", "B2")}]}, "region": None, "description": "Huy là một trong 5 Criminal hàng xóm của Giang."}},
            {"coord": "A3", "character": {"name": "Khoa", "profession": "Bán vé"}, "status": Status.CRIMINAL, "initially_revealed": False, "clue": {"id": "C_A3", "type": "FLAVOR", "params": {}, "region": None, "description": "Bọn trẻ chỉ tay lên trời và hô to. Cái đèn quay lại nhìn rồi tiếp tục bay."}},
            {"coord": "B3", "character": {"name": "Linh", "profession": "Thắp đèn"}, "status": Status.CRIMINAL, "initially_revealed": False, "clue": {"id": "C_B3", "type": "COMPARE", "params": {"status": Status.CRIMINAL, "op": "more"}, "region": ("cells", ["D3", "D1"]), "description": "Nam có nhiều Criminal hàng xóm hơn Dũng."}},
            {"coord": "C3", "character": {"name": "Mai", "profession": "Bán vé"}, "status": Status.INNOCENT, "initially_revealed": False, "clue": {"id": "C_C3", "type": "EXACTLY", "params": {"status": Status.INNOCENT, "k": 3}, "region": ("right", "A4"), "description": "Có đúng 3 Innocent ở bên phải Phương."}},
            {"coord": "D3", "character": {"name": "Nam", "profession": "Bán vé"}, "status": Status.INNOCENT, "initially_revealed": False, "clue": {"id": "C_D3", "type": "EXACTLY", "params": {"status": Status.INNOCENT, "k": 3}, "region": ("col", "E"), "description": "Có đúng 3 Innocent ở cột E."}},
            {"coord": "E3", "character": {"name": "Oanh", "profession": "Thắp đèn"}, "status": Status.CRIMINAL, "initially_revealed": False, "clue": {"id": "C_E3", "type": "FLAVOR", "params": {}, "region": None, "description": "Tôi canh cổng suốt đêm mà không thấy đèn đi qua. Chắc nó có lối riêng."}},
            {"coord": "A4", "character": {"name": "Phương", "profession": "Thắp đèn"}, "status": Status.INNOCENT, "initially_revealed": False, "clue": {"id": "C_A4", "type": "EXACTLY", "params": {"status": Status.CRIMINAL, "k": 1}, "region": ("intersect", [("col", "C"), ("neighbors", "B4")]), "description": "Trong số hàng xóm của Quân ở cột C, chỉ có một người là Criminal."}},
            {"coord": "B4", "character": {"name": "Quân", "profession": "Làm đèn"}, "status": Status.CRIMINAL, "initially_revealed": False, "clue": {"id": "C_B4", "type": "FLAVOR", "params": {}, "region": None, "description": "Gió thổi hơi mạnh vào đúng chỗ treo đèn. Tôi gọi đó là sự trùng hợp có ý đồ."}},
            {"coord": "C4", "character": {"name": "Rạng", "profession": "Làm đèn"}, "status": Status.INNOCENT, "initially_revealed": False, "clue": {"id": "C_C4", "type": "COMPOUND", "params": {"parts": [{"type": "EXACTLY", "params": {"status": Status.INNOCENT, "k": 3}, "region": ("neighbors", "E2")}, {"type": "EXACTLY", "params": {"status": Status.INNOCENT, "k": 1}, "region": ("intersect", [("neighbors", "E2"), ("neighbors", "D4")])}]}, "region": None, "description": "Chỉ 1 trong 3 Innocent xung quanh Jin là hàng xóm của Sơn."}},
            {"coord": "D4", "character": {"name": "Sơn", "profession": "Bán vé"}, "status": Status.INNOCENT, "initially_revealed": False, "clue": {"id": "C_D4", "type": "FLAVOR", "params": {}, "region": None, "description": "Tôi quét sạch vụn giấy đỏ trên sân. Chúng vẫn còn nguyên hy vọng."}},
            {"coord": "E4", "character": {"name": "Tuấn", "profession": "Thắp đèn"}, "status": Status.INNOCENT, "initially_revealed": False, "clue": {"id": "C_E4", "type": "EXACTLY", "params": {"status": Status.CRIMINAL, "k": 4}, "region": ("left", "E5"), "description": "Có đúng 4 Criminal ở bên trái Yến."}},
            {"coord": "A5", "character": {"name": "Uyên", "profession": "Thắp đèn"}, "status": Status.CRIMINAL, "initially_revealed": False, "clue": {"id": "C_A5", "type": "FLAVOR", "params": {}, "region": None, "description": "Tôi bán vé vào cửa cho người xem đèn. Không ai xin hoàn tiền khi đèn bay đi."}},
            {"coord": "B5", "character": {"name": "Việt", "profession": "Thắp đèn"}, "status": Status.CRIMINAL, "initially_revealed": True, "clue": {"id": "C_B5", "type": "COMPOUND", "params": {"parts": [{"type": "FACT", "params": {"status": Status.INNOCENT}, "region": ("cells", ["A4"])}, {"type": "EXACTLY", "params": {"status": Status.INNOCENT, "k": 2}, "region": ("neighbors", "B5")}]}, "region": None, "description": "Phương là một trong 2 Innocent hàng xóm của tôi."}},
            {"coord": "C5", "character": {"name": "Win", "profession": "Thắp đèn"}, "status": Status.CRIMINAL, "initially_revealed": False, "clue": {"id": "C_C5", "type": "FLAVOR", "params": {}, "region": None, "description": "Cuối đêm tôi nhặt được sợi dây còn cột nút. Đầu bên kia đã biến mất rất khéo."}},
            {"coord": "D5", "character": {"name": "Xuân", "profession": "Bán vé"}, "status": Status.CRIMINAL, "initially_revealed": False, "clue": {"id": "C_D5", "type": "PARITY", "params": {"status": Status.CRIMINAL, "odd": True}, "region": ("intersect", [("edges", None), ("neighbors", "D5")]), "description": "Số Criminal ở rìa là hàng xóm của tôi là số lẻ."}},
            {"coord": "E5", "character": {"name": "Yến", "profession": "Bán vé"}, "status": Status.INNOCENT, "initially_revealed": False, "clue": {"id": "C_E5", "type": "EXACTLY", "params": {"status": Status.INNOCENT, "k": 2}, "region": ("row", 3), "description": "Có đúng 2 Innocent ở hàng 3."}},
        ]
    }


def get_level_13_3x3() -> dict:
    return {
        "id": "level_13_3x3",
        "name": "Vụ án 13: Hồ câu kén cá",
        "name_en": "Case 13: The Picky Fish Pond",
        "size": 3,
        "difficulty": "Medium",
        "description": "9 nghi phạm; manh mối so sánh, chẵn lẻ, hàng xóm chung, xen kẽ thẻ chuyện phiếm; thỉnh thoảng phải ghép 2 manh mối.",
        "description_en": "9 suspects; comparison, parity and shared-neighbor clues mixed with chatter cards; now and then two clues must be combined.",
        "cells": [
            {"coord": "A1", "character": {"name": "An", "profession": "Chủ hồ"}, "status": Status.CRIMINAL, "initially_revealed": False, "clue": {"id": "C_A1", "type": "FLAVOR", "params": {}, "region": None, "description": "Tôi bán giun từ sáng. Giun bán chạy hơn cả cá."}},
            {"coord": "B1", "character": {"name": "Bình", "profession": "Câu cá"}, "status": Status.INNOCENT, "initially_revealed": True, "clue": {"id": "C_B1", "type": "COMPOUND", "params": {"parts": [{"type": "FACT", "params": {"status": Status.CRIMINAL}, "region": ("cells", ["B2"])}, {"type": "EXACTLY", "params": {"status": Status.CRIMINAL, "k": 3}, "region": ("neighbors", "B1")}]}, "region": None, "description": "Én là một trong 3 Criminal hàng xóm của tôi."}},
            {"coord": "C1", "character": {"name": "Chi", "profession": "Câu cá"}, "status": Status.CRIMINAL, "initially_revealed": False, "clue": {"id": "C_C1", "type": "FLAVOR", "params": {}, "region": None, "description": "Chủ hồ bảo cá ở đây rất lịch sự. Chúng không cắn khi chưa được mời."}},
            {"coord": "A2", "character": {"name": "Dũng", "profession": "Chủ hồ"}, "status": Status.INNOCENT, "initially_revealed": False, "clue": {"id": "C_A2", "type": "FLAVOR", "params": {}, "region": None, "description": "Cần câu của tôi dài ba mét. Sự thất vọng thì dài hơn."}},
            {"coord": "B2", "character": {"name": "Én", "profession": "Câu cá"}, "status": Status.CRIMINAL, "initially_revealed": False, "clue": {"id": "C_B2", "type": "COMPOUND", "params": {"parts": [{"type": "EXACTLY", "params": {"status": Status.CRIMINAL, "k": 3}, "region": ("neighbors", "C2")}, {"type": "EXACTLY", "params": {"status": Status.CRIMINAL, "k": 1}, "region": ("intersect", [("neighbors", "C2"), ("neighbors", "B3")])}]}, "region": None, "description": "Chỉ 1 trong 3 Criminal xung quanh Phi là hàng xóm của Huy."}},
            {"coord": "C2", "character": {"name": "Phi", "profession": "Câu cá"}, "status": Status.INNOCENT, "initially_revealed": False, "clue": {"id": "C_C2", "type": "FLAVOR", "params": {}, "region": None, "description": "Con cá chép trong hồ từ chối mọi loại mồi. Tôi bắt đầu nghi nó biết đọc thực đơn."}},
            {"coord": "A3", "character": {"name": "Giang", "profession": "Câu cá"}, "status": Status.CRIMINAL, "initially_revealed": False, "clue": {"id": "C_A3", "type": "EXACTLY", "params": {"status": Status.INNOCENT, "k": 1}, "region": ("neighbors", "A2"), "description": "Dũng có đúng 1 Innocent hàng xóm."}},
            {"coord": "B3", "character": {"name": "Huy", "profession": "Câu cá"}, "status": Status.CRIMINAL, "initially_revealed": False, "clue": {"id": "C_B3", "type": "EXACTLY", "params": {"status": Status.INNOCENT, "k": 4}, "region": ("all", None), "description": "Có tổng cộng 4 Innocent."}},
            {"coord": "C3", "character": {"name": "Im", "profession": "Trọng tài"}, "status": Status.INNOCENT, "initially_revealed": False, "clue": {"id": "C_C3", "type": "FLAVOR", "params": {}, "region": None, "description": "Cuộc thi câu bắt đầu lúc sáu giờ. Con cá bắt đầu lúc nào chưa ai rõ."}},
        ]
    }


def get_level_14_3x3() -> dict:
    return {
        "id": "level_14_3x3",
        "name": "Vụ án 14: Chuyến xe buýt không đến",
        "name_en": "Case 14: The Bus That Never Came",
        "size": 3,
        "difficulty": "Medium",
        "description": "9 nghi phạm; manh mối so sánh, chẵn lẻ, hàng xóm chung, xen kẽ thẻ chuyện phiếm; thỉnh thoảng phải ghép 2 manh mối.",
        "description_en": "9 suspects; comparison, parity and shared-neighbor clues mixed with chatter cards; now and then two clues must be combined.",
        "cells": [
            {"coord": "A1", "character": {"name": "An", "profession": "Tài xế"}, "status": Status.CRIMINAL, "initially_revealed": False, "clue": {"id": "C_A1", "type": "FLAVOR", "params": {}, "region": None, "description": "Chuyến xe số 9 đáng lẽ đến lúc tám giờ. Tôi đã học thuộc biển báo trong lúc chờ."}},
            {"coord": "B1", "character": {"name": "Bình", "profession": "Bán báo"}, "status": Status.INNOCENT, "initially_revealed": False, "clue": {"id": "C_B1", "type": "COMPARE", "params": {"status": Status.CRIMINAL, "op": "equal"}, "region": ("cells", ["C2", "A1"]), "description": "Phi và An có số Criminal hàng xóm bằng nhau."}},
            {"coord": "C1", "character": {"name": "Chi", "profession": "Soát vé"}, "status": Status.INNOCENT, "initially_revealed": False, "clue": {"id": "C_C1", "type": "FLAVOR", "params": {}, "region": None, "description": "Có người nói xe bị lạc ở ngã tư. Tôi nghĩ chiếc xe chỉ đang tự tìm lại mình."}},
            {"coord": "A2", "character": {"name": "Dũng", "profession": "Người chờ"}, "status": Status.CRIMINAL, "initially_revealed": False, "clue": {"id": "C_A2", "type": "FLAVOR", "params": {}, "region": None, "description": "Trạm dừng có chiếc ghế dài bốn người ngồi, năm người đứng. Chúng tôi chia nhau sự kiên nhẫn."}},
            {"coord": "B2", "character": {"name": "Én", "profession": "Người chờ"}, "status": Status.CRIMINAL, "initially_revealed": False, "clue": {"id": "C_B2", "type": "COMPOUND", "params": {"parts": [{"type": "FACT", "params": {"status": Status.INNOCENT}, "region": ("cells", ["C2"])}, {"type": "EXACTLY", "params": {"status": Status.INNOCENT, "k": 1}, "region": ("neighbors", "B3")}]}, "region": None, "description": "Phi là một trong 1 Innocent hàng xóm của Huy."}},
            {"coord": "C2", "character": {"name": "Phi", "profession": "Tài xế"}, "status": Status.INNOCENT, "initially_revealed": False, "clue": {"id": "C_C2", "type": "FLAVOR", "params": {}, "region": None, "description": "Tôi bán tờ báo hôm qua cho người đang chờ xe hôm nay. Cả hai bên đều hài lòng."}},
            {"coord": "A3", "character": {"name": "Giang", "profession": "Người chờ"}, "status": Status.CRIMINAL, "initially_revealed": False, "clue": {"id": "C_A3", "type": "EXACTLY", "params": {"status": Status.CRIMINAL, "k": 5}, "region": ("all", None), "description": "Có tổng cộng 5 Criminal."}},
            {"coord": "B3", "character": {"name": "Huy", "profession": "Bán báo"}, "status": Status.INNOCENT, "initially_revealed": False, "clue": {"id": "C_B3", "type": "FLAVOR", "params": {}, "region": None, "description": "Tôi đã đếm xong số gạch lát vỉa hè. Con số là bí mật giữa tôi và vỉa hè."}},
            {"coord": "C3", "character": {"name": "Im", "profession": "Bán báo"}, "status": Status.CRIMINAL, "initially_revealed": True, "clue": {"id": "C_C3", "type": "COMPOUND", "params": {"parts": [{"type": "FACT", "params": {"status": Status.CRIMINAL}, "region": ("cells", ["B2"])}, {"type": "EXACTLY", "params": {"status": Status.CRIMINAL, "k": 3}, "region": ("neighbors", "B1")}]}, "region": None, "description": "Én là một trong 3 Criminal hàng xóm của Bình."}},
        ]
    }


def get_level_15_4x4() -> dict:
    return {
        "id": "level_15_4x4",
        "name": "Vụ án 15: Cuốn sách mượn bốn mươi năm",
        "name_en": "Case 15: The Overdue Book",
        "size": 4,
        "difficulty": "Medium",
        "description": "16 nghi phạm; manh mối so sánh, chẵn lẻ, hàng xóm chung, xen kẽ thẻ chuyện phiếm; thỉnh thoảng phải ghép 2 manh mối.",
        "description_en": "16 suspects; comparison, parity and shared-neighbor clues mixed with chatter cards; now and then two clues must be combined.",
        "cells": [
            {"coord": "A1", "character": {"name": "An", "profession": "Soạn mục"}, "status": Status.CRIMINAL, "initially_revealed": False, "clue": {"id": "C_A1", "type": "EXACTLY", "params": {"status": Status.CRIMINAL, "k": 1}, "region": ("intersect", [("neighbors", "C2"), ("neighbors", "A1")]), "description": "Giang và An có 1 Criminal hàng xóm chung."}},
            {"coord": "B1", "character": {"name": "Bình", "profession": "Bán sách"}, "status": Status.CRIMINAL, "initially_revealed": False, "clue": {"id": "C_B1", "type": "FLAVOR", "params": {}, "region": None, "description": "Tôi đóng gáy cuốn sách này lần thứ ba. Nó vẫn còn nhớ lần trước."}},
            {"coord": "C1", "character": {"name": "Chi", "profession": "Soạn mục"}, "status": Status.INNOCENT, "initially_revealed": False, "clue": {"id": "C_C1", "type": "FLAVOR", "params": {}, "region": None, "description": "Tôi dịch trang cuối ra ba thứ tiếng. Kết thúc vẫn buồn như nhau."}},
            {"coord": "D1", "character": {"name": "Dũng", "profession": "Thủ thư"}, "status": Status.INNOCENT, "initially_revealed": False, "clue": {"id": "C_D1", "type": "EXACTLY", "params": {"status": Status.INNOCENT, "k": 3}, "region": ("col", "D"), "description": "Có đúng 3 Innocent ở cột D."}},
            {"coord": "A2", "character": {"name": "Én", "profession": "Soạn mục"}, "status": Status.CRIMINAL, "initially_revealed": False, "clue": {"id": "C_A2", "type": "FLAVOR", "params": {}, "region": None, "description": "Chủ nhân cũ nói đã đọc đến trang chín mươi. Ba mươi chín năm còn lại dành cho suy ngẫm."}},
            {"coord": "B2", "character": {"name": "Phi", "profession": "Dịch giả"}, "status": Status.INNOCENT, "initially_revealed": False, "clue": {"id": "C_B2", "type": "FLAVOR", "params": {}, "region": None, "description": "Người trả sách xin lỗi rất lịch sự. Tôi xin lỗi lại vì phải đóng dấu."}},
            {"coord": "C2", "character": {"name": "Giang", "profession": "Soạn mục"}, "status": Status.CRIMINAL, "initially_revealed": False, "clue": {"id": "C_C2", "type": "FLAVOR", "params": {}, "region": None, "description": "Mùi giấy cũ lấp đầy cả phòng. Tôi coi đó là một dạng tiền gửi."}},
            {"coord": "D2", "character": {"name": "Huy", "profession": "Bán sách"}, "status": Status.INNOCENT, "initially_revealed": False, "clue": {"id": "C_D2", "type": "FLAVOR", "params": {}, "region": None, "description": "Cuốn sách được trả lại sau bốn mươi năm. Tiền phạt đã vượt cả giá nhà."}},
            {"coord": "A3", "character": {"name": "Im", "profession": "Dịch giả"}, "status": Status.INNOCENT, "initially_revealed": False, "clue": {"id": "C_A3", "type": "FLAVOR", "params": {}, "region": None, "description": "Cuốn sách kẹp một cánh hoa khô và một vé tàu cũ. Tôi để nguyên chúng ở đó."}},
            {"coord": "B3", "character": {"name": "Jin", "profession": "Soạn mục"}, "status": Status.CRIMINAL, "initially_revealed": False, "clue": {"id": "C_B3", "type": "EXACTLY", "params": {"status": Status.CRIMINAL, "k": 4}, "region": ("neighbors", "C4"), "description": "Oanh có đúng 4 Criminal hàng xóm."}},
            {"coord": "C3", "character": {"name": "Khoa", "profession": "Bán sách"}, "status": Status.CRIMINAL, "initially_revealed": False, "clue": {"id": "C_C3", "type": "COMPOUND", "params": {"parts": [{"type": "FACT", "params": {"status": Status.CRIMINAL}, "region": ("cells", ["C2"])}, {"type": "EXACTLY", "params": {"status": Status.CRIMINAL, "k": 3}, "region": ("neighbors", "D2")}]}, "region": None, "description": "Giang là một trong 3 Criminal hàng xóm của Huy."}},
            {"coord": "D3", "character": {"name": "Linh", "profession": "Bán sách"}, "status": Status.CRIMINAL, "initially_revealed": True, "clue": {"id": "C_D3", "type": "COMPOUND", "params": {"parts": [{"type": "FACT", "params": {"status": Status.CRIMINAL}, "region": ("cells", ["C3"])}, {"type": "EXACTLY", "params": {"status": Status.CRIMINAL, "k": 6}, "region": ("neighbors", "B3")}]}, "region": None, "description": "Khoa là một trong 6 Criminal hàng xóm của Jin."}},
            {"coord": "A4", "character": {"name": "Mai", "profession": "Thủ thư"}, "status": Status.CRIMINAL, "initially_revealed": False, "clue": {"id": "C_A4", "type": "FLAVOR", "params": {}, "region": None, "description": "Tôi soạn lại thẻ mục cho cuốn đó. Nó tự nhảy sang ngăn 'đã đọc xong'."}},
            {"coord": "B4", "character": {"name": "Nam", "profession": "Đóng sách"}, "status": Status.CRIMINAL, "initially_revealed": False, "clue": {"id": "C_B4", "type": "EXACTLY", "params": {"status": Status.INNOCENT, "k": 1}, "region": ("row", 3), "description": "Có đúng 1 Innocent ở hàng 3."}},
            {"coord": "C4", "character": {"name": "Oanh", "profession": "Bán sách"}, "status": Status.CRIMINAL, "initially_revealed": False, "clue": {"id": "C_C4", "type": "FLAVOR", "params": {}, "region": None, "description": "Tôi bán được hai cuốn sách và một lời khuyên. Lời khuyên bán chạy hơn."}},
            {"coord": "D4", "character": {"name": "Phương", "profession": "Thủ thư"}, "status": Status.INNOCENT, "initially_revealed": False, "clue": {"id": "C_D4", "type": "EXACTLY", "params": {"status": Status.CRIMINAL, "k": 10}, "region": ("all", None), "description": "Có tổng cộng 10 Criminal."}},
        ]
    }


def get_level_16_4x4() -> dict:
    return {
        "id": "level_16_4x4",
        "name": "Vụ án 16: Cánh diều mắc cây",
        "name_en": "Case 16: The Kite in the Tree",
        "size": 4,
        "difficulty": "Medium",
        "description": "16 nghi phạm; manh mối so sánh, chẵn lẻ, hàng xóm chung, xen kẽ thẻ chuyện phiếm; thỉnh thoảng phải ghép 2 manh mối.",
        "description_en": "16 suspects; comparison, parity and shared-neighbor clues mixed with chatter cards; now and then two clues must be combined.",
        "cells": [
            {"coord": "A1", "character": {"name": "An", "profession": "Chụp ảnh"}, "status": Status.INNOCENT, "initially_revealed": False, "clue": {"id": "C_A1", "type": "EXACTLY", "params": {"status": Status.CRIMINAL, "k": 3}, "region": ("neighbors", "C1"), "description": "Chi có đúng 3 Criminal hàng xóm."}},
            {"coord": "B1", "character": {"name": "Bình", "profession": "Leo trèo"}, "status": Status.CRIMINAL, "initially_revealed": False, "clue": {"id": "C_B1", "type": "FLAVOR", "params": {}, "region": None, "description": "Gió đã đổi chiều ba lần. Cánh diều vẫn trung thành với cành cây."}},
            {"coord": "C1", "character": {"name": "Chi", "profession": "Chụp ảnh"}, "status": Status.CRIMINAL, "initially_revealed": False, "clue": {"id": "C_C1", "type": "EXACTLY", "params": {"status": Status.INNOCENT, "k": 6}, "region": ("all", None), "description": "Có tổng cộng 6 Innocent."}},
            {"coord": "D1", "character": {"name": "Dũng", "profession": "Trọng tài"}, "status": Status.INNOCENT, "initially_revealed": False, "clue": {"id": "C_D1", "type": "FLAVOR", "params": {}, "region": None, "description": "Trọng tài hỏi diều mắc cây có tính điểm không. Quy định chưa nói đến cây đa."}},
            {"coord": "A2", "character": {"name": "Én", "profession": "Làm diều"}, "status": Status.CRIMINAL, "initially_revealed": True, "clue": {"id": "C_A2", "type": "COMPOUND", "params": {"parts": [{"type": "FACT", "params": {"status": Status.CRIMINAL}, "region": ("cells", ["C1"])}, {"type": "EXACTLY", "params": {"status": Status.CRIMINAL, "k": 6}, "region": ("edges", None)}]}, "region": None, "description": "Chi là một trong 6 Criminal ở rìa."}},
            {"coord": "B2", "character": {"name": "Phi", "profession": "Chụp ảnh"}, "status": Status.CRIMINAL, "initially_revealed": False, "clue": {"id": "C_B2", "type": "FLAVOR", "params": {}, "region": None, "description": "Tôi bán kẹo kéo cho đám đông đứng ngửa cổ. Doanh thu tăng, cổ họ mỏi hơn."}},
            {"coord": "C2", "character": {"name": "Giang", "profession": "Làm diều"}, "status": Status.CRIMINAL, "initially_revealed": False, "clue": {"id": "C_C2", "type": "FLAVOR", "params": {}, "region": None, "description": "Cánh diều của đội đỏ mắc trên ngọn cây đa. Tôi bảo nó chỉ đang nghỉ trưa."}},
            {"coord": "D2", "character": {"name": "Huy", "profession": "Chụp ảnh"}, "status": Status.INNOCENT, "initially_revealed": False, "clue": {"id": "C_D2", "type": "FLAVOR", "params": {}, "region": None, "description": "Tôi chụp cánh diều từ mười góc khác nhau. Góc nào nó cũng nhìn khá bình thản."}},
            {"coord": "A3", "character": {"name": "Im", "profession": "Bán kẹo"}, "status": Status.CRIMINAL, "initially_revealed": False, "clue": {"id": "C_A3", "type": "COMPOUND", "params": {"parts": [{"type": "FACT", "params": {"status": Status.INNOCENT}, "region": ("cells", ["A1"])}, {"type": "EXACTLY", "params": {"status": Status.INNOCENT, "k": 1}, "region": ("neighbors", "B2")}]}, "region": None, "description": "An là một trong 1 Innocent hàng xóm của Phi."}},
            {"coord": "B3", "character": {"name": "Jin", "profession": "Bán kẹo"}, "status": Status.CRIMINAL, "initially_revealed": False, "clue": {"id": "C_B3", "type": "FLAVOR", "params": {}, "region": None, "description": "Sợi dây diều vắt qua cành như một lời hẹn. Tôi chưa dám giật."}},
            {"coord": "C3", "character": {"name": "Khoa", "profession": "Trọng tài"}, "status": Status.CRIMINAL, "initially_revealed": False, "clue": {"id": "C_C3", "type": "EXACTLY", "params": {"status": Status.INNOCENT, "k": 3}, "region": ("neighbors", "D3"), "description": "Linh có đúng 3 Innocent hàng xóm."}},
            {"coord": "D3", "character": {"name": "Linh", "profession": "Leo trèo"}, "status": Status.CRIMINAL, "initially_revealed": False, "clue": {"id": "C_D3", "type": "EXACTLY", "params": {"status": Status.CRIMINAL, "k": 3}, "region": ("neighbors", "A4"), "description": "Mai có đúng 3 Criminal hàng xóm."}},
            {"coord": "A4", "character": {"name": "Mai", "profession": "Leo trèo"}, "status": Status.INNOCENT, "initially_revealed": False, "clue": {"id": "C_A4", "type": "FLAVOR", "params": {}, "region": None, "description": "Tôi đã leo lên cây ba lần. Lần nào diều cũng cao hơn tôi một chút."}},
            {"coord": "B4", "character": {"name": "Nam", "profession": "Làm diều"}, "status": Status.CRIMINAL, "initially_revealed": False, "clue": {"id": "C_B4", "type": "FLAVOR", "params": {}, "region": None, "description": "Có đứa nhỏ khóc đòi lại diều. Tôi mua kẹo cho nó và nói chuyện với cây."}},
            {"coord": "C4", "character": {"name": "Oanh", "profession": "Chụp ảnh"}, "status": Status.INNOCENT, "initially_revealed": False, "clue": {"id": "C_C4", "type": "FLAVOR", "params": {}, "region": None, "description": "Tôi làm diều bằng giấy và nhiều hy vọng. Cây đa lấy cả hai."}},
            {"coord": "D4", "character": {"name": "Phương", "profession": "Chụp ảnh"}, "status": Status.INNOCENT, "initially_revealed": False, "clue": {"id": "C_D4", "type": "EXACTLY", "params": {"status": Status.INNOCENT, "k": 3}, "region": ("neighbors", "C3"), "description": "Khoa có đúng 3 Innocent hàng xóm."}},
        ]
    }


def get_level_17_5x5() -> dict:
    return {
        "id": "level_17_5x5",
        "name": "Vụ án 17: Nồi bánh chưng khổng lồ",
        "name_en": "Case 17: The Giant Chung Cake",
        "size": 5,
        "difficulty": "Medium",
        "description": "25 nghi phạm; manh mối so sánh, chẵn lẻ, hàng xóm chung, xen kẽ thẻ chuyện phiếm; thỉnh thoảng phải ghép 2 manh mối.",
        "description_en": "25 suspects; comparison, parity and shared-neighbor clues mixed with chatter cards; now and then two clues must be combined.",
        "cells": [
            {"coord": "A1", "character": {"name": "An", "profession": "Nếm bánh"}, "status": Status.CRIMINAL, "initially_revealed": False, "clue": {"id": "C_A1", "type": "FLAVOR", "params": {}, "region": None, "description": "Mùi bánh lan ra tận đầu ngõ. Có người đi qua dừng lại, ăn bằng mũi."}},
            {"coord": "B1", "character": {"name": "Bình", "profession": "Gói bánh"}, "status": Status.CRIMINAL, "initially_revealed": False, "clue": {"id": "C_B1", "type": "COMPARE", "params": {"status": Status.CRIMINAL, "op": "equal"}, "region": ("cells", ["A4", "B1"]), "description": "Phương và Bình có số Criminal hàng xóm bằng nhau."}},
            {"coord": "C1", "character": {"name": "Chi", "profession": "Giám khảo"}, "status": Status.INNOCENT, "initially_revealed": False, "clue": {"id": "C_C1", "type": "FLAVOR", "params": {}, "region": None, "description": "Chiếc bánh chưng khổng lồ nặng bằng một chú bê con. Cả đội gọi nó là 'sếp'."}},
            {"coord": "D1", "character": {"name": "Dũng", "profession": "Nếm bánh"}, "status": Status.CRIMINAL, "initially_revealed": False, "clue": {"id": "C_D1", "type": "COMPOUND", "params": {"parts": [{"type": "FACT", "params": {"status": Status.INNOCENT}, "region": ("cells", ["C1"])}, {"type": "EXACTLY", "params": {"status": Status.INNOCENT, "k": 7}, "region": ("edges", None)}]}, "region": None, "description": "Chi là một trong 7 Innocent ở rìa."}},
            {"coord": "E1", "character": {"name": "Én", "profession": "Giám khảo"}, "status": Status.INNOCENT, "initially_revealed": False, "clue": {"id": "C_E1", "type": "FLAVOR", "params": {}, "region": None, "description": "Khói bếp làm cay mắt tất cả mọi người. Chúng tôi gọi đó là xúc động tập thể."}},
            {"coord": "A2", "character": {"name": "Phi", "profession": "Canh lửa"}, "status": Status.INNOCENT, "initially_revealed": False, "clue": {"id": "C_A2", "type": "FLAVOR", "params": {}, "region": None, "description": "Ban giám khảo thì thầm khá lâu. Điều đó khiến cả đội thấy mình rất quan trọng."}},
            {"coord": "B2", "character": {"name": "Giang", "profession": "Nếm bánh"}, "status": Status.INNOCENT, "initially_revealed": False, "clue": {"id": "C_B2", "type": "EXACTLY", "params": {"status": Status.INNOCENT, "k": 2}, "region": ("intersect", [("edges", None), ("neighbors", "C4")]), "description": "Có đúng 2 Innocent ở rìa đang là hàng xóm của Rạng."}},
            {"coord": "C2", "character": {"name": "Huy", "profession": "Giám khảo"}, "status": Status.INNOCENT, "initially_revealed": False, "clue": {"id": "C_C2", "type": "FLAVOR", "params": {}, "region": None, "description": "Nồi sôi lên một tiếng rất dài. Cả đội bàn tán xem nó đang nói gì."}},
            {"coord": "D2", "character": {"name": "Im", "profession": "Gói bánh"}, "status": Status.INNOCENT, "initially_revealed": False, "clue": {"id": "C_D2", "type": "EXACTLY", "params": {"status": Status.CRIMINAL, "k": 1}, "region": ("intersect", [("edges", None), ("neighbors", "E1")]), "description": "Có đúng 1 Criminal ở rìa đang là hàng xóm của Én."}},
            {"coord": "E2", "character": {"name": "Jin", "profession": "Canh lửa"}, "status": Status.INNOCENT, "initially_revealed": False, "clue": {"id": "C_E2", "type": "EXACTLY", "params": {"status": Status.INNOCENT, "k": 5}, "region": ("row", 2), "description": "Có đúng 5 Innocent ở hàng 2."}},
            {"coord": "A3", "character": {"name": "Khoa", "profession": "Bán lá"}, "status": Status.CRIMINAL, "initially_revealed": False, "clue": {"id": "C_A3", "type": "FLAVOR", "params": {}, "region": None, "description": "Tôi chấm điểm cái bánh bằng thước dây và sự kính trọng. Số đo rất thuyết phục."}},
            {"coord": "B3", "character": {"name": "Linh", "profession": "Canh lửa"}, "status": Status.INNOCENT, "initially_revealed": False, "clue": {"id": "C_B3", "type": "EXACTLY", "params": {"status": Status.INNOCENT, "k": 4}, "region": ("neighbors", "B3"), "description": "Linh có đúng 4 Innocent hàng xóm."}},
            {"coord": "C3", "character": {"name": "Mai", "profession": "Canh lửa"}, "status": Status.CRIMINAL, "initially_revealed": False, "clue": {"id": "C_C3", "type": "FLAVOR", "params": {}, "region": None, "description": "Cái bánh nặng quá nên phải hai người bưng. Tôi bưng phần có tên mình."}},
            {"coord": "D3", "character": {"name": "Nam", "profession": "Bán lá"}, "status": Status.CRIMINAL, "initially_revealed": False, "clue": {"id": "C_D3", "type": "COMPARE", "params": {"status": Status.INNOCENT, "op": "equal"}, "region": ("cells", ["B2", "A3"]), "description": "Giang và Khoa có số Innocent hàng xóm bằng nhau."}},
            {"coord": "E3", "character": {"name": "Oanh", "profession": "Giám khảo"}, "status": Status.CRIMINAL, "initially_revealed": False, "clue": {"id": "C_E3", "type": "FLAVOR", "params": {}, "region": None, "description": "Tôi canh lửa mười hai giờ liền. Lửa còn kiên nhẫn hơn tôi."}},
            {"coord": "A4", "character": {"name": "Phương", "profession": "Bán lá"}, "status": Status.CRIMINAL, "initially_revealed": False, "clue": {"id": "C_A4", "type": "FLAVOR", "params": {}, "region": None, "description": "Chúng tôi xếp hàng đợi bánh chín. Hàng này dài hơn cả hàng mua xổ số."}},
            {"coord": "B4", "character": {"name": "Quân", "profession": "Nếm bánh"}, "status": Status.INNOCENT, "initially_revealed": False, "clue": {"id": "C_B4", "type": "FLAVOR", "params": {}, "region": None, "description": "Tôi bán lá dong cho cả làng. Chỉ còn lại một chiếc lá, tôi để dành cho bánh."}},
            {"coord": "C4", "character": {"name": "Rạng", "profession": "Giám khảo"}, "status": Status.CRIMINAL, "initially_revealed": False, "clue": {"id": "C_C4", "type": "EXACTLY", "params": {"status": Status.INNOCENT, "k": 1}, "region": ("intersect", [("neighbors", "C5"), ("neighbors", "D5")]), "description": "Win và Xuân có 1 Innocent hàng xóm chung."}},
            {"coord": "D4", "character": {"name": "Sơn", "profession": "Giám khảo"}, "status": Status.INNOCENT, "initially_revealed": False, "clue": {"id": "C_D4", "type": "EXACTLY", "params": {"status": Status.INNOCENT, "k": 1}, "region": ("neighbors", "E4"), "description": "Tuấn có đúng 1 Innocent hàng xóm."}},
            {"coord": "E4", "character": {"name": "Tuấn", "profession": "Gói bánh"}, "status": Status.CRIMINAL, "initially_revealed": False, "clue": {"id": "C_E4", "type": "CONNECTED", "params": {"status": Status.INNOCENT, "k": 2}, "region": ("col", "E"), "description": "Cả hai Innocent ở cột E đứng liền kề nhau."}},
            {"coord": "A5", "character": {"name": "Uyên", "profession": "Gói bánh"}, "status": Status.INNOCENT, "initially_revealed": False, "clue": {"id": "C_A5", "type": "FLAVOR", "params": {}, "region": None, "description": "Tôi nếm thử miếng đầu tiên và im lặng khá lâu. Im lặng cũng là một dạng khen."}},
            {"coord": "B5", "character": {"name": "Việt", "profession": "Bán lá"}, "status": Status.INNOCENT, "initially_revealed": False, "clue": {"id": "C_B5", "type": "FLAVOR", "params": {}, "region": None, "description": "Tôi gói bánh bằng ba mươi lớp lá. Mỗi lớp là một lời cầu may."}},
            {"coord": "C5", "character": {"name": "Win", "profession": "Gói bánh"}, "status": Status.INNOCENT, "initially_revealed": True, "clue": {"id": "C_C5", "type": "EXACTLY", "params": {"status": Status.CRIMINAL, "k": 1}, "region": ("intersect", [("col", "C"), ("neighbors", "C5")]), "description": "Có đúng 1 Criminal ở cột C đang là hàng xóm của tôi."}},
            {"coord": "D5", "character": {"name": "Xuân", "profession": "Canh lửa"}, "status": Status.CRIMINAL, "initially_revealed": False, "clue": {"id": "C_D5", "type": "FLAVOR", "params": {}, "region": None, "description": "Sợi lạt buộc bánh là loại mà bà tôi vẫn dùng. Tôi tin nó có kinh nghiệm hơn tôi."}},
            {"coord": "E5", "character": {"name": "Yến", "profession": "Bán lá"}, "status": Status.CRIMINAL, "initially_revealed": False, "clue": {"id": "C_E5", "type": "EXACTLY", "params": {"status": Status.CRIMINAL, "k": 1}, "region": ("intersect", [("neighbors", "E5"), ("neighbors", "D3")]), "description": "Yến và Nam có 1 Criminal hàng xóm chung."}},
        ]
    }


def get_level_18_5x5() -> dict:
    return {
        "id": "level_18_5x5",
        "name": "Vụ án 18: Cabin cáp treo dừng giữa trời",
        "name_en": "Case 18: The Stalled Cable Car",
        "size": 5,
        "difficulty": "Medium",
        "description": "25 nghi phạm; manh mối so sánh, chẵn lẻ, hàng xóm chung, xen kẽ thẻ chuyện phiếm; thỉnh thoảng phải ghép 2 manh mối.",
        "description_en": "25 suspects; comparison, parity and shared-neighbor clues mixed with chatter cards; now and then two clues must be combined.",
        "cells": [
            {"coord": "A1", "character": {"name": "An", "profession": "Bảo trì"}, "status": Status.CRIMINAL, "initially_revealed": False, "clue": {"id": "C_A1", "type": "FLAVOR", "params": {}, "region": None, "description": "Chiếc cáp kêu cọt kẹt như đang thở dài. Tôi bảo nó cứ thong thả."}},
            {"coord": "B1", "character": {"name": "Bình", "profession": "Vận hành"}, "status": Status.CRIMINAL, "initially_revealed": False, "clue": {"id": "C_B1", "type": "EXACTLY", "params": {"status": Status.CRIMINAL, "k": 1}, "region": ("neighbors", "A1"), "description": "An có đúng 1 Criminal hàng xóm."}},
            {"coord": "C1", "character": {"name": "Chi", "profession": "Vận hành"}, "status": Status.CRIMINAL, "initially_revealed": False, "clue": {"id": "C_C1", "type": "EXACTLY", "params": {"status": Status.CRIMINAL, "k": 15}, "region": ("all", None), "description": "Có tổng cộng 15 Criminal."}},
            {"coord": "D1", "character": {"name": "Dũng", "profession": "Chụp ảnh"}, "status": Status.CRIMINAL, "initially_revealed": True, "clue": {"id": "C_D1", "type": "COMPOUND", "params": {"parts": [{"type": "FACT", "params": {"status": Status.CRIMINAL}, "region": ("cells", ["E3"])}, {"type": "EXACTLY", "params": {"status": Status.CRIMINAL, "k": 6}, "region": ("neighbors", "D2")}]}, "region": None, "description": "Oanh là một trong 6 Criminal hàng xóm của Im."}},
            {"coord": "E1", "character": {"name": "Én", "profession": "Bán vé"}, "status": Status.CRIMINAL, "initially_revealed": False, "clue": {"id": "C_E1", "type": "FLAVOR", "params": {}, "region": None, "description": "Chiếc giỏ có bánh mì, dưa leo và một lá thư chưa gửi. Chúng tôi không đụng vào lá thư."}},
            {"coord": "A2", "character": {"name": "Phi", "profession": "Bán vé"}, "status": Status.INNOCENT, "initially_revealed": False, "clue": {"id": "C_A2", "type": "FLAVOR", "params": {}, "region": None, "description": "Dưới thung lũng, con bò ngẩng đầu nhìn chúng tôi. Nó có vẻ hiểu hơn ai hết."}},
            {"coord": "B2", "character": {"name": "Giang", "profession": "Chụp ảnh"}, "status": Status.INNOCENT, "initially_revealed": False, "clue": {"id": "C_B2", "type": "FLAVOR", "params": {}, "region": None, "description": "Tôi đếm số cột điện bên dưới. Có thêm một cột nữa mỗi lần tôi đếm lại."}},
            {"coord": "C2", "character": {"name": "Huy", "profession": "Bảo trì"}, "status": Status.INNOCENT, "initially_revealed": False, "clue": {"id": "C_C2", "type": "EXACTLY", "params": {"status": Status.CRIMINAL, "k": 5}, "region": ("row", 1), "description": "Có đúng 5 Criminal ở hàng 1."}},
            {"coord": "D2", "character": {"name": "Im", "profession": "Hướng dẫn"}, "status": Status.INNOCENT, "initially_revealed": False, "clue": {"id": "C_D2", "type": "COMPARE", "params": {"status": Status.INNOCENT, "op": "equal"}, "region": ("cells", ["D2", "E5"]), "description": "Im và Yến có số Innocent hàng xóm bằng nhau."}},
            {"coord": "E2", "character": {"name": "Jin", "profession": "Bán vé"}, "status": Status.CRIMINAL, "initially_revealed": False, "clue": {"id": "C_E2", "type": "EXACTLY", "params": {"status": Status.CRIMINAL, "k": 2}, "region": ("col", "D"), "description": "Có đúng 2 Criminal ở cột D."}},
            {"coord": "A3", "character": {"name": "Khoa", "profession": "Bảo trì"}, "status": Status.INNOCENT, "initially_revealed": False, "clue": {"id": "C_A3", "type": "FLAVOR", "params": {}, "region": None, "description": "Tôi chụp bức ảnh đẹp nhất trong năm từ bên trong. Chỉ tiếc là tôi cũng đang ở trong."}},
            {"coord": "B3", "character": {"name": "Linh", "profession": "Vận hành"}, "status": Status.CRIMINAL, "initially_revealed": False, "clue": {"id": "C_B3", "type": "PARITY", "params": {"status": Status.CRIMINAL, "odd": True}, "region": ("intersect", [("edges", None), ("neighbors", "A1")]), "description": "Số Criminal ở rìa là hàng xóm của An là số lẻ."}},
            {"coord": "C3", "character": {"name": "Mai", "profession": "Vận hành"}, "status": Status.INNOCENT, "initially_revealed": False, "clue": {"id": "C_C3", "type": "PARITY", "params": {"status": Status.CRIMINAL, "odd": True}, "region": ("row", 5), "description": "Số Criminal ở hàng 5 là số lẻ."}},
            {"coord": "D3", "character": {"name": "Nam", "profession": "Chụp ảnh"}, "status": Status.CRIMINAL, "initially_revealed": False, "clue": {"id": "C_D3", "type": "FLAVOR", "params": {}, "region": None, "description": "Cabin cáp treo dừng giữa trời với một giỏ đồ ăn dã ngoại bên trong. Chúng tôi coi đó là đặc quyền."}},
            {"coord": "E3", "character": {"name": "Oanh", "profession": "Hướng dẫn"}, "status": Status.CRIMINAL, "initially_revealed": False, "clue": {"id": "C_E3", "type": "COMPOUND", "params": {"parts": [{"type": "EXACTLY", "params": {"status": Status.INNOCENT, "k": 3}, "region": ("col", "C")}, {"type": "EXACTLY", "params": {"status": Status.INNOCENT, "k": 1}, "region": ("intersect", [("col", "C"), ("neighbors", "D5")])}]}, "region": None, "description": "Chỉ 1 trong 3 Innocent ở cột C là hàng xóm của Xuân."}},
            {"coord": "A4", "character": {"name": "Phương", "profession": "Bảo trì"}, "status": Status.CRIMINAL, "initially_revealed": False, "clue": {"id": "C_A4", "type": "FLAVOR", "params": {}, "region": None, "description": "Máy bộ đàm báo 'sắp có người đến'. 'Sắp' ở đây là đơn vị thời gian riêng."}},
            {"coord": "B4", "character": {"name": "Quân", "profession": "Hướng dẫn"}, "status": Status.CRIMINAL, "initially_revealed": False, "clue": {"id": "C_B4", "type": "FLAVOR", "params": {}, "region": None, "description": "Tôi giữ lại vé của cả hai chiều. Nhỡ đâu có thêm hành trình thứ ba."}},
            {"coord": "C4", "character": {"name": "Rạng", "profession": "Bảo trì"}, "status": Status.INNOCENT, "initially_revealed": False, "clue": {"id": "C_C4", "type": "FLAVOR", "params": {}, "region": None, "description": "Đến khi cabin chuyển động, ai cũng tiếc nuối một chút. Gió trên này thật dễ chịu."}},
            {"coord": "D4", "character": {"name": "Sơn", "profession": "Chụp ảnh"}, "status": Status.INNOCENT, "initially_revealed": False, "clue": {"id": "C_D4", "type": "FLAVOR", "params": {}, "region": None, "description": "Có người hát một bài rất nhỏ. Cả cabin lặng lẽ hát theo kiểu của mình."}},
            {"coord": "E4", "character": {"name": "Tuấn", "profession": "Bảo trì"}, "status": Status.CRIMINAL, "initially_revealed": False, "clue": {"id": "C_E4", "type": "CONNECTED", "params": {"status": Status.INNOCENT, "k": 2}, "region": ("row", 4), "description": "Cả hai Innocent ở hàng 4 đứng liền kề nhau."}},
            {"coord": "A5", "character": {"name": "Uyên", "profession": "Bán vé"}, "status": Status.CRIMINAL, "initially_revealed": False, "clue": {"id": "C_A5", "type": "FLAVOR", "params": {}, "region": None, "description": "Tôi hướng dẫn mọi người ngắm cảnh qua cửa sổ. Phong cảnh không hề vội."}},
            {"coord": "B5", "character": {"name": "Việt", "profession": "Bảo trì"}, "status": Status.CRIMINAL, "initially_revealed": False, "clue": {"id": "C_B5", "type": "EXACTLY", "params": {"status": Status.CRIMINAL, "k": 1}, "region": ("row", 2), "description": "Có đúng 1 Criminal ở hàng 2."}},
            {"coord": "C5", "character": {"name": "Win", "profession": "Chụp ảnh"}, "status": Status.CRIMINAL, "initially_revealed": False, "clue": {"id": "C_C5", "type": "COMPOUND", "params": {"parts": [{"type": "FACT", "params": {"status": Status.INNOCENT}, "region": ("cells", ["A3"])}, {"type": "EXACTLY", "params": {"status": Status.INNOCENT, "k": 1}, "region": ("neighbors", "A4")}]}, "region": None, "description": "Khoa là một trong 1 Innocent hàng xóm của Phương."}},
            {"coord": "D5", "character": {"name": "Xuân", "profession": "Hướng dẫn"}, "status": Status.INNOCENT, "initially_revealed": False, "clue": {"id": "C_D5", "type": "FLAVOR", "params": {}, "region": None, "description": "Tôi bán vé khứ hồi, nhưng khứ thì đang kéo dài. Hồi chưa có lịch cụ thể."}},
            {"coord": "E5", "character": {"name": "Yến", "profession": "Vận hành"}, "status": Status.INNOCENT, "initially_revealed": False, "clue": {"id": "C_E5", "type": "FLAVOR", "params": {}, "region": None, "description": "Thợ bảo trì nói chỉ cần chờ gió đổi chiều. Gió nghe vậy và đổi ý thêm vài lần."}},
        ]
    }


def get_level_19_3x3() -> dict:
    return {
        "id": "level_19_3x3",
        "name": "Vụ án 19: Con gà trống đám cưới",
        "name_en": "Case 19: The Wedding Rooster",
        "size": 3,
        "difficulty": "Hard",
        "description": "9 nghi phạm; nhiều bước phải ghép 2-3 manh mối, vài thẻ chuyện phiếm đánh lạc hướng.",
        "description_en": "9 suspects; many steps need 2-3 clues put together, with chatter cards as decoys.",
        "cells": [
            {"coord": "A1", "character": {"name": "An", "profession": "Thợ ảnh"}, "status": Status.CRIMINAL, "initially_revealed": False, "clue": {"id": "C_A1", "type": "FLAVOR", "params": {}, "region": None, "description": "Tôi nấu mâm xôi từ đêm qua. Con gà trống đứng canh như thể nó là chủ hôn."}},
            {"coord": "B1", "character": {"name": "Bình", "profession": "Thợ ảnh"}, "status": Status.CRIMINAL, "initially_revealed": False, "clue": {"id": "C_B1", "type": "COMPARE", "params": {"status": Status.INNOCENT, "op": "more"}, "region": ("cells", ["C3", "C2"]), "description": "Im có nhiều Innocent hàng xóm hơn Phi."}},
            {"coord": "C1", "character": {"name": "Chi", "profession": "Thợ ảnh"}, "status": Status.CRIMINAL, "initially_revealed": True, "clue": {"id": "C_C1", "type": "COMPOUND", "params": {"parts": [{"type": "FACT", "params": {"status": Status.INNOCENT}, "region": ("cells", ["C2"])}, {"type": "EXACTLY", "params": {"status": Status.INNOCENT, "k": 4}, "region": ("neighbors", "B3")}]}, "region": None, "description": "Phi là một trong 4 Innocent hàng xóm của Huy."}},
            {"coord": "A2", "character": {"name": "Dũng", "profession": "Đầu bếp"}, "status": Status.INNOCENT, "initially_revealed": False, "clue": {"id": "C_A2", "type": "FLAVOR", "params": {}, "region": None, "description": "Mẹ chú rể hỏi gà ở đâu ra. Không ai dám trả lời cho trọn câu."}},
            {"coord": "B2", "character": {"name": "Én", "profession": "Nhạc công"}, "status": Status.INNOCENT, "initially_revealed": False, "clue": {"id": "C_B2", "type": "FLAVOR", "params": {}, "region": None, "description": "Con gà trống gáy giữa lúc cô dâu đọc lời thề. Cả họ coi đó là điềm lành."}},
            {"coord": "C2", "character": {"name": "Phi", "profession": "Đầu bếp"}, "status": Status.INNOCENT, "initially_revealed": False, "clue": {"id": "C_C2", "type": "COMPOUND", "params": {"parts": [{"type": "FACT", "params": {"status": Status.INNOCENT}, "region": ("cells", ["A3"])}, {"type": "EXACTLY", "params": {"status": Status.INNOCENT, "k": 4}, "region": ("neighbors", "B2")}]}, "region": None, "description": "Giang là một trong 4 Innocent hàng xóm của Én."}},
            {"coord": "A3", "character": {"name": "Giang", "profession": "Đầu bếp"}, "status": Status.INNOCENT, "initially_revealed": False, "clue": {"id": "C_A3", "type": "COUNT_WHERE", "params": {"status": Status.CRIMINAL, "k": 1, "m": 1, "member_regions": [("row", 1), ("row", 2), ("row", 3)]}, "region": None, "description": "Chỉ có một hàng có đúng 1 Criminal."}},
            {"coord": "B3", "character": {"name": "Huy", "profession": "Nhạc công"}, "status": Status.INNOCENT, "initially_revealed": False, "clue": {"id": "C_B3", "type": "FLAVOR", "params": {}, "region": None, "description": "Tôi chỉnh dây đàn đến lần thứ năm. Con gà trống chỉnh giọng theo."}},
            {"coord": "C3", "character": {"name": "Im", "profession": "Dẫn lễ"}, "status": Status.CRIMINAL, "initially_revealed": False, "clue": {"id": "C_C3", "type": "FLAVOR", "params": {}, "region": None, "description": "Bức ảnh tập thể có một cái mào đỏ ở góc. Tôi quyết định không cắt nó đi."}},
        ]
    }


def get_level_20_3x3() -> dict:
    return {
        "id": "level_20_3x3",
        "name": "Vụ án 20: Cây xương rồng nở hoa",
        "name_en": "Case 20: The Blooming Cactus",
        "size": 3,
        "difficulty": "Hard",
        "description": "9 nghi phạm; nhiều bước phải ghép 2-3 manh mối, vài thẻ chuyện phiếm đánh lạc hướng.",
        "description_en": "9 suspects; many steps need 2-3 clues put together, with chatter cards as decoys.",
        "cells": [
            {"coord": "A1", "character": {"name": "An", "profession": "Cắm hoa"}, "status": Status.INNOCENT, "initially_revealed": False, "clue": {"id": "C_A1", "type": "FLAVOR", "params": {}, "region": None, "description": "Có khách đòi mua riêng bông hoa đó. Tôi nói bông ấy không bán, nó chỉ cho xem."}},
            {"coord": "B1", "character": {"name": "Bình", "profession": "Bán hoa"}, "status": Status.CRIMINAL, "initially_revealed": False, "clue": {"id": "C_B1", "type": "COMPARE", "params": {"status": Status.CRIMINAL, "op": "equal"}, "region": ("cells", ["C2", "A2"]), "description": "Phi và Dũng có số Criminal hàng xóm bằng nhau."}},
            {"coord": "C1", "character": {"name": "Chi", "profession": "Làm vườn"}, "status": Status.INNOCENT, "initially_revealed": False, "clue": {"id": "C_C1", "type": "FLAVOR", "params": {}, "region": None, "description": "Tôi cắm bó hoa lệch sang phải. Cây xương rồng liếc nhìn khá nghiêm khắc."}},
            {"coord": "A2", "character": {"name": "Dũng", "profession": "Làm vườn"}, "status": Status.CRIMINAL, "initially_revealed": False, "clue": {"id": "C_A2", "type": "FLAVOR", "params": {}, "region": None, "description": "Tôi tưới nó mỗi tuần một thìa nước. Nó đáp lại bằng một bông hoa và rất nhiều gai."}},
            {"coord": "B2", "character": {"name": "Én", "profession": "Bán hoa"}, "status": Status.INNOCENT, "initially_revealed": True, "clue": {"id": "C_B2", "type": "COMPOUND", "params": {"parts": [{"type": "FACT", "params": {"status": Status.INNOCENT}, "region": ("cells", ["B3"])}, {"type": "EXACTLY", "params": {"status": Status.INNOCENT, "k": 4}, "region": ("neighbors", "B2")}]}, "region": None, "description": "Huy là một trong 4 Innocent hàng xóm của tôi."}},
            {"coord": "C2", "character": {"name": "Phi", "profession": "Làm vườn"}, "status": Status.INNOCENT, "initially_revealed": False, "clue": {"id": "C_C2", "type": "COMPARE", "params": {"status": Status.INNOCENT, "op": "more"}, "region": ("cells", ["B1", "A2"]), "description": "Bình có nhiều Innocent hàng xóm hơn Dũng."}},
            {"coord": "A3", "character": {"name": "Giang", "profession": "Bán hoa"}, "status": Status.CRIMINAL, "initially_revealed": False, "clue": {"id": "C_A3", "type": "FLAVOR", "params": {}, "region": None, "description": "Cây xương rồng ở góc tiệm nở hoa lần đầu sau mười năm. Tôi suýt quên cách vỗ tay."}},
            {"coord": "B3", "character": {"name": "Huy", "profession": "Cắm hoa"}, "status": Status.INNOCENT, "initially_revealed": False, "clue": {"id": "C_B3", "type": "COMPARE", "params": {"status": Status.CRIMINAL, "op": "equal", "group_regions": [("col", "C"), ("col", "B")]}, "region": None, "description": "Cột C và cột B có số Criminal bằng nhau."}},
            {"coord": "C3", "character": {"name": "Im", "profession": "Làm vườn"}, "status": Status.CRIMINAL, "initially_revealed": False, "clue": {"id": "C_C3", "type": "FLAVOR", "params": {}, "region": None, "description": "Tôi giao hoa cho cả phố rồi mới biết hoa nhà mình nở. Tôi quay xe về."}},
        ]
    }


def get_level_21_4x4() -> dict:
    return {
        "id": "level_21_4x4",
        "name": "Vụ án 21: Chuyến phà trong sương",
        "name_en": "Case 21: The Ferry in the Fog",
        "size": 4,
        "difficulty": "Hard",
        "description": "16 nghi phạm; nhiều bước phải ghép 2-3 manh mối, vài thẻ chuyện phiếm đánh lạc hướng.",
        "description_en": "16 suspects; many steps need 2-3 clues put together, with chatter cards as decoys.",
        "cells": [
            {"coord": "A1", "character": {"name": "An", "profession": "Bán vé"}, "status": Status.INNOCENT, "initially_revealed": False, "clue": {"id": "C_A1", "type": "FLAVOR", "params": {}, "region": None, "description": "Tôi bán vé cho cả người lẫn dê. Con dê trả bằng một cái nhìn chẳng chút vội vàng."}},
            {"coord": "B1", "character": {"name": "Bình", "profession": "Bán vé"}, "status": Status.CRIMINAL, "initially_revealed": False, "clue": {"id": "C_B1", "type": "FLAVOR", "params": {}, "region": None, "description": "Tôi lái phà ba mươi năm mà chưa gặp sương nào dày thế. Con dê cũng thấy vậy."}},
            {"coord": "C1", "character": {"name": "Chi", "profession": "Hành khách"}, "status": Status.INNOCENT, "initially_revealed": False, "clue": {"id": "C_C1", "type": "COMPARE", "params": {"status": Status.INNOCENT, "op": "equal"}, "region": ("cells", ["B3", "B4"]), "description": "Jin và Nam có số Innocent hàng xóm bằng nhau."}},
            {"coord": "D1", "character": {"name": "Dũng", "profession": "Lái phà"}, "status": Status.INNOCENT, "initially_revealed": False, "clue": {"id": "C_D1", "type": "PARITY", "params": {"status": Status.CRIMINAL, "odd": True}, "region": ("intersect", [("edges", None), ("neighbors", "D1")]), "description": "Số Criminal ở rìa là hàng xóm của tôi là số lẻ."}},
            {"coord": "A2", "character": {"name": "Én", "profession": "Bán vé"}, "status": Status.CRIMINAL, "initially_revealed": False, "clue": {"id": "C_A2", "type": "FLAVOR", "params": {}, "region": None, "description": "Hành khách thì thầm đủ chuyện. Con dê chỉ quan tâm đến ngọn cỏ trên boong."}},
            {"coord": "B2", "character": {"name": "Phi", "profession": "Bán vé"}, "status": Status.CRIMINAL, "initially_revealed": False, "clue": {"id": "C_B2", "type": "FLAVOR", "params": {}, "region": None, "description": "Tôi kiểm vé từng người một. Con dê nhai vé của người trước."}},
            {"coord": "C2", "character": {"name": "Giang", "profession": "Lái phà"}, "status": Status.CRIMINAL, "initially_revealed": False, "clue": {"id": "C_C2", "type": "COMPOUND", "params": {"parts": [{"type": "FACT", "params": {"status": Status.CRIMINAL}, "region": ("cells", ["D4"])}, {"type": "EXACTLY", "params": {"status": Status.CRIMINAL, "k": 7}, "region": ("edges", None)}]}, "region": None, "description": "Phương là một trong 7 Criminal ở rìa."}},
            {"coord": "D2", "character": {"name": "Huy", "profession": "Kiểm vé"}, "status": Status.CRIMINAL, "initially_revealed": False, "clue": {"id": "C_D2", "type": "FLAVOR", "params": {}, "region": None, "description": "Tôi khuân hành lý lên phà rồi mới biết con dê cũng là hành lý. Nó khá nhẹ."}},
            {"coord": "A3", "character": {"name": "Im", "profession": "Bốc vác"}, "status": Status.CRIMINAL, "initially_revealed": False, "clue": {"id": "C_A3", "type": "FLAVOR", "params": {}, "region": None, "description": "Chuyến phà đứng yên giữa sương mù, trên boong có một con dê. Chưa ai dám hỏi nó mua vé chưa."}},
            {"coord": "B3", "character": {"name": "Jin", "profession": "Bán vé"}, "status": Status.INNOCENT, "initially_revealed": False, "clue": {"id": "C_B3", "type": "FLAVOR", "params": {}, "region": None, "description": "Phao cứu sinh đủ cho tất cả, trừ lòng tự trọng của con dê. Nó vẫn đứng nhìn xa."}},
            {"coord": "C3", "character": {"name": "Khoa", "profession": "Kiểm vé"}, "status": Status.CRIMINAL, "initially_revealed": True, "clue": {"id": "C_C3", "type": "COMPOUND", "params": {"parts": [{"type": "FACT", "params": {"status": Status.CRIMINAL}, "region": ("cells", ["C4"])}, {"type": "EXACTLY", "params": {"status": Status.CRIMINAL, "k": 6}, "region": ("neighbors", "C3")}]}, "region": None, "description": "Oanh là một trong 6 Criminal hàng xóm của tôi."}},
            {"coord": "D3", "character": {"name": "Linh", "profession": "Bốc vác"}, "status": Status.CRIMINAL, "initially_revealed": False, "clue": {"id": "C_D3", "type": "COMPOUND", "params": {"parts": [{"type": "FACT", "params": {"status": Status.INNOCENT}, "region": ("cells", ["A1"])}, {"type": "EXACTLY", "params": {"status": Status.INNOCENT, "k": 3}, "region": ("neighbors", "B2")}]}, "region": None, "description": "An là một trong 3 Innocent hàng xóm của Phi."}},
            {"coord": "A4", "character": {"name": "Mai", "profession": "Bốc vác"}, "status": Status.INNOCENT, "initially_revealed": False, "clue": {"id": "C_A4", "type": "FLAVOR", "params": {}, "region": None, "description": "Bờ bên kia chắc vẫn ở đó. Chúng tôi tin điều đó theo cách của người đi phà."}},
            {"coord": "B4", "character": {"name": "Nam", "profession": "Bán vé"}, "status": Status.INNOCENT, "initially_revealed": False, "clue": {"id": "C_B4", "type": "EXACTLY", "params": {"status": Status.INNOCENT, "k": 2}, "region": ("neighbors", "A4"), "description": "Mai có đúng 2 Innocent hàng xóm."}},
            {"coord": "C4", "character": {"name": "Oanh", "profession": "Lái phà"}, "status": Status.CRIMINAL, "initially_revealed": False, "clue": {"id": "C_C4", "type": "COMPOUND", "params": {"parts": [{"type": "FACT", "params": {"status": Status.INNOCENT}, "region": ("cells", ["B4"])}, {"type": "EXACTLY", "params": {"status": Status.INNOCENT, "k": 2}, "region": ("neighbors", "B3")}]}, "region": None, "description": "Nam là một trong 2 Innocent hàng xóm của Jin."}},
            {"coord": "D4", "character": {"name": "Phương", "profession": "Lái phà"}, "status": Status.CRIMINAL, "initially_revealed": False, "clue": {"id": "C_D4", "type": "EXACTLY", "params": {"status": Status.CRIMINAL, "k": 10}, "region": ("all", None), "description": "Có tổng cộng 10 Criminal."}},
        ]
    }


def get_level_22_4x4() -> dict:
    return {
        "id": "level_22_4x4",
        "name": "Vụ án 22: Chiếc bánh bông lan không nở",
        "name_en": "Case 22: The Stubborn Sponge Cake",
        "size": 4,
        "difficulty": "Hard",
        "description": "16 nghi phạm; nhiều bước phải ghép 2-3 manh mối, vài thẻ chuyện phiếm đánh lạc hướng.",
        "description_en": "16 suspects; many steps need 2-3 clues put together, with chatter cards as decoys.",
        "cells": [
            {"coord": "A1", "character": {"name": "An", "profession": "Nếm thử"}, "status": Status.INNOCENT, "initially_revealed": False, "clue": {"id": "C_A1", "type": "COMPOUND", "params": {"parts": [{"type": "FACT", "params": {"status": Status.INNOCENT}, "region": ("cells", ["D3"])}, {"type": "EXACTLY", "params": {"status": Status.INNOCENT, "k": 3}, "region": ("neighbors", "C3")}]}, "region": None, "description": "Linh là một trong 3 Innocent hàng xóm của Khoa."}},
            {"coord": "B1", "character": {"name": "Bình", "profession": "Phụ bếp"}, "status": Status.INNOCENT, "initially_revealed": False, "clue": {"id": "C_B1", "type": "FLAVOR", "params": {}, "region": None, "description": "Tôi đã mở lò ba lần. Lần nào bánh cũng bảo 'chưa'."}},
            {"coord": "C1", "character": {"name": "Chi", "profession": "Giám khảo"}, "status": Status.INNOCENT, "initially_revealed": False, "clue": {"id": "C_C1", "type": "FLAVOR", "params": {}, "region": None, "description": "Tôi rửa khuôn bánh trước cả khi bánh ra lò. Đó là sự lạc quan có tổ chức."}},
            {"coord": "D1", "character": {"name": "Dũng", "profession": "Giám khảo"}, "status": Status.CRIMINAL, "initially_revealed": False, "clue": {"id": "C_D1", "type": "EXACTLY", "params": {"status": Status.INNOCENT, "k": 3}, "region": ("intersect", [("neighbors", "C2"), ("neighbors", "D2")]), "description": "Giang và Huy có 3 Innocent hàng xóm chung."}},
            {"coord": "A2", "character": {"name": "Én", "profession": "Đầu bếp"}, "status": Status.INNOCENT, "initially_revealed": False, "clue": {"id": "C_A2", "type": "FLAVOR", "params": {}, "region": None, "description": "Cuối cùng chiếc bánh nở được một chút. Cả bếp vỗ tay, bánh vẫn khiêm tốn."}},
            {"coord": "B2", "character": {"name": "Phi", "profession": "Nếm thử"}, "status": Status.CRIMINAL, "initially_revealed": True, "clue": {"id": "C_B2", "type": "COMPOUND", "params": {"parts": [{"type": "FACT", "params": {"status": Status.INNOCENT}, "region": ("cells", ["A1"])}, {"type": "EXACTLY", "params": {"status": Status.INNOCENT, "k": 9}, "region": ("edges", None)}]}, "region": None, "description": "An là một trong 9 Innocent ở rìa."}},
            {"coord": "C2", "character": {"name": "Giang", "profession": "Nếm thử"}, "status": Status.CRIMINAL, "initially_revealed": False, "clue": {"id": "C_C2", "type": "FLAVOR", "params": {}, "region": None, "description": "Tôi đánh trứng mười lăm phút. Cái bánh vẫn xẹp theo kiểu rất tự tin."}},
            {"coord": "D2", "character": {"name": "Huy", "profession": "Rửa bát"}, "status": Status.INNOCENT, "initially_revealed": False, "clue": {"id": "C_D2", "type": "FLAVOR", "params": {}, "region": None, "description": "Giám khảo ghi vào sổ: 'rất phẳng'. Không rõ đó là lời khen hay chẩn đoán."}},
            {"coord": "A3", "character": {"name": "Im", "profession": "Giám khảo"}, "status": Status.INNOCENT, "initially_revealed": False, "clue": {"id": "C_A3", "type": "FLAVOR", "params": {}, "region": None, "description": "Tôi nếm thử một miếng và gật đầu rất lâu. Gật đầu là câu trả lời an toàn nhất."}},
            {"coord": "B3", "character": {"name": "Jin", "profession": "Đầu bếp"}, "status": Status.CRIMINAL, "initially_revealed": False, "clue": {"id": "C_B3", "type": "COMPOUND", "params": {"parts": [{"type": "EXACTLY", "params": {"status": Status.CRIMINAL, "k": 4}, "region": ("neighbors", "B3")}, {"type": "EXACTLY", "params": {"status": Status.CRIMINAL, "k": 2}, "region": ("intersect", [("neighbors", "B3"), ("neighbors", "D3")])}]}, "region": None, "description": "Đúng 2 trong 4 Criminal hàng xóm của tôi cũng là hàng xóm của Linh."}},
            {"coord": "C3", "character": {"name": "Khoa", "profession": "Nếm thử"}, "status": Status.INNOCENT, "initially_revealed": False, "clue": {"id": "C_C3", "type": "EXACTLY", "params": {"status": Status.INNOCENT, "k": 3}, "region": ("intersect", [("edges", None), ("neighbors", "C3")]), "description": "Có đúng 3 Innocent ở rìa đang là hàng xóm của tôi."}},
            {"coord": "D3", "character": {"name": "Linh", "profession": "Giám khảo"}, "status": Status.INNOCENT, "initially_revealed": False, "clue": {"id": "C_D3", "type": "COMPOUND", "params": {"parts": [{"type": "EXACTLY", "params": {"status": Status.CRIMINAL, "k": 2}, "region": ("neighbors", "A4")}, {"type": "EXACTLY", "params": {"status": Status.CRIMINAL, "k": 1}, "region": ("intersect", [("neighbors", "A4"), ("row", 3)])}]}, "region": None, "description": "Chỉ 1 trong 2 Criminal xung quanh Mai nằm ở hàng 3."}},
            {"coord": "A4", "character": {"name": "Mai", "profession": "Giám khảo"}, "status": Status.INNOCENT, "initially_revealed": False, "clue": {"id": "C_A4", "type": "COMPARE", "params": {"status": Status.INNOCENT, "op": "equal"}, "region": ("cells", ["B1", "A2"]), "description": "Bình và Én có số Innocent hàng xóm bằng nhau."}},
            {"coord": "B4", "character": {"name": "Nam", "profession": "Rửa bát"}, "status": Status.CRIMINAL, "initially_revealed": False, "clue": {"id": "C_B4", "type": "FLAVOR", "params": {}, "region": None, "description": "Công thức ghi 'nở gấp đôi'. Chiếc bánh coi đó là một gợi ý."}},
            {"coord": "C4", "character": {"name": "Oanh", "profession": "Phụ bếp"}, "status": Status.CRIMINAL, "initially_revealed": False, "clue": {"id": "C_C4", "type": "FLAVOR", "params": {}, "region": None, "description": "Lò nướng kêu tách một tiếng, và cả bếp nín thở. Hóa ra chỉ là cái khay."}},
            {"coord": "D4", "character": {"name": "Phương", "profession": "Nếm thử"}, "status": Status.INNOCENT, "initially_revealed": False, "clue": {"id": "C_D4", "type": "FLAVOR", "params": {}, "region": None, "description": "Chiếc bánh bông lan nằm im trong khuôn như đang suy nghĩ. Tôi chưa dám giục."}},
        ]
    }


def get_level_23_5x5() -> dict:
    return {
        "id": "level_23_5x5",
        "name": "Vụ án 23: Cây quất rụng hết quả",
        "name_en": "Case 23: The Bare Kumquat Tree",
        "size": 5,
        "difficulty": "Hard",
        "description": "25 nghi phạm; nhiều bước phải ghép 2-3 manh mối, vài thẻ chuyện phiếm đánh lạc hướng.",
        "description_en": "25 suspects; many steps need 2-3 clues put together, with chatter cards as decoys.",
        "cells": [
            {"coord": "A1", "character": {"name": "An", "profession": "Trông xe"}, "status": Status.INNOCENT, "initially_revealed": False, "clue": {"id": "C_A1", "type": "FLAVOR", "params": {}, "region": None, "description": "Chợ tết đông đến mức chiếc xe đẩy phải xin phép từng bước. Cây quất cũng xếp hàng."}},
            {"coord": "B1", "character": {"name": "Bình", "profession": "Giao hàng"}, "status": Status.CRIMINAL, "initially_revealed": False, "clue": {"id": "C_B1", "type": "FLAVOR", "params": {}, "region": None, "description": "Có đứa trẻ bảo cây quất đã ăn hết quả của mình. Lập luận này chưa ai bác được."}},
            {"coord": "C1", "character": {"name": "Chi", "profession": "Bán quất"}, "status": Status.INNOCENT, "initially_revealed": False, "clue": {"id": "C_C1", "type": "FLAVOR", "params": {}, "region": None, "description": "Tôi tưới nước cho cây và nói vài lời động viên. Cây đáp lại bằng một chiếc lá rụng."}},
            {"coord": "D1", "character": {"name": "Dũng", "profession": "Giao hàng"}, "status": Status.CRIMINAL, "initially_revealed": False, "clue": {"id": "C_D1", "type": "COMPARE", "params": {"status": Status.CRIMINAL, "op": "equal"}, "region": ("cells", ["E5", "C5"]), "description": "Yến và Win có số Criminal hàng xóm bằng nhau."}},
            {"coord": "E1", "character": {"name": "Én", "profession": "Trông xe"}, "status": Status.INNOCENT, "initially_revealed": False, "clue": {"id": "C_E1", "type": "FLAVOR", "params": {}, "region": None, "description": "Quả quất cuối cùng chín đỏ và rất kiêu hãnh. Cả chợ coi đó là linh vật."}},
            {"coord": "A2", "character": {"name": "Phi", "profession": "Bán quất"}, "status": Status.CRIMINAL, "initially_revealed": False, "clue": {"id": "C_A2", "type": "COMPARE", "params": {"status": Status.CRIMINAL, "op": "more"}, "region": ("cells", ["D4", "A3"]), "description": "Sơn có nhiều Criminal hàng xóm hơn Khoa."}},
            {"coord": "B2", "character": {"name": "Giang", "profession": "Bán quất"}, "status": Status.INNOCENT, "initially_revealed": False, "clue": {"id": "C_B2", "type": "FLAVOR", "params": {}, "region": None, "description": "Tôi trông xe cho cả chợ tết. Cây quất cũng đỗ lâu ở một chỗ nên tôi trông giùm."}},
            {"coord": "C2", "character": {"name": "Huy", "profession": "Cắt tỉa"}, "status": Status.INNOCENT, "initially_revealed": False, "clue": {"id": "C_C2", "type": "FLAVOR", "params": {}, "region": None, "description": "Gió đầu xuân thổi qua và rụng thêm vài lá. Cây vẫn giữ tư thế trang nghiêm."}},
            {"coord": "D2", "character": {"name": "Im", "profession": "Giao hàng"}, "status": Status.CRIMINAL, "initially_revealed": False, "clue": {"id": "C_D2", "type": "FLAVOR", "params": {}, "region": None, "description": "Cuối cùng có người mua trọn cây không quả. Tôi chúc họ năm mới nhiều quả hơn."}},
            {"coord": "E2", "character": {"name": "Jin", "profession": "Bán quất"}, "status": Status.INNOCENT, "initially_revealed": False, "clue": {"id": "C_E2", "type": "EXACTLY", "params": {"status": Status.CRIMINAL, "k": 3}, "region": ("neighbors", "A4"), "description": "Phương có đúng 3 Criminal hàng xóm."}},
            {"coord": "A3", "character": {"name": "Khoa", "profession": "Cắt tỉa"}, "status": Status.CRIMINAL, "initially_revealed": False, "clue": {"id": "C_A3", "type": "FLAVOR", "params": {}, "region": None, "description": "Cây quất hôm qua còn đầy quả, hôm nay chỉ còn một. Tôi chưa dám hỏi quả nào đi đâu."}},
            {"coord": "B3", "character": {"name": "Linh", "profession": "Giao hàng"}, "status": Status.INNOCENT, "initially_revealed": False, "clue": {"id": "C_B3", "type": "COMPOUND", "params": {"parts": [{"type": "EXACTLY", "params": {"status": Status.INNOCENT, "k": 4}, "region": ("neighbors", "C4")}, {"type": "EXACTLY", "params": {"status": Status.INNOCENT, "k": 1}, "region": ("intersect", [("neighbors", "C4"), ("neighbors", "B2")])}]}, "region": None, "description": "Đúng 1 trong 4 Innocent hàng xóm của Rạng cũng là hàng xóm của Giang."}},
            {"coord": "C3", "character": {"name": "Mai", "profession": "Cắt tỉa"}, "status": Status.CRIMINAL, "initially_revealed": False, "clue": {"id": "C_C3", "type": "EXACTLY", "params": {"status": Status.INNOCENT, "k": 2}, "region": ("col", "D"), "description": "Có đúng 2 Innocent ở cột D."}},
            {"coord": "D3", "character": {"name": "Nam", "profession": "Mua sắm"}, "status": Status.INNOCENT, "initially_revealed": False, "clue": {"id": "C_D3", "type": "FLAVOR", "params": {}, "region": None, "description": "Tôi đi mua sắm cả buổi và ôm về một cái cây. Vợ tôi nhìn cây trước khi nhìn tôi."}},
            {"coord": "E3", "character": {"name": "Oanh", "profession": "Bán quất"}, "status": Status.CRIMINAL, "initially_revealed": False, "clue": {"id": "C_E3", "type": "EXACTLY", "params": {"status": Status.INNOCENT, "k": 1}, "region": ("intersect", [("neighbors", "E3"), ("neighbors", "E5")]), "description": "Oanh và Yến có 1 Innocent hàng xóm chung."}},
            {"coord": "A4", "character": {"name": "Phương", "profession": "Trông xe"}, "status": Status.INNOCENT, "initially_revealed": True, "clue": {"id": "C_A4", "type": "COMPOUND", "params": {"parts": [{"type": "FACT", "params": {"status": Status.CRIMINAL}, "region": ("cells", ["E4"])}, {"type": "EXACTLY", "params": {"status": Status.CRIMINAL, "k": 2}, "region": ("neighbors", "E5")}]}, "region": None, "description": "Tuấn là một trong 2 Criminal hàng xóm của Yến."}},
            {"coord": "B4", "character": {"name": "Quân", "profession": "Giao hàng"}, "status": Status.CRIMINAL, "initially_revealed": False, "clue": {"id": "C_B4", "type": "FLAVOR", "params": {}, "region": None, "description": "Tôi bán quất mười năm, lần đầu bán cây không quả. Giá đã tính cho cả hy vọng."}},
            {"coord": "C4", "character": {"name": "Rạng", "profession": "Bán quất"}, "status": Status.INNOCENT, "initially_revealed": False, "clue": {"id": "C_C4", "type": "FLAVOR", "params": {}, "region": None, "description": "Tôi cắt tỉa cây rất gọn. Lỗi lớn nhất là tôi đã làm nó gọn quá mức."}},
            {"coord": "D4", "character": {"name": "Sơn", "profession": "Giao hàng"}, "status": Status.INNOCENT, "initially_revealed": False, "clue": {"id": "C_D4", "type": "FLAVOR", "params": {}, "region": None, "description": "Một bà cụ trả giá bằng cả một câu chuyện. Tôi chưa biết nên giảm hay nên kể tiếp."}},
            {"coord": "E4", "character": {"name": "Tuấn", "profession": "Cắt tỉa"}, "status": Status.CRIMINAL, "initially_revealed": False, "clue": {"id": "C_E4", "type": "COMPOUND", "params": {"parts": [{"type": "FACT", "params": {"status": Status.CRIMINAL}, "region": ("cells", ["E3"])}, {"type": "EXACTLY", "params": {"status": Status.CRIMINAL, "k": 3}, "region": ("neighbors", "D2")}]}, "region": None, "description": "Oanh là một trong 3 Criminal hàng xóm của Im."}},
            {"coord": "A5", "character": {"name": "Uyên", "profession": "Mua sắm"}, "status": Status.CRIMINAL, "initially_revealed": False, "clue": {"id": "C_A5", "type": "FLAVOR", "params": {}, "region": None, "description": "Trên cành vẫn còn dải ruy băng đỏ. Nó là thứ duy nhất không chịu rụng."}},
            {"coord": "B5", "character": {"name": "Việt", "profession": "Bán quất"}, "status": Status.INNOCENT, "initially_revealed": False, "clue": {"id": "C_B5", "type": "COMPOUND", "params": {"parts": [{"type": "FACT", "params": {"status": Status.INNOCENT}, "region": ("cells", ["A1"])}, {"type": "EXACTLY", "params": {"status": Status.INNOCENT, "k": 6}, "region": ("edges", None)}]}, "region": None, "description": "An là một trong 6 Innocent ở rìa."}},
            {"coord": "C5", "character": {"name": "Win", "profession": "Cắt tỉa"}, "status": Status.CRIMINAL, "initially_revealed": False, "clue": {"id": "C_C5", "type": "EXACTLY", "params": {"status": Status.INNOCENT, "k": 2}, "region": ("intersect", [("neighbors", "C2"), ("neighbors", "A3")]), "description": "Huy và Khoa có 2 Innocent hàng xóm chung."}},
            {"coord": "D5", "character": {"name": "Xuân", "profession": "Mua sắm"}, "status": Status.CRIMINAL, "initially_revealed": False, "clue": {"id": "C_D5", "type": "COMPOUND", "params": {"parts": [{"type": "FACT", "params": {"status": Status.CRIMINAL}, "region": ("cells", ["C5"])}, {"type": "EXACTLY", "params": {"status": Status.CRIMINAL, "k": 3}, "region": ("neighbors", "D5")}]}, "region": None, "description": "Win là một trong 3 Criminal hàng xóm của tôi."}},
            {"coord": "E5", "character": {"name": "Yến", "profession": "Trông xe"}, "status": Status.CRIMINAL, "initially_revealed": False, "clue": {"id": "C_E5", "type": "EXACTLY", "params": {"status": Status.CRIMINAL, "k": 4}, "region": ("row", 5), "description": "Có đúng 4 Criminal ở hàng 5."}},
        ]
    }


def get_level_24_5x5() -> dict:
    return {
        "id": "level_24_5x5",
        "name": "Vụ án 24: Chiếc vali không chủ",
        "name_en": "Case 24: The Unclaimed Suitcase",
        "size": 5,
        "difficulty": "Hard",
        "description": "25 nghi phạm; nhiều bước phải ghép 2-3 manh mối, vài thẻ chuyện phiếm đánh lạc hướng.",
        "description_en": "25 suspects; many steps need 2-3 clues put together, with chatter cards as decoys.",
        "cells": [
            {"coord": "A1", "character": {"name": "An", "profession": "Trưởng ga"}, "status": Status.INNOCENT, "initially_revealed": False, "clue": {"id": "C_A1", "type": "FLAVOR", "params": {}, "region": None, "description": "Tôi quét quanh vali ba lần. Mỗi lần quét xong, nó vẫn ở đúng chỗ."}},
            {"coord": "B1", "character": {"name": "Bình", "profession": "Bốc vác"}, "status": Status.INNOCENT, "initially_revealed": False, "clue": {"id": "C_B1", "type": "EXACTLY", "params": {"status": Status.INNOCENT, "k": 1}, "region": ("intersect", [("edges", None), ("neighbors", "C2")]), "description": "Có đúng 1 Innocent ở rìa đang là hàng xóm của Huy."}},
            {"coord": "C1", "character": {"name": "Chi", "profession": "Quét dọn"}, "status": Status.CRIMINAL, "initially_revealed": False, "clue": {"id": "C_C1", "type": "FLAVOR", "params": {}, "region": None, "description": "Tôi soát vé từng người và cả cái vali. Nó đưa ra một chiếc khóa số, không giải thích."}},
            {"coord": "D1", "character": {"name": "Dũng", "profession": "Bốc vác"}, "status": Status.CRIMINAL, "initially_revealed": False, "clue": {"id": "C_D1", "type": "COMPOUND", "params": {"parts": [{"type": "EXACTLY", "params": {"status": Status.INNOCENT, "k": 3}, "region": ("neighbors", "B5")}, {"type": "EXACTLY", "params": {"status": Status.INNOCENT, "k": 1}, "region": ("intersect", [("neighbors", "B5"), ("row", 4)])}]}, "region": None, "description": "Chỉ 1 trong 3 Innocent xung quanh Việt nằm ở hàng 4."}},
            {"coord": "E1", "character": {"name": "Én", "profession": "Bán vé"}, "status": Status.INNOCENT, "initially_revealed": False, "clue": {"id": "C_E1", "type": "EXACTLY", "params": {"status": Status.CRIMINAL, "k": 1}, "region": ("col", "A"), "description": "Có đúng 1 Criminal ở cột A."}},
            {"coord": "A2", "character": {"name": "Phi", "profession": "Bán vé"}, "status": Status.INNOCENT, "initially_revealed": False, "clue": {"id": "C_A2", "type": "COMPARE", "params": {"status": Status.CRIMINAL, "op": "equal"}, "region": ("cells", ["C1", "E5"]), "description": "Chi và Yến có số Criminal hàng xóm bằng nhau."}},
            {"coord": "B2", "character": {"name": "Giang", "profession": "Soát vé"}, "status": Status.INNOCENT, "initially_revealed": False, "clue": {"id": "C_B2", "type": "FLAVOR", "params": {}, "region": None, "description": "Tôi đoán trong vali có áo quần và một bí mật nhỏ. Kích cỡ đúng như vậy."}},
            {"coord": "C2", "character": {"name": "Huy", "profession": "Quét dọn"}, "status": Status.CRIMINAL, "initially_revealed": False, "clue": {"id": "C_C2", "type": "COMPARE", "params": {"status": Status.INNOCENT, "op": "equal"}, "region": ("cells", ["B1", "B3"]), "description": "Bình và Linh có số Innocent hàng xóm bằng nhau."}},
            {"coord": "D2", "character": {"name": "Im", "profession": "Trưởng ga"}, "status": Status.INNOCENT, "initially_revealed": False, "clue": {"id": "C_D2", "type": "FLAVOR", "params": {}, "region": None, "description": "Có tiếng tích tắc phát ra từ bên trong. Chắc là đồng hồ, hoặc một ý định."}},
            {"coord": "E2", "character": {"name": "Jin", "profession": "Soát vé"}, "status": Status.CRIMINAL, "initially_revealed": False, "clue": {"id": "C_E2", "type": "FLAVOR", "params": {}, "region": None, "description": "Loa ga thông báo tìm chủ của kiện hành lý màu nâu. Cả sân ga thở dài."}},
            {"coord": "A3", "character": {"name": "Khoa", "profession": "Bán vé"}, "status": Status.CRIMINAL, "initially_revealed": False, "clue": {"id": "C_A3", "type": "EXACTLY", "params": {"status": Status.CRIMINAL, "k": 2}, "region": ("intersect", [("col", "B"), ("neighbors", "B4")]), "description": "Có đúng 2 Criminal ở cột B đang là hàng xóm của Quân."}},
            {"coord": "B3", "character": {"name": "Linh", "profession": "Bốc vác"}, "status": Status.CRIMINAL, "initially_revealed": False, "clue": {"id": "C_B3", "type": "FLAVOR", "params": {}, "region": None, "description": "Tàu đến muộn bốn phút, đi sớm hai phút. Cái vali ở lại như một nguyên tắc."}},
            {"coord": "C3", "character": {"name": "Mai", "profession": "Bốc vác"}, "status": Status.CRIMINAL, "initially_revealed": False, "clue": {"id": "C_C3", "type": "FLAVOR", "params": {}, "region": None, "description": "Một bà cụ đến hỏi có phải vali của bà không. Bà nhìn lâu rồi nói 'cũng đẹp đấy'."}},
            {"coord": "D3", "character": {"name": "Nam", "profession": "Trưởng ga"}, "status": Status.CRIMINAL, "initially_revealed": False, "clue": {"id": "C_D3", "type": "EXACTLY", "params": {"status": Status.CRIMINAL, "k": 1}, "region": ("intersect", [("edges", None), ("neighbors", "A5")]), "description": "Trong số hàng xóm của Uyên ở rìa, chỉ có một người là Criminal."}},
            {"coord": "E3", "character": {"name": "Oanh", "profession": "Bán vé"}, "status": Status.CRIMINAL, "initially_revealed": False, "clue": {"id": "C_E3", "type": "FLAVOR", "params": {}, "region": None, "description": "Tôi dán phiếu 'đồ thất lạc' lên vali. Phiếu bay mất và vali vẫn bình thản."}},
            {"coord": "A4", "character": {"name": "Phương", "profession": "Quét dọn"}, "status": Status.INNOCENT, "initially_revealed": False, "clue": {"id": "C_A4", "type": "FLAVOR", "params": {}, "region": None, "description": "Tôi khuân vác đủ loại hành lý. Cái này lạ ở chỗ nó khiêm tốn quá mức."}},
            {"coord": "B4", "character": {"name": "Quân", "profession": "Bán vé"}, "status": Status.CRIMINAL, "initially_revealed": False, "clue": {"id": "C_B4", "type": "FLAVOR", "params": {}, "region": None, "description": "Tôi bán vé cho cả sân ga nhưng cái vali không hỏi giờ tàu. Tôi hơi tủi."}},
            {"coord": "C4", "character": {"name": "Rạng", "profession": "Quét dọn"}, "status": Status.CRIMINAL, "initially_revealed": False, "clue": {"id": "C_C4", "type": "EXACTLY", "params": {"status": Status.CRIMINAL, "k": 5}, "region": ("neighbors", "B2"), "description": "Giang có đúng 5 Criminal hàng xóm."}},
            {"coord": "D4", "character": {"name": "Sơn", "profession": "Quét dọn"}, "status": Status.CRIMINAL, "initially_revealed": False, "clue": {"id": "C_D4", "type": "FLAVOR", "params": {}, "region": None, "description": "Chiếc vali nâu nằm ở sân ga từ sáng. Ai hỏi nó cũng chỉ nhìn đường ray."}},
            {"coord": "E4", "character": {"name": "Tuấn", "profession": "Bán vé"}, "status": Status.CRIMINAL, "initially_revealed": False, "clue": {"id": "C_E4", "type": "EXACTLY", "params": {"status": Status.CRIMINAL, "k": 2}, "region": ("row", 1), "description": "Có đúng 2 Criminal ở hàng 1."}},
            {"coord": "A5", "character": {"name": "Uyên", "profession": "Soát vé"}, "status": Status.INNOCENT, "initially_revealed": False, "clue": {"id": "C_A5", "type": "COMPARE", "params": {"status": Status.CRIMINAL, "op": "equal"}, "region": ("cells", ["E5", "B5"]), "description": "Yến và Việt có số Criminal hàng xóm bằng nhau."}},
            {"coord": "B5", "character": {"name": "Việt", "profession": "Bán vé"}, "status": Status.CRIMINAL, "initially_revealed": False, "clue": {"id": "C_B5", "type": "FLAVOR", "params": {}, "region": None, "description": "Cậu bé bán nước ngồi bên cạnh vali suốt chiều. Hai bên không nói gì mà hiểu nhau."}},
            {"coord": "C5", "character": {"name": "Win", "profession": "Quét dọn"}, "status": Status.INNOCENT, "initially_revealed": False, "clue": {"id": "C_C5", "type": "FLAVOR", "params": {}, "region": None, "description": "Cuối ngày tôi khóa cửa ga và nhìn lại vali. Nó vẫn đang chờ một chuyến tàu nào đó."}},
            {"coord": "D5", "character": {"name": "Xuân", "profession": "Bán vé"}, "status": Status.INNOCENT, "initially_revealed": True, "clue": {"id": "C_D5", "type": "COMPOUND", "params": {"parts": [{"type": "FACT", "params": {"status": Status.INNOCENT}, "region": ("cells", ["B1"])}, {"type": "EXACTLY", "params": {"status": Status.INNOCENT, "k": 8}, "region": ("edges", None)}]}, "region": None, "description": "Bình là một trong 8 Innocent ở rìa."}},
            {"coord": "E5", "character": {"name": "Yến", "profession": "Quét dọn"}, "status": Status.CRIMINAL, "initially_revealed": False, "clue": {"id": "C_E5", "type": "EXACTLY", "params": {"status": Status.CRIMINAL, "k": 1}, "region": ("intersect", [("between", ["D4", "D1"]), ("neighbors", "D2")]), "description": "Có đúng 1 Criminal nằm giữa Sơn và Dũng đang là hàng xóm của Im."}},
        ]
    }


def get_level_25_3x3() -> dict:
    return {
        "id": "level_25_3x3",
        "name": "Vụ án 25: Thư viện đóng cửa muộn",
        "name_en": "Case 25: The Late-Closing Library",
        "size": 3,
        "difficulty": "Nightmare",
        "description": "9 nghi phạm; chuỗi suy luận dài, nhiều bước phải ghép từ 3 manh mối trở lên.",
        "description_en": "9 suspects; a long chain where several steps need 3 or more clues combined.",
        "cells": [
            {"coord": "A1", "character": {"name": "An", "profession": "Bảo vệ"}, "status": Status.INNOCENT, "initially_revealed": False, "clue": {"id": "C_A1", "type": "FLAVOR", "params": {}, "region": None, "description": "Máy photo ở đây chỉ chụp được ngón tay tôi. Tôi nộp nó như bài tập."}},
            {"coord": "B1", "character": {"name": "Bình", "profession": "Thủ thư"}, "status": Status.CRIMINAL, "initially_revealed": False, "clue": {"id": "C_B1", "type": "FLAVOR", "params": {}, "region": None, "description": "Đèn tắt cái phụp, ai cũng đọc tiếp bằng trí nhớ. Kết quả khá đồng đều."}},
            {"coord": "C1", "character": {"name": "Chi", "profession": "Lao công"}, "status": Status.INNOCENT, "initially_revealed": True, "clue": {"id": "C_C1", "type": "COMPOUND", "params": {"parts": [{"type": "EXACTLY", "params": {"status": Status.CRIMINAL, "k": 2}, "region": ("neighbors", "C1")}, {"type": "EXACTLY", "params": {"status": Status.CRIMINAL, "k": 1}, "region": ("intersect", [("neighbors", "C1"), ("neighbors", "A1")])}]}, "region": None, "description": "Đúng 1 trong 2 Criminal hàng xóm của tôi cũng là hàng xóm của An."}},
            {"coord": "A2", "character": {"name": "Dũng", "profession": "Sinh viên"}, "status": Status.CRIMINAL, "initially_revealed": False, "clue": {"id": "C_A2", "type": "FLAVOR", "params": {}, "region": None, "description": "Quyển từ điển dày đến mức tôi dùng làm gối. Giấc mơ có đầy đủ chú thích."}},
            {"coord": "B2", "character": {"name": "Én", "profession": "Thủ thư"}, "status": Status.INNOCENT, "initially_revealed": False, "clue": {"id": "C_B2", "type": "EXACTLY", "params": {"status": Status.CRIMINAL, "k": 6}, "region": ("all", None), "description": "Có tổng cộng 6 Criminal."}},
            {"coord": "C2", "character": {"name": "Phi", "profession": "Bảo vệ"}, "status": Status.CRIMINAL, "initially_revealed": False, "clue": {"id": "C_C2", "type": "EXACTLY", "params": {"status": Status.CRIMINAL, "k": 2}, "region": ("intersect", [("col", "B"), ("neighbors", "A2")]), "description": "Có đúng 2 Criminal ở cột B đang là hàng xóm của Dũng."}},
            {"coord": "A3", "character": {"name": "Giang", "profession": "Lao công"}, "status": Status.CRIMINAL, "initially_revealed": False, "clue": {"id": "C_A3", "type": "FLAVOR", "params": {}, "region": None, "description": "Cô thủ thư đặt ngón tay lên môi. Tôi tưởng đó là câu trả lời cho mọi thứ."}},
            {"coord": "B3", "character": {"name": "Huy", "profession": "Sinh viên"}, "status": Status.CRIMINAL, "initially_revealed": False, "clue": {"id": "C_B3", "type": "COMPOUND", "params": {"parts": [{"type": "FACT", "params": {"status": Status.INNOCENT}, "region": ("cells", ["B2"])}, {"type": "EXACTLY", "params": {"status": Status.INNOCENT, "k": 1}, "region": ("neighbors", "B3")}]}, "region": None, "description": "Én là một trong 1 Innocent hàng xóm của tôi."}},
            {"coord": "C3", "character": {"name": "Im", "profession": "Thủ thư"}, "status": Status.CRIMINAL, "initially_revealed": False, "clue": {"id": "C_C3", "type": "FLAVOR", "params": {}, "region": None, "description": "Thư viện đóng cửa lúc mười giờ. Chiếc ghế của tôi đóng cửa lúc chín rưỡi."}},
        ]
    }


def get_level_26_3x3() -> dict:
    return {
        "id": "level_26_3x3",
        "name": "Vụ án 26: Que kem tan chảy",
        "name_en": "Case 26: The Melting Ice Lolly",
        "size": 3,
        "difficulty": "Nightmare",
        "description": "9 nghi phạm; chuỗi suy luận dài, nhiều bước phải ghép từ 3 manh mối trở lên.",
        "description_en": "9 suspects; a long chain where several steps need 3 or more clues combined.",
        "cells": [
            {"coord": "A1", "character": {"name": "An", "profession": "Bảo vệ"}, "status": Status.INNOCENT, "initially_revealed": False, "clue": {"id": "C_A1", "type": "EXACTLY", "params": {"status": Status.INNOCENT, "k": 1}, "region": ("intersect", [("col", "B"), ("neighbors", "A3")]), "description": "Trong số hàng xóm của Giang ở cột B, chỉ có một người là Innocent."}},
            {"coord": "B1", "character": {"name": "Bình", "profession": "Bán kem"}, "status": Status.CRIMINAL, "initially_revealed": False, "clue": {"id": "C_B1", "type": "FLAVOR", "params": {}, "region": None, "description": "Bảo vệ cấm kem vào bảo tàng. Tôi để kem ở ngoài và nó tự đi vào."}},
            {"coord": "C1", "character": {"name": "Chi", "profession": "Bán kem"}, "status": Status.CRIMINAL, "initially_revealed": True, "clue": {"id": "C_C1", "type": "COMPOUND", "params": {"parts": [{"type": "EXACTLY", "params": {"status": Status.CRIMINAL, "k": 3}, "region": ("neighbors", "A2")}, {"type": "EXACTLY", "params": {"status": Status.CRIMINAL, "k": 1}, "region": ("intersect", [("neighbors", "A2"), ("row", 2)])}]}, "region": None, "description": "Chỉ 1 trong 3 Criminal xung quanh Dũng nằm ở hàng 2."}},
            {"coord": "A2", "character": {"name": "Dũng", "profession": "Bán kem"}, "status": Status.CRIMINAL, "initially_revealed": False, "clue": {"id": "C_A2", "type": "EXACTLY", "params": {"status": Status.CRIMINAL, "k": 1}, "region": ("intersect", [("neighbors", "B1"), ("neighbors", "A2")]), "description": "Bình và Dũng có 1 Criminal hàng xóm chung."}},
            {"coord": "B2", "character": {"name": "Én", "profession": "Bảo vệ"}, "status": Status.CRIMINAL, "initially_revealed": False, "clue": {"id": "C_B2", "type": "COMPARE", "params": {"status": Status.INNOCENT, "op": "more"}, "region": ("cells", ["A3", "B3"]), "description": "Giang có nhiều Innocent hàng xóm hơn Huy."}},
            {"coord": "C2", "character": {"name": "Phi", "profession": "Thợ ảnh"}, "status": Status.CRIMINAL, "initially_revealed": False, "clue": {"id": "C_C2", "type": "FLAVOR", "params": {}, "region": None, "description": "Tôi xếp hàng mua kem ba lần. Lần nào cũng đứng sau cùng một chú chó."}},
            {"coord": "A3", "character": {"name": "Giang", "profession": "Thợ ảnh"}, "status": Status.CRIMINAL, "initially_revealed": False, "clue": {"id": "C_A3", "type": "FLAVOR", "params": {}, "region": None, "description": "Mùa đông tôi vẫn ăn kem. Người ta bảo tôi nhất quán, tôi bảo tôi lạnh."}},
            {"coord": "B3", "character": {"name": "Huy", "profession": "Khách quen"}, "status": Status.INNOCENT, "initially_revealed": False, "clue": {"id": "C_B3", "type": "FLAVOR", "params": {}, "region": None, "description": "Tôi chụp ảnh que kem trước khi ăn. Ảnh đẹp hơn kem, nên tôi ăn ảnh."}},
            {"coord": "C3", "character": {"name": "Im", "profession": "Bảo vệ"}, "status": Status.CRIMINAL, "initially_revealed": False, "clue": {"id": "C_C3", "type": "EXACTLY", "params": {"status": Status.CRIMINAL, "k": 7}, "region": ("all", None), "description": "Có tổng cộng 7 Criminal."}},
        ]
    }


def get_level_27_4x4() -> dict:
    return {
        "id": "level_27_4x4",
        "name": "Vụ án 27: Con thuyền chở dưa hấu",
        "name_en": "Case 27: The Watermelon Boat",
        "size": 4,
        "difficulty": "Nightmare",
        "description": "16 nghi phạm; chuỗi suy luận dài, nhiều bước phải ghép từ 3 manh mối trở lên.",
        "description_en": "16 suspects; a long chain where several steps need 3 or more clues combined.",
        "cells": [
            {"coord": "A1", "character": {"name": "An", "profession": "Bốc xếp"}, "status": Status.INNOCENT, "initially_revealed": False, "clue": {"id": "C_A1", "type": "FLAVOR", "params": {}, "region": None, "description": "Cái cân nghiêng về bên nào tôi cũng bị trừ tiền. Tôi chọn bên cân bằng."}},
            {"coord": "B1", "character": {"name": "Bình", "profession": "Cân hàng"}, "status": Status.CRIMINAL, "initially_revealed": False, "clue": {"id": "C_B1", "type": "FLAVOR", "params": {}, "region": None, "description": "Sương dày đến mức tôi tưởng cả sông là một quả dưa trắng."}},
            {"coord": "C1", "character": {"name": "Chi", "profession": "Cân hàng"}, "status": Status.CRIMINAL, "initially_revealed": False, "clue": {"id": "C_C1", "type": "COMPARE", "params": {"status": Status.CRIMINAL, "op": "equal"}, "region": ("cells", ["D2", "A1"]), "description": "Huy và An có số Criminal hàng xóm bằng nhau."}},
            {"coord": "D1", "character": {"name": "Dũng", "profession": "Cân hàng"}, "status": Status.CRIMINAL, "initially_revealed": False, "clue": {"id": "C_D1", "type": "FLAVOR", "params": {}, "region": None, "description": "Người bán dưa chỉ nhận tiền lẻ. Tôi phải đổi tiền chợ ngay giữa sông."}},
            {"coord": "A2", "character": {"name": "Én", "profession": "Bốc xếp"}, "status": Status.CRIMINAL, "initially_revealed": False, "clue": {"id": "C_A2", "type": "FLAVOR", "params": {}, "region": None, "description": "Con vịt bơi cạnh thuyền suốt buổi sáng. Tôi nghi nó đòi tiền vé."}},
            {"coord": "B2", "character": {"name": "Phi", "profession": "Bốc xếp"}, "status": Status.CRIMINAL, "initially_revealed": False, "clue": {"id": "C_B2", "type": "COMPOUND", "params": {"parts": [{"type": "FACT", "params": {"status": Status.INNOCENT}, "region": ("cells", ["A1"])}, {"type": "EXACTLY", "params": {"status": Status.INNOCENT, "k": 1}, "region": ("neighbors", "A2")}]}, "region": None, "description": "An là một trong 1 Innocent hàng xóm của Én."}},
            {"coord": "C2", "character": {"name": "Giang", "profession": "Khách đi chợ"}, "status": Status.INNOCENT, "initially_revealed": False, "clue": {"id": "C_C2", "type": "COMPOUND", "params": {"parts": [{"type": "FACT", "params": {"status": Status.INNOCENT}, "region": ("cells", ["D2"])}, {"type": "EXACTLY", "params": {"status": Status.INNOCENT, "k": 4}, "region": ("edges", None)}]}, "region": None, "description": "Huy là một trong 4 Innocent ở rìa."}},
            {"coord": "D2", "character": {"name": "Huy", "profession": "Bốc xếp"}, "status": Status.INNOCENT, "initially_revealed": False, "clue": {"id": "C_D2", "type": "FLAVOR", "params": {}, "region": None, "description": "Bốc xếp khiêng dưa như khiêng em bé. Dưa vẫn lăn xuống nước theo thói quen."}},
            {"coord": "A3", "character": {"name": "Im", "profession": "Bốc xếp"}, "status": Status.CRIMINAL, "initially_revealed": False, "clue": {"id": "C_A3", "type": "COMPOUND", "params": {"parts": [{"type": "FACT", "params": {"status": Status.INNOCENT}, "region": ("cells", ["A4"])}, {"type": "EXACTLY", "params": {"status": Status.INNOCENT, "k": 1}, "region": ("neighbors", "A3")}]}, "region": None, "description": "Mai là một trong 1 Innocent hàng xóm của tôi."}},
            {"coord": "B3", "character": {"name": "Jin", "profession": "Khách đi chợ"}, "status": Status.CRIMINAL, "initially_revealed": True, "clue": {"id": "C_B3", "type": "COMPOUND", "params": {"parts": [{"type": "EXACTLY", "params": {"status": Status.INNOCENT, "k": 2}, "region": ("neighbors", "C1")}, {"type": "EXACTLY", "params": {"status": Status.INNOCENT, "k": 1}, "region": ("intersect", [("neighbors", "C1"), ("neighbors", "C2")])}]}, "region": None, "description": "Chỉ 1 trong 2 Innocent xung quanh Chi là hàng xóm của Giang."}},
            {"coord": "C3", "character": {"name": "Khoa", "profession": "Bán dưa"}, "status": Status.CRIMINAL, "initially_revealed": False, "clue": {"id": "C_C3", "type": "FLAVOR", "params": {}, "region": None, "description": "Con thuyền chở bốn mươi quả dưa. Quả nào cũng nghĩ mình là thuyền trưởng."}},
            {"coord": "D3", "character": {"name": "Linh", "profession": "Bốc xếp"}, "status": Status.INNOCENT, "initially_revealed": False, "clue": {"id": "C_D3", "type": "EXACTLY", "params": {"status": Status.CRIMINAL, "k": 3}, "region": ("row", 1), "description": "Có đúng 3 Criminal ở hàng 1."}},
            {"coord": "A4", "character": {"name": "Mai", "profession": "Khách đi chợ"}, "status": Status.INNOCENT, "initially_revealed": False, "clue": {"id": "C_A4", "type": "PARITY", "params": {"status": Status.CRIMINAL, "odd": True}, "region": ("intersect", [("edges", None), ("neighbors", "C2")]), "description": "Số Criminal ở rìa là hàng xóm của Giang là số lẻ."}},
            {"coord": "B4", "character": {"name": "Nam", "profession": "Khách đi chợ"}, "status": Status.CRIMINAL, "initially_revealed": False, "clue": {"id": "C_B4", "type": "FLAVOR", "params": {}, "region": None, "description": "Về đến bến, trái dưa to nhất đã biến mất. Chắc nó tự lăn về nhà."}},
            {"coord": "C4", "character": {"name": "Oanh", "profession": "Lái thuyền"}, "status": Status.CRIMINAL, "initially_revealed": False, "clue": {"id": "C_C4", "type": "FLAVOR", "params": {}, "region": None, "description": "Mái chèo kêu cọt kẹt cả quãng sông. Tôi tưởng ai đó đang hát."}},
            {"coord": "D4", "character": {"name": "Phương", "profession": "Bốc xếp"}, "status": Status.CRIMINAL, "initially_revealed": False, "clue": {"id": "C_D4", "type": "COUNT_WHERE", "params": {"status": Status.CRIMINAL, "k": 2, "m": 1, "member_regions": [("row", 1), ("row", 2), ("row", 3), ("row", 4)]}, "region": None, "description": "Chỉ có một hàng có đúng 2 Criminal."}},
        ]
    }


def get_level_28_4x4() -> dict:
    return {
        "id": "level_28_4x4",
        "name": "Vụ án 28: Chiếc bình nứt đẹp nhất",
        "name_en": "Case 28: The Prettiest Cracked Vase",
        "size": 4,
        "difficulty": "Nightmare",
        "description": "16 nghi phạm; chuỗi suy luận dài, nhiều bước phải ghép từ 3 manh mối trở lên.",
        "description_en": "16 suspects; a long chain where several steps need 3 or more clues combined.",
        "cells": [
            {"coord": "A1", "character": {"name": "An", "profession": "Bán hàng"}, "status": Status.CRIMINAL, "initially_revealed": False, "clue": {"id": "C_A1", "type": "COMPARE", "params": {"status": Status.INNOCENT, "op": "more"}, "region": ("cells", ["B3", "C2"]), "description": "Jin có nhiều Innocent hàng xóm hơn Giang."}},
            {"coord": "B1", "character": {"name": "Bình", "profession": "Khách tham quan"}, "status": Status.CRIMINAL, "initially_revealed": False, "clue": {"id": "C_B1", "type": "EXACTLY", "params": {"status": Status.INNOCENT, "k": 3}, "region": ("all", None), "description": "Có tổng cộng 3 Innocent."}},
            {"coord": "C1", "character": {"name": "Chi", "profession": "Thợ nung"}, "status": Status.INNOCENT, "initially_revealed": False, "clue": {"id": "C_C1", "type": "EXACTLY", "params": {"status": Status.CRIMINAL, "k": 13}, "region": ("all", None), "description": "Có tổng cộng 13 Criminal."}},
            {"coord": "D1", "character": {"name": "Dũng", "profession": "Khách tham quan"}, "status": Status.CRIMINAL, "initially_revealed": False, "clue": {"id": "C_D1", "type": "FLAVOR", "params": {}, "region": None, "description": "Tôi nặn con cá nhưng nó thành con vịt. Khách thích con vịt hơn."}},
            {"coord": "A2", "character": {"name": "Én", "profession": "Thợ nung"}, "status": Status.CRIMINAL, "initially_revealed": False, "clue": {"id": "C_A2", "type": "PARITY", "params": {"status": Status.INNOCENT, "odd": True}, "region": ("intersect", [("edges", None), ("neighbors", "A2")]), "description": "Số Innocent ở rìa là hàng xóm của tôi là số lẻ."}},
            {"coord": "B2", "character": {"name": "Phi", "profession": "Bán hàng"}, "status": Status.CRIMINAL, "initially_revealed": False, "clue": {"id": "C_B2", "type": "FLAVOR", "params": {}, "region": None, "description": "Thợ men nhúng cái bát vào chậu rồi nhìn nó rất lâu. Cái bát không dám nhìn lại."}},
            {"coord": "C2", "character": {"name": "Giang", "profession": "Thợ gốm"}, "status": Status.CRIMINAL, "initially_revealed": False, "clue": {"id": "C_C2", "type": "FLAVOR", "params": {}, "region": None, "description": "Chiếc chậu to nhất xưởng chưa từng đựng gì. Nó đựng sự tự hào."}},
            {"coord": "D2", "character": {"name": "Huy", "profession": "Thợ gốm"}, "status": Status.CRIMINAL, "initially_revealed": False, "clue": {"id": "C_D2", "type": "FLAVOR", "params": {}, "region": None, "description": "Chiếc bình nứt đúng đường mà tôi vẽ hoa. Tôi bảo đó là ý đồ."}},
            {"coord": "A3", "character": {"name": "Im", "profession": "Thợ nung"}, "status": Status.INNOCENT, "initially_revealed": False, "clue": {"id": "C_A3", "type": "PARITY", "params": {"status": Status.CRIMINAL, "odd": True}, "region": ("neighbors", "C4"), "description": "Số Criminal xung quanh Oanh là số lẻ."}},
            {"coord": "B3", "character": {"name": "Jin", "profession": "Thợ nung"}, "status": Status.CRIMINAL, "initially_revealed": False, "clue": {"id": "C_B3", "type": "FLAVOR", "params": {}, "region": None, "description": "Lò nung nóng đến mức tôi phải nói chuyện nhỏ nhẹ. Nó vẫn hơi nóng nảy."}},
            {"coord": "C3", "character": {"name": "Khoa", "profession": "Thợ men"}, "status": Status.CRIMINAL, "initially_revealed": False, "clue": {"id": "C_C3", "type": "COMPOUND", "params": {"parts": [{"type": "FACT", "params": {"status": Status.INNOCENT}, "region": ("cells", ["C4"])}, {"type": "EXACTLY", "params": {"status": Status.INNOCENT, "k": 1}, "region": ("neighbors", "C3")}]}, "region": None, "description": "Oanh là một trong 1 Innocent hàng xóm của tôi."}},
            {"coord": "D3", "character": {"name": "Linh", "profession": "Thợ gốm"}, "status": Status.CRIMINAL, "initially_revealed": False, "clue": {"id": "C_D3", "type": "EXACTLY", "params": {"status": Status.INNOCENT, "k": 1}, "region": ("neighbors", "A4"), "description": "Mai có đúng 1 Innocent hàng xóm."}},
            {"coord": "A4", "character": {"name": "Mai", "profession": "Bán hàng"}, "status": Status.CRIMINAL, "initially_revealed": False, "clue": {"id": "C_A4", "type": "FLAVOR", "params": {}, "region": None, "description": "Tôi gõ vào cái lọ để nghe tiếng. Nó trả lời bằng một tiếng thở dài."}},
            {"coord": "B4", "character": {"name": "Nam", "profession": "Bán hàng"}, "status": Status.CRIMINAL, "initially_revealed": False, "clue": {"id": "C_B4", "type": "FLAVOR", "params": {}, "region": None, "description": "Đất sét dính lên tóc tôi từ sáng. Đến chiều nó trở thành kiểu đầu mới."}},
            {"coord": "C4", "character": {"name": "Oanh", "profession": "Thợ gốm"}, "status": Status.INNOCENT, "initially_revealed": False, "clue": {"id": "C_C4", "type": "FLAVOR", "params": {}, "region": None, "description": "Bà khách hỏi cái chén này làm bằng gì. Tôi nói bằng kiên nhẫn và một ít đất."}},
            {"coord": "D4", "character": {"name": "Phương", "profession": "Thợ nung"}, "status": Status.CRIMINAL, "initially_revealed": True, "clue": {"id": "C_D4", "type": "COMPOUND", "params": {"parts": [{"type": "FACT", "params": {"status": Status.INNOCENT}, "region": ("cells", ["C1"])}, {"type": "EXACTLY", "params": {"status": Status.INNOCENT, "k": 3}, "region": ("edges", None)}]}, "region": None, "description": "Chi là một trong 3 Innocent ở rìa."}},
        ]
    }


def get_level_29_5x5() -> dict:
    return {
        "id": "level_29_5x5",
        "name": "Vụ án 29: Ngày hội của cả làng",
        "name_en": "Case 29: The Village Festival Day",
        "size": 5,
        "difficulty": "Nightmare",
        "description": "25 nghi phạm; chuỗi suy luận dài, nhiều bước phải ghép từ 3 manh mối trở lên.",
        "description_en": "25 suspects; a long chain where several steps need 3 or more clues combined.",
        "cells": [
            {"coord": "A1", "character": {"name": "An", "profession": "Nhạc công"}, "status": Status.INNOCENT, "initially_revealed": False, "clue": {"id": "C_A1", "type": "COMPARE", "params": {"status": Status.INNOCENT, "op": "more"}, "region": ("cells", ["E2", "A3"]), "description": "Jin có nhiều Innocent hàng xóm hơn Khoa."}},
            {"coord": "B1", "character": {"name": "Bình", "profession": "Phát loa"}, "status": Status.CRIMINAL, "initially_revealed": False, "clue": {"id": "C_B1", "type": "FLAVOR", "params": {}, "region": None, "description": "Tôi thi kéo co đứng ở đầu dây bên thua. Ít nhất tôi thua rất gần mọi người."}},
            {"coord": "C1", "character": {"name": "Chi", "profession": "Trưởng thôn"}, "status": Status.CRIMINAL, "initially_revealed": False, "clue": {"id": "C_C1", "type": "FLAVOR", "params": {}, "region": None, "description": "Đầu bếp nếm thử nồi canh rồi im lặng. Cả làng tự hiểu ý."}},
            {"coord": "D1", "character": {"name": "Dũng", "profession": "Đầu bếp"}, "status": Status.INNOCENT, "initially_revealed": False, "clue": {"id": "C_D1", "type": "COMPARE", "params": {"status": Status.INNOCENT, "op": "equal"}, "region": ("cells", ["C1", "B4"]), "description": "Chi và Quân có số Innocent hàng xóm bằng nhau."}},
            {"coord": "E1", "character": {"name": "Én", "profession": "Thợ may"}, "status": Status.CRIMINAL, "initially_revealed": False, "clue": {"id": "C_E1", "type": "FLAVOR", "params": {}, "region": None, "description": "Cái sân đình quá chật. Mọi người đứng chen nhau mà vẫn lịch sự nhường chỗ."}},
            {"coord": "A2", "character": {"name": "Phi", "profession": "Trưởng thôn"}, "status": Status.CRIMINAL, "initially_revealed": False, "clue": {"id": "C_A2", "type": "FLAVOR", "params": {}, "region": None, "description": "Bà cụ hàng xóm mang đến một nồi chè to hơn cả bà. Ai cũng xin thêm một bát."}},
            {"coord": "B2", "character": {"name": "Giang", "profession": "Nhạc công"}, "status": Status.CRIMINAL, "initially_revealed": False, "clue": {"id": "C_B2", "type": "FLAVOR", "params": {}, "region": None, "description": "Tôi may cái áo mới cho hội. Đến hội thì chỉ còn vừa cho con chó."}},
            {"coord": "C2", "character": {"name": "Huy", "profession": "Trưởng thôn"}, "status": Status.CRIMINAL, "initially_revealed": False, "clue": {"id": "C_C2", "type": "COMPOUND", "params": {"parts": [{"type": "EXACTLY", "params": {"status": Status.CRIMINAL, "k": 7}, "region": ("neighbors", "C2")}, {"type": "EXACTLY", "params": {"status": Status.CRIMINAL, "k": 3}, "region": ("intersect", [("neighbors", "C2"), ("neighbors", "C1")])}]}, "region": None, "description": "Đúng 3 trong 7 Criminal hàng xóm của tôi cũng là hàng xóm của Chi."}},
            {"coord": "D2", "character": {"name": "Im", "profession": "Đầu bếp"}, "status": Status.CRIMINAL, "initially_revealed": False, "clue": {"id": "C_D2", "type": "COUNT_WHERE", "params": {"status": Status.CRIMINAL, "k": 5, "m": 1, "member_regions": [("neighbors", "D1"), ("neighbors", "D2"), ("neighbors", "D3"), ("neighbors", "D4"), ("neighbors", "D5")]}, "region": None, "description": "Chỉ một người ở cột D có đúng 5 Criminal hàng xóm."}},
            {"coord": "E2", "character": {"name": "Jin", "profession": "Nhạc công"}, "status": Status.CRIMINAL, "initially_revealed": False, "clue": {"id": "C_E2", "type": "EXACTLY", "params": {"status": Status.CRIMINAL, "k": 2}, "region": ("left", "E1"), "description": "Có đúng 2 Criminal ở bên trái Én."}},
            {"coord": "A3", "character": {"name": "Khoa", "profession": "Đầu bếp"}, "status": Status.INNOCENT, "initially_revealed": False, "clue": {"id": "C_A3", "type": "FLAVOR", "params": {}, "region": None, "description": "Cả làng góp mỗi nhà một cái bàn. Bàn nào cũng thấp hơn bàn bên cạnh."}},
            {"coord": "B3", "character": {"name": "Linh", "profession": "Thợ may"}, "status": Status.CRIMINAL, "initially_revealed": True, "clue": {"id": "C_B3", "type": "COMPOUND", "params": {"parts": [{"type": "FACT", "params": {"status": Status.INNOCENT}, "region": ("cells", ["B4"])}, {"type": "EXACTLY", "params": {"status": Status.INNOCENT, "k": 2}, "region": ("neighbors", "B3")}]}, "region": None, "description": "Quân là một trong 2 Innocent hàng xóm của tôi."}},
            {"coord": "C3", "character": {"name": "Mai", "profession": "Đầu bếp"}, "status": Status.CRIMINAL, "initially_revealed": False, "clue": {"id": "C_C3", "type": "FLAVOR", "params": {}, "region": None, "description": "Ông nhạc công thổi kèn lệch nhịp, mà trống vẫn cố đuổi theo cho kịp."}},
            {"coord": "D3", "character": {"name": "Nam", "profession": "Nhạc công"}, "status": Status.CRIMINAL, "initially_revealed": False, "clue": {"id": "C_D3", "type": "FLAVOR", "params": {}, "region": None, "description": "Pháo hoa lên muộn nên người ta vỗ tay trước. Pháo hoa lên sau, nghe hơi lạc lõng."}},
            {"coord": "E3", "character": {"name": "Oanh", "profession": "Đầu bếp"}, "status": Status.INNOCENT, "initially_revealed": False, "clue": {"id": "C_E3", "type": "EXACTLY", "params": {"status": Status.INNOCENT, "k": 1}, "region": ("intersect", [("edges", None), ("neighbors", "D3")]), "description": "Trong số hàng xóm của Nam ở rìa, chỉ có một người là Innocent."}},
            {"coord": "A4", "character": {"name": "Phương", "profession": "Nhạc công"}, "status": Status.CRIMINAL, "initially_revealed": False, "clue": {"id": "C_A4", "type": "FLAVOR", "params": {}, "region": None, "description": "Trưởng thôn phát biểu năm phút. Chiếc loa phát lại thêm năm phút nữa."}},
            {"coord": "B4", "character": {"name": "Quân", "profession": "Đầu bếp"}, "status": Status.INNOCENT, "initially_revealed": False, "clue": {"id": "C_B4", "type": "COMPARE", "params": {"status": Status.CRIMINAL, "op": "equal"}, "region": ("cells", ["B5", "A3"]), "description": "Việt và Khoa có số Criminal hàng xóm bằng nhau."}},
            {"coord": "C4", "character": {"name": "Rạng", "profession": "Nhạc công"}, "status": Status.CRIMINAL, "initially_revealed": False, "clue": {"id": "C_C4", "type": "COMPOUND", "params": {"parts": [{"type": "EXACTLY", "params": {"status": Status.CRIMINAL, "k": 6}, "region": ("neighbors", "C4")}, {"type": "EXACTLY", "params": {"status": Status.CRIMINAL, "k": 2}, "region": ("intersect", [("neighbors", "C4"), ("neighbors", "C3")])}]}, "region": None, "description": "Đúng 2 trong 6 Criminal hàng xóm của tôi cũng là hàng xóm của Mai."}},
            {"coord": "D4", "character": {"name": "Sơn", "profession": "Thợ may"}, "status": Status.INNOCENT, "initially_revealed": False, "clue": {"id": "C_D4", "type": "EXACTLY", "params": {"status": Status.CRIMINAL, "k": 2}, "region": ("neighbors", "E5"), "description": "Yến có đúng 2 Criminal hàng xóm."}},
            {"coord": "E4", "character": {"name": "Tuấn", "profession": "Đầu bếp"}, "status": Status.CRIMINAL, "initially_revealed": False, "clue": {"id": "C_E4", "type": "EXACTLY", "params": {"status": Status.CRIMINAL, "k": 2}, "region": ("above", "E3"), "description": "Có đúng 2 Criminal ở phía trên Oanh."}},
            {"coord": "A5", "character": {"name": "Uyên", "profession": "Trưởng thôn"}, "status": Status.CRIMINAL, "initially_revealed": False, "clue": {"id": "C_A5", "type": "FLAVOR", "params": {}, "region": None, "description": "Phát loa gọi tên ba lần mới có người đáp. Hóa ra người đó đứng ngay cạnh loa."}},
            {"coord": "B5", "character": {"name": "Việt", "profession": "Phát loa"}, "status": Status.CRIMINAL, "initially_revealed": False, "clue": {"id": "C_B5", "type": "FLAVOR", "params": {}, "region": None, "description": "Trời tối, đèn lồng bật lên. Ai về nhà cũng ngoái lại để nhìn thêm một lần."}},
            {"coord": "C5", "character": {"name": "Win", "profession": "Thợ may"}, "status": Status.CRIMINAL, "initially_revealed": False, "clue": {"id": "C_C5", "type": "FLAVOR", "params": {}, "region": None, "description": "Cả làng chụp chung một tấm ảnh. Tấm ảnh nào cũng có một người đang nhắm mắt."}},
            {"coord": "D5", "character": {"name": "Xuân", "profession": "Phát loa"}, "status": Status.CRIMINAL, "initially_revealed": False, "clue": {"id": "C_D5", "type": "COMPOUND", "params": {"parts": [{"type": "FACT", "params": {"status": Status.INNOCENT}, "region": ("cells", ["A3"])}, {"type": "EXACTLY", "params": {"status": Status.INNOCENT, "k": 4}, "region": ("edges", None)}]}, "region": None, "description": "Khoa là một trong 4 Innocent ở rìa."}},
            {"coord": "E5", "character": {"name": "Yến", "profession": "Nhạc công"}, "status": Status.CRIMINAL, "initially_revealed": False, "clue": {"id": "C_E5", "type": "FLAVOR", "params": {}, "region": None, "description": "Đứa nhỏ buộc dây vào con diều rồi dắt đi dạo. Con diều không phản đối."}},
        ]
    }


def get_level_30_5x5() -> dict:
    return {
        "id": "level_30_5x5",
        "name": "Vụ án 30: Ga nhỏ trên đường ray",
        "name_en": "Case 30: The Little Station on the Line",
        "size": 5,
        "difficulty": "Nightmare",
        "description": "25 nghi phạm; chuỗi suy luận dài, nhiều bước phải ghép từ 3 manh mối trở lên.",
        "description_en": "25 suspects; a long chain where several steps need 3 or more clues combined.",
        "cells": [
            {"coord": "A1", "character": {"name": "An", "profession": "Bán nước"}, "status": Status.CRIMINAL, "initially_revealed": False, "clue": {"id": "C_A1", "type": "FLAVOR", "params": {}, "region": None, "description": "Tôi đứng trên sân ga từ sáng. Cái ghế bên cạnh đã quen mặt tôi."}},
            {"coord": "B1", "character": {"name": "Bình", "profession": "Soát vé"}, "status": Status.CRIMINAL, "initially_revealed": False, "clue": {"id": "C_B1", "type": "FLAVOR", "params": {}, "region": None, "description": "Người bán nước chỉ có một loại là nước. Khách vẫn hỏi có loại khác không."}},
            {"coord": "C1", "character": {"name": "Chi", "profession": "Thợ máy"}, "status": Status.INNOCENT, "initially_revealed": False, "clue": {"id": "C_C1", "type": "FLAVOR", "params": {}, "region": None, "description": "Thợ máy gõ vào bánh xe rồi gật gù. Tôi cũng gõ thử, bánh xe không gật."}},
            {"coord": "D1", "character": {"name": "Dũng", "profession": "Hành khách"}, "status": Status.CRIMINAL, "initially_revealed": True, "clue": {"id": "C_D1", "type": "COMPOUND", "params": {"parts": [{"type": "FACT", "params": {"status": Status.INNOCENT}, "region": ("cells", ["C5"])}, {"type": "EXACTLY", "params": {"status": Status.INNOCENT, "k": 4}, "region": ("edges", None)}]}, "region": None, "description": "Win là một trong 4 Innocent ở rìa."}},
            {"coord": "E1", "character": {"name": "Én", "profession": "Bán nước"}, "status": Status.CRIMINAL, "initially_revealed": False, "clue": {"id": "C_E1", "type": "PARITY", "params": {"status": Status.CRIMINAL, "odd": True}, "region": ("between", ["A4", "A1"]), "description": "Số Criminal nằm giữa Phương và An là số lẻ."}},
            {"coord": "A2", "character": {"name": "Phi", "profession": "Soát vé"}, "status": Status.INNOCENT, "initially_revealed": False, "clue": {"id": "C_A2", "type": "EXACTLY", "params": {"status": Status.CRIMINAL, "k": 2}, "region": ("left", "C1"), "description": "Có đúng 2 Criminal ở bên trái Chi."}},
            {"coord": "B2", "character": {"name": "Giang", "profession": "Nhân viên ga"}, "status": Status.CRIMINAL, "initially_revealed": False, "clue": {"id": "C_B2", "type": "FLAVOR", "params": {}, "region": None, "description": "Còi tàu kéo dài đúng một hơi. Tôi nín thở theo và thua."}},
            {"coord": "C2", "character": {"name": "Huy", "profession": "Soát vé"}, "status": Status.INNOCENT, "initially_revealed": False, "clue": {"id": "C_C2", "type": "EXACTLY", "params": {"status": Status.CRIMINAL, "k": 3}, "region": ("neighbors", "E5"), "description": "Yến có đúng 3 Criminal hàng xóm."}},
            {"coord": "D2", "character": {"name": "Im", "profession": "Hành khách"}, "status": Status.CRIMINAL, "initially_revealed": False, "clue": {"id": "C_D2", "type": "PARITY", "params": {"status": Status.CRIMINAL, "odd": True}, "region": ("col", "A"), "description": "Số Criminal ở cột A là số lẻ."}},
            {"coord": "E2", "character": {"name": "Jin", "profession": "Bán nước"}, "status": Status.CRIMINAL, "initially_revealed": False, "clue": {"id": "C_E2", "type": "EXACTLY", "params": {"status": Status.INNOCENT, "k": 2}, "region": ("neighbors", "C2"), "description": "Huy có đúng 2 Innocent hàng xóm."}},
            {"coord": "A3", "character": {"name": "Khoa", "profession": "Bán nước"}, "status": Status.CRIMINAL, "initially_revealed": False, "clue": {"id": "C_A3", "type": "FLAVOR", "params": {}, "region": None, "description": "Soát vé nhìn tấm vé của tôi rất kỹ. Tôi nhìn lại rất kỹ cho công bằng."}},
            {"coord": "B3", "character": {"name": "Linh", "profession": "Hành khách"}, "status": Status.INNOCENT, "initially_revealed": False, "clue": {"id": "C_B3", "type": "FLAVOR", "params": {}, "region": None, "description": "Một cụ bà mang theo cả giỏ gà lên toa. Gà ngồi ghế, cụ đứng."}},
            {"coord": "C3", "character": {"name": "Mai", "profession": "Nhân viên ga"}, "status": Status.CRIMINAL, "initially_revealed": False, "clue": {"id": "C_C3", "type": "FLAVOR", "params": {}, "region": None, "description": "Chuyến tàu chậm mười phút. Ai cũng bảo nó đang đi dạo."}},
            {"coord": "D3", "character": {"name": "Nam", "profession": "Bán nước"}, "status": Status.CRIMINAL, "initially_revealed": False, "clue": {"id": "C_D3", "type": "FLAVOR", "params": {}, "region": None, "description": "Ai cũng cầm một cái bánh mì. Cả sân ga thơm như một tiệm bánh dài."}},
            {"coord": "E3", "character": {"name": "Oanh", "profession": "Hành khách"}, "status": Status.CRIMINAL, "initially_revealed": False, "clue": {"id": "C_E3", "type": "COMPOUND", "params": {"parts": [{"type": "EXACTLY", "params": {"status": Status.INNOCENT, "k": 4}, "region": ("neighbors", "B2")}, {"type": "EXACTLY", "params": {"status": Status.INNOCENT, "k": 1}, "region": ("intersect", [("neighbors", "B2"), ("neighbors", "A2")])}]}, "region": None, "description": "Chỉ 1 trong 4 Innocent xung quanh Giang là hàng xóm của Phi."}},
            {"coord": "A4", "character": {"name": "Phương", "profession": "Soát vé"}, "status": Status.CRIMINAL, "initially_revealed": False, "clue": {"id": "C_A4", "type": "FLAVOR", "params": {}, "region": None, "description": "Chuyến cuối cùng đến đúng giờ. Cả ga ngạc nhiên, riêng tàu thì hơi tự đắc."}},
            {"coord": "B4", "character": {"name": "Quân", "profession": "Hành khách"}, "status": Status.CRIMINAL, "initially_revealed": False, "clue": {"id": "C_B4", "type": "COMPARE", "params": {"status": Status.INNOCENT, "op": "more"}, "region": ("cells", ["B1", "E2"]), "description": "Bình có nhiều Innocent hàng xóm hơn Jin."}},
            {"coord": "C4", "character": {"name": "Rạng", "profession": "Hành khách"}, "status": Status.INNOCENT, "initially_revealed": False, "clue": {"id": "C_C4", "type": "FLAVOR", "params": {}, "region": None, "description": "Hành khách ngủ gật đến ga cuối rồi tỉnh dậy ở ga đầu. Tàu chẳng ai trách."}},
            {"coord": "D4", "character": {"name": "Sơn", "profession": "Thợ máy"}, "status": Status.CRIMINAL, "initially_revealed": False, "clue": {"id": "C_D4", "type": "COMPARE", "params": {"status": Status.CRIMINAL, "op": "equal"}, "region": ("cells", ["D5", "D1"]), "description": "Xuân và Dũng có số Criminal hàng xóm bằng nhau."}},
            {"coord": "E4", "character": {"name": "Tuấn", "profession": "Hành khách"}, "status": Status.CRIMINAL, "initially_revealed": False, "clue": {"id": "C_E4", "type": "FLAVOR", "params": {}, "region": None, "description": "Đường ray chạy thẳng đến chân trời. Tôi hy vọng chân trời có ga."}},
            {"coord": "A5", "character": {"name": "Uyên", "profession": "Hành khách"}, "status": Status.INNOCENT, "initially_revealed": False, "clue": {"id": "C_A5", "type": "PARITY", "params": {"status": Status.INNOCENT, "odd": True}, "region": ("neighbors", "C3"), "description": "Số Innocent xung quanh Mai là số lẻ."}},
            {"coord": "B5", "character": {"name": "Việt", "profession": "Nhân viên ga"}, "status": Status.CRIMINAL, "initially_revealed": False, "clue": {"id": "C_B5", "type": "FLAVOR", "params": {}, "region": None, "description": "Con mèo ở ga biết giờ tàu chính xác hơn bảng giờ. Nó chỉ không chịu nói."}},
            {"coord": "C5", "character": {"name": "Win", "profession": "Bán nước"}, "status": Status.INNOCENT, "initially_revealed": False, "clue": {"id": "C_C5", "type": "COMPOUND", "params": {"parts": [{"type": "EXACTLY", "params": {"status": Status.CRIMINAL, "k": 4}, "region": ("row", 3)}, {"type": "EXACTLY", "params": {"status": Status.CRIMINAL, "k": 1}, "region": ("intersect", [("row", 3), ("neighbors", "A4")])}]}, "region": None, "description": "Chỉ 1 trong 4 Criminal ở hàng 3 là hàng xóm của Phương."}},
            {"coord": "D5", "character": {"name": "Xuân", "profession": "Hành khách"}, "status": Status.CRIMINAL, "initially_revealed": False, "clue": {"id": "C_D5", "type": "FLAVOR", "params": {}, "region": None, "description": "Cái loa thông báo nói gì tôi cũng gật đầu. Gật đầu rẻ hơn hỏi lại."}},
            {"coord": "E5", "character": {"name": "Yến", "profession": "Thợ máy"}, "status": Status.CRIMINAL, "initially_revealed": False, "clue": {"id": "C_E5", "type": "COMPARE", "params": {"status": Status.INNOCENT, "op": "equal"}, "region": ("cells", ["D3", "A3"]), "description": "Nam và Khoa có số Innocent hàng xóm bằng nhau."}},
        ]
    }


NEW_LEVELS = [
    get_level_10_3x3(),
    get_level_11_4x4(),
    get_level_12_5x5(),
    get_level_13_3x3(),
    get_level_14_3x3(),
    get_level_15_4x4(),
    get_level_16_4x4(),
    get_level_17_5x5(),
    get_level_18_5x5(),
    get_level_19_3x3(),
    get_level_20_3x3(),
    get_level_21_4x4(),
    get_level_22_4x4(),
    get_level_23_5x5(),
    get_level_24_5x5(),
    get_level_25_3x3(),
    get_level_26_3x3(),
    get_level_27_4x4(),
    get_level_28_4x4(),
    get_level_29_5x5(),
    get_level_30_5x5(),
]

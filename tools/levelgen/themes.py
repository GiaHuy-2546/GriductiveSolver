"""Vietnamese names (one per initial A..Y, row-major alphabetical like the original) and flavor themes.
Each theme: one running prop, 4-5 professions, deadpan first-person flavor lines (2 short sentences, no information)."""

NAMES = {
    "A": ["An", "Anh", "Ánh"], "B": ["Bình", "Bảo", "Bích"], "C": ["Chi", "Châu", "Cường"], "D": ["Dũng", "Dung", "Duy"],
    "E": ["Én", "Ếch", "Em"], "F": ["Fi", "Fin", "Frank"], "G": ["Giang", "Gấm", "Gia"], "H": ["Huy", "Hoa", "Hà"],
    "I": ["Im", "Ích", "Ivy"], "J": ["Jin", "Jun", "Jade"], "K": ["Khoa", "Kiên", "Khánh"], "L": ["Linh", "Lan", "Long"],
    "M": ["Mai", "Minh", "Mỹ"], "N": ["Nam", "Nga", "Nhi"], "O": ["Oanh", "Ốc", "Orla"], "P": ["Phương", "Phúc", "Phi"],
    "Q": ["Quân", "Quỳnh", "Quang"], "R": ["Rạng", "Rin", "Rô"], "S": ["Sơn", "Sương", "Sao"], "T": ["Tuấn", "Thảo", "Trang"],
    "U": ["Uyên", "Út", "Uy"], "V": ["Việt", "Vy", "Vân"], "W": ["Win", "Wan", "Wendy"], "X": ["Xuân", "Xoài", "Xíu"],
    "Y": ["Yến", "Yên", "Ý"],
}

THEMES = {
    "cho_noi": {
        "title": "Chợ nổi mất lái", "title_en": "The Runaway Melon Boat",
        "profs": ["Lái đò", "Bán dưa", "Chèo xuồng", "Thợ vá", "Cân hàng"],
        "lines": [
            "Chiếc thuyền dưa hấu tự trôi ra giữa sông. Tôi nghĩ nó muốn đi du lịch.",
            "Tôi vá lại mái chèo. Con thuyền vẫn quyết định đi theo ý nó.",
            "Dưa hấu chín đều, chỉ có người trông dưa là chưa chín chắn.",
            "Tôi cân dưa cho cả chợ. Riêng chiếc thuyền kia thì nặng hơn cả lời hứa.",
            "Có người rao 'dưa ngọt lịm' từ xa. Con thuyền nghe thấy và bỏ chạy.",
            "Tôi chèo xuồng đuổi theo ba vòng. Dưa vẫn không chịu quay lại.",
            "Sương sớm phủ kín mặt sông. Chiếc thuyền biến mất đúng lúc tôi chớp mắt.",
            "Tôi buộc dây rất chắc. Có lẽ sợi dây cũng thích đi chơi.",
            "Bà bán bún nói đã thấy thuyền dưa rẽ trái. Sông này làm gì có ngã rẽ.",
            "Tôi đặt hai quả dưa lên cân để giữ bình tĩnh. Cân nghiêng về phía lo lắng.",
            "Con thuyền để lại một vệt vỏ dưa dài. Tôi coi đó là dấu chỉ đường.",
            "Cả chợ đứng lặng nhìn thuyền dưa trôi. Đây là lần yên tĩnh nhất trong năm.",
            "Tôi hỏi con vịt có thấy gì không. Nó quay đi, rất khả nghi.",
        ],
    },
}

from tools.levelgen.themes_more import MORE as _MORE  # noqa: E402
THEMES.update(_MORE)
from tools.levelgen.themes_night import NIGHT as _NIGHT  # noqa: E402
THEMES.update(_NIGHT)

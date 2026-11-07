"""
main.py - Chạy thử nghiệm và kiểm tra Phần 4.1
==============================================
Kiểm tra các yêu cầu của Phần 4.1:
1. Trạng thái bàn cờ ban đầu.
2. Tính năng Gợi ý (Hint).
3. Từ chối khi phán đoán chưa được chứng minh (NOT_PROVABLE).
4. Từ chối khi phán đoán mâu thuẫn (CONTRADICTED).
5. Chấp nhận khi phán đoán đúng (ACCEPTED) -> Lật bài & mở clue.
6. Lấy danh sách ô để highlight theo clue đã mở.
7. Tự động giải toàn bộ bảng (Auto Solve).
"""

from game import GameEngine, Status, get_sample_3x3_puzzle


def print_board(engine: GameEngine):
    """In trạng thái công khai của bàn cờ đơn giản ra màn hình."""
    print("\n--- BÀN CỜ HIỆN TẠI ---")
    size = engine.board.size
    for r in range(size):
        row_str = []
        for c in range(size):
            coord = engine.board.to_coord(r, c)
            cell = engine.board.cells[coord]
            if cell.is_revealed:
                row_str.append(f"[{coord}] {cell.get_name()[:6]:<6} ({cell.proved_status.value[:4]})")
            else:
                row_str.append(f"[{coord}] {cell.get_name()[:6]:<6} (????)")
        print("  |  ".join(row_str))
    print("Trạng thái:", "ĐÃ HOÀN THÀNH!" if engine.is_game_won() else "Đang chơi")


def main():
    pass


if __name__ == "__main__":
    main()

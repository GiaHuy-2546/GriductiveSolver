# Griductive Solver — Phá Án Lưới Logic 🔍🕵️‍♂️

**Griductive Solver** là một trò chơi giải đố suy diễn logic trên lưới tọa độ ($N \times N$), trong đó người chơi đóng vai thám tử để xác định danh tính bí mật của từng nhân vật — **Tội phạm (Criminal)** hay **Vô tội (Innocent)** — hoàn toàn dựa trên **suy luận logic mệnh đề (Propositional Logic)**, **mã hóa CNF** và thuật toán giải SAT **DPLL**, tuyệt đối không đoán mò (*No-guess deduction*).

Dự án được xây dựng theo yêu cầu Đồ án 2 môn **Cơ sở Trí tuệ Nhân tạo (CSC14003)** — Khoa Công nghệ Thông tin, Trường Đại học Khoa học Tự nhiên, ĐHQG-HCM.

---

## 🎯 Gameplay & Luật chơi

1. **Bàn cờ $N \times N$:** Trò chơi hỗ trợ các kích thước:
   - **Màn 1: Tân binh (3x3 - 9 cư dân):** Làm quen với mạng lưới manh mối cơ bản.
   - **Màn 2: Thám tử tập sự (4x4 - 16 nghi phạm):** Mạng lưới ràng buộc phức tạp hơn.
   - **Màn 3: Đại án thành phố (5x5 - 25 nghi phạm):** Bàn lớn nhất, bao trùm cả thành phố.
   - Có 30 màn: 9 màn Basic/Easy ban đầu (id 1-9, `backend/levels/classic.py`) và 21 màn **kiểu game gốc** (id 10-30, `backend/levels/campaign.py`): 3x3, 4x4, 5x5 × 4 bậc: Easy (id 10-12), Medium (13-18), Hard (19-24, giống thứ Sáu/Bảy của game gốc), Nightmare (25-30, giống Chủ nhật: nhiều tội phạm ~65-80%, bước suy luận rộng, vẫn nhẹ). Mỗi màn chỉ có **1 thẻ mở sẵn** (có manh mối thật), khoảng 45-50% thẻ là *chuyện phiếm* (không có thông tin), mọi nhân vật có **nghề nghiệp**, manh mối viết theo mẫu câu của game gốc (hàng xóm, hàng/cột, giữa, nằm cạnh, chẵn/lẻ, 'chỉ một trong…', chung hàng xóm…), mỗi màn một chủ đề chuyện phiếm. Độ khó đo bằng `backend.level_check.hardness()`.
2. **Quy tắc lật bài:**
   - Ban đầu chỉ có 1 vài thẻ bài được lật ngửa công khai (`Public Knowledge Base`). Các thẻ còn lại đều úp mặt.
   - Người chơi chọn một thẻ chưa mở và đưa ra phán đoán: **TỘI PHẠM** hoặc **VÔ TỘI**.
   - **Chấp nhận (`ACCEPTED`):** Nếu phán đoán được chứng minh là hệ quả logic tất yếu ($KB \models C_i$ hoặc $KB \models \neg C_i$), thẻ bài sẽ lật mở sang mặt sau, công bố hồ sơ và mở khóa manh mối mới của nhân vật đó.
   - **Từ chối:** Nếu phán đoán chưa đủ căn cứ chứng minh (`NOT_PROVABLE`) hoặc bị mâu thuẫn (`CONTRADICTED`), hệ thống sẽ rung thẻ cảnh báo và giữ nguyên trạng thái bàn cờ (tuyệt đối không cho phép đoán mò).
3. **Mọi manh mối đã mở đều là sự thật** bất kể trạng thái của người sở hữu manh mối (đây không phải câu đố hiệp sĩ/kẻ nói dối).

---

## 🏛️ Kiến trúc hệ thống (Phần 4.1)

Kiến trúc phân tách rành mạch hai vai trò độc lập theo đúng đặc tả:

```
┌─────────────────────────────────────────────────────────────┐
│                        GAME ENGINE                          │
│  - Lưu giữ toàn bộ câu đố, đáp án ẩn và các thẻ chưa lật    │
│  - Tiếp nhận phán đoán từ người chơi                        │
│  - Xác thực kết quả thông qua Logic Agent                   │
│  - Điều khiển trò chơi: Load, Restart, Lật bài              │
└──────────────────────────────┬──────────────────────────────┘
                               │ Yêu cầu truy vấn
                               ▼
┌─────────────────────────────────────────────────────────────┐
│                        LOGIC AGENT                          │
│  - CHỈ NHẬN TRI THỨC CÔNG KHAI (Revealed clues & statuses)  │
│  - KHÔNG BAO GIỜ nhìn trộm đáp án ẩn hay manh mối chưa lật  │
│  - Mã hóa các Clue sang dạng chuẩn hội CNF (CNFEncoder)     │
│  - Sử dụng thuật toán giải SAT DPLL để suy diễn:             │
│      + KB ∧ ¬C_i is UNSAT  ==>  Bắt buộc CRIMINAL           │
│      + KB ∧ C_i is UNSAT   ==>  Bắt buộc INNOCENT           │
│      + Cả 2 đều SAT        ==>  Chưa thể suy diễn (UNKNOWN) │
│  - Cung cấp tính năng Gợi ý (Hint) và Tự động giải          │
└─────────────────────────────────────────────────────────────┘
```

---

## ✨ Điểm nổi bật của Giao diện (React + Vite)

- 🎴 **Thẻ bài xúc giác bo góc sang trọng:** Bo góc mượt mà (`22px`), mặt trước là giấy trắng kem vintage (`Warm Parchment`), mặt sau đổi màu sống động theo hồ sơ — **Xanh ngọc** cho Vô tội và **Đỏ thắm** cho Tội phạm.
- 🔄 **Hiệu ứng lật bài 3D chuẩn xác:** Thẻ chỉ lật mở 3D khi người chơi đưa ra phán đoán đúng; khi bấm vào thẻ đã mở để soi manh mối, thẻ chỉ dãn nở nhẹ nhàng (`gentle pulse`) kèm highlight vùng tác động mà không lật lại.
- 💡 **Popup Manh Mối Thông Minh:** Nút **Gợi ý** mở popup giải thích rõ ràng căn cứ suy luận logic mà không ép người chơi phải mở sẵn bảng chọn phán đoán.
- 🏆 **Chế độ xem lại bàn cờ sau chiến thắng:** Khi phá án thành công, người chơi có thể bấm *"Xem lại đáp án"* để thoải mái khám phá bàn cờ, sau đó bấm *"Qua màn tiếp theo"* bất cứ lúc nào.
- 🎨 **Bộ 25 Avatar độc bản từ A đến Y:** Chuẩn hóa 25 nhân vật cố định theo bảng chữ cái (Alice, Bob, Clara, David, ..., Xander, Yara) kèm vector fallback sắc nét.
- 🌓 **Đầy đủ Light/Dark Theme & Âm thanh Web Audio API:** Chuyển đổi giao diện Sáng / Tối và song ngữ Việt / Anh tức thì.

---

## 📁 Cấu trúc thư mục

```
GriductiveSolver/
├── backend/                  # Cốt lõi logic AI, Game Engine & Dữ liệu màn chơi
│   ├── components/           # Board, Cell, Character, Clue, Status
│   ├── levels/               # Thư viện 30 màn chơi (classic.py: 1-9, campaign.py: 10-30)
│   ├── cnf_encoder.py        # Chuyển đổi các dạng Clue sang CNF clauses
│   ├── game.py               # GameEngine (Phần 4.1) & LogicAgent: phân loại, trace, lý do dừng (Phần 4.4)
│   ├── solver.py             # Thuật toán giải SAT DPLL, Vương Hạo, heuristic & suy diễn hệ quả
│   └── level_check.py        # Kiểm tra màn chơi: hợp lệ, đáp án duy nhất, giải được không đoán mò
├── frontend/                 # Giao diện người dùng Web (React + Vite + TS)
│   ├── public/avatars/       # 25 ảnh đại diện nhân vật chất lượng cao
│   ├── src/
│   │   ├── components/       # FlipCard, CharacterCard, HintModal, WinModal, MainMenu...
│   │   ├── hooks/            # useTimer, âm thanh Web Audio API
│   │   ├── styles/           # Design tokens, màu sắc light/dark
│   │   └── App.tsx           # Luồng ứng dụng chính
│   └── vercel.json           # Cấu hình rewrite cho Vercel SPA
├── experiments/              # Bộ thực nghiệm & Benchmark tự động (Phần 4.5)
│   ├── benchmark_puzzles.py  # 12 câu đố benchmark chuẩn (5x 3x3, 5x 4x4, 2x 5x5 stress cases)
│   ├── run_experiments.py    # Runner thực nghiệm đo 6 nhóm chỉ số và ma trận so sánh
│   └── results/              # Kết quả thực nghiệm (.csv)
├── tests/                    # pytest: encoder, DPLL, Logic Agent, kiểm tra tham số clue
├── main.py                   # Khởi chạy nhanh toàn bộ game trên máy cá nhân (Backend + Frontend)
├── server.py                 # FastAPI Web Server REST API
├── requirements.txt          # Thư viện Python phụ thuộc
├── requirements-dev.txt      # Thư viện chạy test (pytest)
├── DEPLOYMENT.md             # Hướng dẫn chi tiết triển khai Render & Vercel
└── README.md                 # Tài liệu giới thiệu dự án
```

---

## 🚀 Hướng dẫn Cài đặt & Chạy cục bộ (Local)

### Cách 1: Chạy nhanh toàn bộ game bằng 1 lệnh
```bash
pip install -r requirements.txt
python main.py
```
> Tự động cài dependencies frontend (nếu thiếu), khởi động Backend (`http://127.0.0.1:8000`) + Frontend (`http://localhost:5173`) và mở trình duyệt để chơi ngay.

### Cách 2: Chạy tách riêng Backend & Frontend
#### 1. Khởi động Backend Python (Cổng 8000)
Mở một Terminal tại thư mục gốc:
```bash
# Cài đặt thư viện phụ thuộc
pip install -r requirements.txt

# Khởi động server API
python server.py
```
> Server API sẵn sàng tại: `http://localhost:8000`  
> Tài liệu Swagger UI: `http://localhost:8000/docs`

#### 2. Khởi động Frontend React (Cổng 5173)
Mở một Terminal thứ hai:
```bash
cd frontend
npm install
npm run dev
```
> Mở trình duyệt tại: `http://localhost:5173` để trải nghiệm trò chơi!

---

## 🧠 Logic Agent, kiểm tra màn chơi & test (Phần 4.2 – 4.4)

```bash
# Demo dòng lệnh: uniqueness, phân loại ô, hint, trace từng bước, lý do dừng, chỉ số
python main.py --cli                  # level_1_3x3
python main.py --cli level_3_5x5 --wave --heuristic moms

# Kiểm tra màn chơi (mã thoát 1 nếu có màn không đạt); --bench thêm puzzle benchmark
python -m backend.level_check --bench

# Test
pip install -r requirements-dev.txt
python -m pytest tests -q
```

- **Mã hóa CNF:** `CNFEncoder.validate_clue` và `Board.resolve_region` kiểm tra tham số (`k`, status, số ô) và vùng
  tham chiếu, ném `ClueValidationError` kèm id clue; puzzle lỗi bị từ chối ngay khi nạp.
- **Logic Agent:** `LogicAgent.classify_all()` phân loại mọi ô úp (CRIMINAL / INNOCENT / UNKNOWN), `run()` chỉ chọn verdict
  bị ép buộc, ghi `StepTrace` (clue dùng, 2 truy vấn SAT, verdict, clue mới) và trả `StopReason`:
  `SOLVED` / `STUCK` / `CONTRADICTION`. Hint chỉ ra đúng tập clue tối thiểu giúp suy ra ô đó.
- **API bổ sung:** `/api/auto-solve` trả thêm `trace`, `stop_reason`; `/api/hint` trả thêm `clue_ids`,
  `highlight_cells`; `GET /api/classify` trả phân loại mọi ô úp; `/api/compare` so sánh DPLL và Vương Hạo.

---

## 📊 Thực nghiệm & Đánh giá Hệ thống (Phần 4.5)

Hệ thống cung cấp bộ đo kiểm tự động đánh giá toàn diện trên 12 câu đố chuẩn hóa (5 câu 3x3, 5 câu 4x4, 2 câu 5x5 stress tests) và hỗ trợ mở rộng sang toàn bộ màn chơi chính thức:

```bash
# Chạy toàn bộ ma trận so sánh (DPLL min_var, DPLL MOMs, Vương Hạo, Step vs Wave mode):
python experiments/run_experiments.py --all-comparisons

# Chạy một cấu hình cụ thể:
python experiments/run_experiments.py --algorithm vuong_hao --mode step
python experiments/run_experiments.py --algorithm moms --mode wave

# Chạy trên toàn bộ màn chơi chính thức (Level 1..24):
python experiments/run_experiments.py --suite levels --all-comparisons
```

### 6 Nhóm chỉ số bắt buộc được thu thập:
1. **Số biến mệnh đề:** Biến chính (`primary_vars`), biến phụ (`aux_vars`) và tổng số biến (`total_vars`).
2. **Số mệnh đề CNF:** Ban đầu (`initial_clauses`), kết thúc (`final_clauses`) và trung bình (`avg_clauses`).
3. **Số lần gọi SAT solver:** `sat_calls` (được tối ưu hóa mạnh mẽ nhờ cơ chế *Witness Model Caching*).
4. **Thao tác nội tại:** Phân nhánh (`decisions`), lan truyền đơn vị (`propagations`), quay lui (`backtracks`).
5. **Động lực suy diễn:** Số bước suy diễn (`deduction_steps`) và số đợt lật thẻ (`reveal_waves`).
6. **Thời gian thực thi:** Thời gian DPLL/Solver (`solver_runtime_ms`) và tổng thời gian logic (`total_runtime_ms`).

Kết quả xuất tự động ra thư mục `experiments/results/`:
- `baseline_step.csv`: Cấu hình cơ sở (DPLL min_var + step-by-step).
- `heuristic_moms.csv`: Heuristic chọn biến MOMs.
- `mode_wave.csv`: Chế độ lật bài theo đợt (reveal waves).
- `algo_vuong_hao.csv`: Thuật giải Vương Hạo (Wang's algorithm / Sequent Calculus).
- `algo_vuong_hao_wave.csv`: Thuật giải Vương Hạo chế độ đợt.
- `all_comparisons.csv`: Hợp nhất toàn bộ ma trận so sánh.

---

## 🌐 Hướng dẫn Triển khai (Deploy)

Dự án đã được cấu hình tối ưu để triển khai trực tuyến hoàn toàn miễn phí:
- **Backend:** Triển khai lên **Render** (Python Web Service) với lệnh chạy:
  `uvicorn server:app --host 0.0.0.0 --port $PORT`
- **Frontend:** Triển khai lên **Vercel** (Vite Preset, Root Directory: `frontend`) kết nối với Backend thông qua biến môi trường `VITE_API_URL`.

👉 *Xem hướng dẫn từng bước chi tiết tại file [DEPLOYMENT.md](DEPLOYMENT.md).*

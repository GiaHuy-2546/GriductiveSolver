# Hướng dẫn Chạy Local & Triển khai (Deploy) Griductive

Tài liệu này hướng dẫn chi tiết cách chạy game trên máy cá nhân và deploy Frontend lên **Vercel**, Backend Python FastAPI lên **Render**.

---

## 1. Chạy thử nghiệm trên máy cục bộ (Local Development)

### Bước 1: Khởi động Backend Python FastAPI
Mở Terminal 1 tại thư mục gốc của dự án (`GriductiveSolver`):
```powershell
# Cài đặt thư viện (nếu chưa cài)
pip install -r requirements.txt

# Khởi động server API
python server.py
```
> Server sẽ chạy tại: `http://localhost:8000`  
> Tài liệu API tương tác Swagger: `http://localhost:8000/docs`

### Bước 2: Khởi động Frontend React (Vite)
Mở Terminal 2 và chuyển vào thư mục `frontend`:
```powershell
cd frontend
npm run dev
```
> Trình duyệt mở tại: `http://localhost:5173`  
> Vite đã được cấu hình proxy tự động chuyển tiếp các request `/api/*` sang `http://localhost:8000`.

---

## 2. Triển khai Backend lên Render (Miễn phí)

Render hỗ trợ triển khai ứng dụng Web Python FastAPI cực kỳ dễ dàng:

1. Đẩy code lên GitHub repository của bạn.
2. Đăng nhập vào [Render.com](https://render.com) và chọn **New +** $\rightarrow$ **Web Service**.
3. Kết nối với GitHub repository `GriductiveSolver`.
4. Điền các thông số cấu hình:
   - **Name**: `griductive-backend` (hoặc tên bạn chọn)
   - **Language**: `Python 3`
   - **Branch**: `main`
   - **Root Directory**: Để trống (hoặc `.`)
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `uvicorn server:app --host 0.0.0.0 --port $PORT`
5. Nhấn **Create Web Service**.
6. Sau khi Render deploy xong, bạn sẽ nhận được một đường link Backend URL công khai, ví dụ:
   `https://griductive-backend.onrender.com`

---

## 3. Triển khai Frontend lên Vercel

1. Đăng nhập vào [Vercel.com](https://vercel.com) và chọn **Add New...** $\rightarrow$ **Project**.
2. Chọn GitHub repository `GriductiveSolver`.
3. Trong phần cấu hình Project Settings:
   - **Framework Preset**: Chọn `Vite`.
   - **Root Directory**: Nhấn Edit và chọn thư mục `frontend`.
   - **Build Command**: `npm run build` (mặc định)
   - **Output Directory**: `dist` (mặc định)
4. Trong mục **Environment Variables** (Biến môi trường):
   - Thêm biến:
     - **Key**: `VITE_API_URL`
     - **Value**: Điền URL Backend Render bạn vừa nhận được ở mục 2, ví dụ:  
       `https://griductive-backend.onrender.com` (chú ý: không có dấu `/` ở cuối)
5. Nhấn **Deploy**.
6. Vercel sẽ tự động build và xuất bản trang web của bạn với domain dạng `https://griductive-ui.vercel.app`.

---

## 4. Các tính năng nổi bật của Giao diện
- **Hệ thống Đa Màn Chơi (3x3, 4x4, 5x5)**: Menu chọn màn trước khi chơi với 3 cấp độ:
  - *Vụ án 1 (3x3)*: Tân binh - 9 nghi phạm.
  - *Vụ án 2 (4x4)*: Thám tử tập sự - 16 nghi phạm.
  - *Vụ án 3 (5x5)*: Bậc thầy phá án - 25 nghi phạm (dựa trên Figure 1 của đề bài).
- **Tông màu giấy thám tử ấm áp (Warm Parchment Theme)**: Nền giấy vintage ấm áp, các thẻ màu ngà với viền sepia nổi khối xúc giác (thay vì màu trắng đơn điệu).
- **Popup Phán Đoán Hiện Đại (Verdict Modal)**: Chạm vào thẻ chưa mở sẽ làm mờ hậu cảnh và phóng to thẻ nghi phạm kèm 2 nút bấm Xanh (Vô tội) / Đỏ (Tội phạm) tinh tế.
- **Hiệu ứng soi manh mối (Inspect Pulse)**: Khi click vào thẻ đã mở, thẻ sẽ nở nhẹ (scale bounce) và sáng lên kèm highlight các ô liên quan mà không bị xoay lại.
- **Theme tươi sáng & Dark mode**: Hỗ trợ chuyển đổi giao diện Sáng / Tối mượt mà (tự lưu cấu hình vào LocalStorage).
- **9 Avatar AI độc bản**: Hình vẽ sắc nét cho 9 nhân vật theo từng nghề nghiệp (Cảnh sát, Bác sĩ, Thám tử, Đầu bếp, Nông dân, Phi hành gia, Luật sư, Thư ký).
- **Cơ chế lật thẻ 3D vật lý (FlipCard)**: Lật thẻ công khai khi phán đoán đúng, rung lắc cảnh báo khi đoán mò hoặc mâu thuẫn.
- **Bảng manh mối & Highlight**: Bấm vào nút "Xem ô" trên bất kỳ clue nào để highlight các ô mà clue đó tham chiếu.
- **Âm thanh tổng hợp Web Audio API**: Tự động tạo hiệu ứng âm thanh click, lật bài, phán đoán đúng/sai và nhạc thắng mà không cần tải file ngoài.
- **Đa ngôn ngữ**: Chuyển đổi linh hoạt Tiếng Việt $\leftrightarrow$ English trong Menu Cài đặt.

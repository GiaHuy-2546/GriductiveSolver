# Hướng dẫn Triển khai (Deploy) Griductive lên Render & Vercel

Dự án gồm 2 phần độc lập:
- **Backend (Python FastAPI):** Triển khai lên **Render** (Web Service miễn phí).
- **Frontend (React + Vite):** Triển khai lên **Vercel** (Static Site CDN miễn phí).

Hai phần này liên kết với nhau qua biến môi trường `VITE_API_URL`.

---

## Bước 0: Đẩy code mới nhất lên GitHub

Mở terminal tại thư mục gốc của dự án (`GriductiveSolver`):
```bash
git add .
git commit -m "feat: complete UI and prepare deployment"
git push origin main
```

---

## Bước 1: Deploy Backend lên Render

1. Truy cập [render.com](https://render.com) và đăng nhập (bằng tài khoản GitHub).
2. Tại Dashboard, nhấn nút **New +** $\rightarrow$ chọn **Web Service**.
3. Chọn mục **Build and deploy from a Git repository** $\rightarrow$ chọn repository `GriductiveSolver` của bạn (nếu chưa thấy, nhấn *Configure account* để cấp quyền truy cập repository).
4. Điền các trường thông tin cấu hình như sau:
   - **Name:** `griductive-api` (hoặc tên tùy thích)
   - **Region:** Chọn `Singapore` (gần Việt Nam nhất, tốc độ nhanh nhất)
   - **Branch:** `main`
   - **Root Directory:** Để trống (mặc định là thư mục gốc)
   - **Runtime:** `Python 3`
   - **Build Command:**
     ```bash
     pip install -r requirements.txt
     ```
   - **Start Command:**
     ```bash
     uvicorn server:app --host 0.0.0.0 --port $PORT
     ```
   - **Instance Type:** Chọn **Free** ($0/tháng).
5. Nhấn **Deploy Web Service** ở cuối trang.
6. Chờ Render build và khởi động server (khoảng 1 - 2 phút). Khi thấy trạng thái **Live**, bạn sẽ có đường link Backend công khai ở ngay dưới tên service, ví dụ:
   ```
   https://griductive-api.onrender.com
   ```
   *(Hãy sao chép link này để dùng ở Bước 2).*

> **Lưu ý về Render gói Free:** Sau 15 phút không có lượt truy cập, Render sẽ tạm đưa server vào chế độ ngủ (sleep). Khi bạn mở web lần đầu, server sẽ mất khoảng 30 - 50 giây để khởi động lại. Giao diện game đã có sẵn thông báo kết nối và nút **"Thử lại"** tự động nhận diện khi server thức dậy.

---

## Bước 2: Deploy Frontend lên Vercel

1. Truy cập [vercel.com](https://vercel.com) và đăng nhập (bằng GitHub).
2. Tại trang quản trị, nhấn **Add New...** $\rightarrow$ chọn **Project**.
3. Tìm và nhấn **Import** ở repository `GriductiveSolver`.
4. Cấu hình Project:
   - **Framework Preset:** Chọn **Vite**.
   - **Root Directory:** Nhấn nút **Edit** bên cạnh và chọn thư mục **`frontend`** $\rightarrow$ bấm **Continue**.
   - **Build Command:** `npm run build` (mặc định)
   - **Output Directory:** `dist` (mặc định)
5. **Thêm Biến Môi Trường (Rất quan trọng):**
   - Mở mục **Environment Variables**:
     - **Key:** `VITE_API_URL`
     - **Value:** Dán link Render bạn vừa nhận được ở Bước 1 (Ví dụ: `https://griductive-api.onrender.com` — **chú ý: KHÔNG có dấu gạch chéo `/` ở cuối**).
   - Nhấn **Add**.
6. Nhấn **Deploy**.
7. Vercel sẽ tự động cài đặt và build trang web trong ~30 giây. Khi xong, bạn nhấn **Continue to Dashboard** hoặc bấm vào ảnh chụp màn hình để mở đường link web chính thức (dạng `https://griductive-ui.vercel.app`).

---

## Bước 3: Kiểm tra hoạt động
1. Mở trang web Vercel trên trình duyệt (hoặc trên điện thoại).
2. Bấm vào một màn chơi bất kỳ:
   - Nếu server Render đang ngủ: web sẽ hiện banner vàng/đỏ báo đang kết nối backend. Chờ khoảng 30s rồi bấm nút **"Thử lại"** (Retry) trên màn hình.
   - Khi kết nối thành công: toàn bộ 25 thẻ nghi phạm, ảnh đại diện, chức năng lật bài, gợi ý và giải tự động sẽ hoạt động mượt mà!

# Hướng dẫn Deploy Sagedawn Miễn Phí (Từ A đến Z trong ~10 phút)

Tài liệu này hướng dẫn từng bước click chuột để đưa nền tảng **Sagedawn** (Frontend React/Vite PWA + Backend FastAPI + PostgreSQL + Lưu trữ tệp + Google OAuth 2.0) lên mạng hoàn toàn **miễn phí** với kiến trúc tối ưu:

| Thành phần | Dịch vụ miễn phí | Vai trò |
| --- | --- | --- |
| **Mã nguồn** | GitHub | Lưu trữ code và kích hoạt deploy tự động |
| **Database** | **Neon** (PostgreSQL) | Lưu 97 bài học (865 câu trắc nghiệm), tiến độ từng user, 12 đề thi, streak, cộng đồng (`sslmode=require`) |
| **Lưu trữ tệp** *(tùy chọn)* | **Cloudflare R2** | Lưu vĩnh viễn ảnh/PDF upload (10 GB miễn phí; bỏ qua sẽ fallback `/uploads`) |
| **Đăng nhập** | **Google Cloud Console** | OAuth 2.0 một chạm cho học sinh & giáo viên |
| **Backend API** | **Render** (Docker Web Service) | Chạy FastAPI, tự động chạy Alembic migration & seed dữ liệu |
| **Frontend PWA** | **Vercel** | Host giao diện React/Vite + PWA tốc độ cao |

> **Tên miền mặc định (ví dụ) trong hướng dẫn:**
> - Frontend (Vercel): `https://sagedawn-edu.vercel.app`
> - Backend (Render): `https://sagedawn.onrender.com`
> *(Đây là tên miền minh họa — hãy thay bằng đúng domain Vercel chính thức và URL Render thực tế của bạn ở Bước 4, Bước 5, Bước 6 và Bước 7.)*

---

## Bước 1: Chuẩn bị & Đẩy mã nguồn lên GitHub (~1–2 phút)

1. Tạo một repository mới (Public hoặc Private đều được) trên **GitHub**:
   - Truy cập [github.com/new](https://github.com/new).
   - Đặt **Repository name** là `sagedawn` -> bấm **Create repository**.
2. Đẩy mã nguồn từ thư mục dự án lên GitHub bằng **1 trong 2 cách**:

   - **Cách A — Dùng GitHub Desktop (khuyên dùng cho người mới):**
     1. Mở **GitHub Desktop** -> chọn **File** -> **Add local repository...** -> trỏ tới thư mục dự án Sagedawn trên máy bạn.
     2. Nhập tóm tắt commit (ví dụ: `Initial commit Sagedawn`) -> bấm **Commit to main**.
     3. Bấm **Publish repository** -> chọn đúng tên repo vừa tạo trên GitHub -> **Publish**.

   - **Cách B — Dùng Terminal / PowerShell:**
     ```powershell
     cd "<duong-dan-toi-thu-muc-du-an-sagedawn>"
     git init
     git add .
     git commit -m "Sagedawn ready for production deploy"
     git branch -M main
     git remote add origin https://github.com/<ten-github-cua-ban>/sagedawn.git
     git push -u origin main
     ```

> **Lưu ý an toàn:** Dự án đã cấu hình sẵn `.gitignore` để **không** đẩy file `.env` cá nhân, database SQLite (`*.db`) hay `node_modules` lên GitHub.

---

## Bước 2: Tạo Database PostgreSQL miễn phí trên Neon (~1–2 phút)

1. Truy cập [neon.tech](https://neon.tech) -> bấm **Sign Up** (đăng nhập nhanh bằng tài khoản GitHub).
2. Tại màn hình chính, bấm **New Project**:
   - **Project name:** `sagedawn`
   - **Postgres version:** giữ mặc định (16 hoặc mới nhất)
   - **Region:** chọn khu vực gần Việt Nam nhất (ví dụ **AWS Asia Pacific (Singapore)** `ap-southeast-1`)
   - Bấm **Create project**.
3. Sau khi tạo xong, tại bảng **Connect to your database** (hoặc tab **Dashboard** -> **Connection Details**):
   - Chọn nhánh `main`, Role `neondb_owner`, Database `neondb`.
   - Bật **Connection string** -> bấm **Copy snippet**.
   - Chuỗi kết nối có dạng:
     ```text
     postgresql://neondb_owner:mat_khau_cua_ban@ep-xxxx-xxxx.ap-southeast-1.aws.neon.tech/neondb?sslmode=require
     ```
4. **Kiểm tra:** Đảm bảo cuối chuỗi có `?sslmode=require` (nếu có thêm `&channel_binding=require` vẫn dùng bình thường). Lưu lại chuỗi này để dán vào Render ở **Bước 5**.

> **Ghi chú kỹ thuật:** Backend Sagedawn (`backend/app/database.py`) tự động chuyển đổi tiền tố `postgresql://` hoặc `postgres://` sang `postgresql+psycopg2://` và bật `pool_pre_ping=True` + `pool_recycle=300` để tự nối lại êm ái khi Neon ngủ (scale-to-zero).

---

## Bước 3: *(Tùy chọn / Khuyên dùng)* Tạo Bucket lưu file trên Cloudflare R2 (~2 phút)

> **Nếu bạn muốn bỏ qua bước này:** Hệ thống sẽ tự động fallback sang chế độ lưu cục bộ (`STORAGE_PROVIDER=local`) vào thư mục `/uploads`. Tuy nhiên, trên gói **Render Free**, ổ đĩa là tạm thời (ephemeral) — mỗi lần server khởi động lại hoặc deploy mới, các file PDF/ảnh người dùng tải lên sẽ bị xóa. Vì vậy **rất khuyên dùng Cloudflare R2** (miễn phí 10 GB/tháng, miễn phí băng thông tải ra).

1. Đăng nhập [dash.cloudflare.com](https://dash.cloudflare.com) -> ở menu bên trái chọn **R2 Object Storage**.
   *(Nếu lần đầu sử dụng, Cloudflare yêu cầu kích hoạt R2 — gói Free có mức miễn phí 10 GB không tính phí trừ khi vượt ngưỡng.)*
2. Bấm **Create bucket**:
   - **Bucket name:** `sagedawn-uploads`
   - **Location:** chọn **Automatic** hoặc **Asia-Pacific (APAC)**
   - Bấm **Create bucket**.
3. **Bật đường dẫn công khai (Public URL) để người dùng xem/tải được file:**
   - Vào bucket `sagedawn-uploads` -> mở tab **Settings**.
   - Kéo xuống mục **Public Development URL** (hoặc **R2.dev subdomain**) -> bấm **Enable** -> gõ `allow` để xác nhận.
   - Copy đường dẫn công khai dạng `https://pub-xxxxxxxxxxxxxxxx.r2.dev` (không có dấu `/` ở cuối) -> đây là biến **`S3_PUBLIC_BASE_URL`**.
4. **Tạo API Key để Backend upload file lên R2:**
   - Quay lại trang chính **R2 Object Storage** -> ở cột bên phải bấm **Manage R2 API Tokens**.
   - Bấm **Create API Token**:
     - **Token name:** `sagedawn-backend`
     - **Permissions:** chọn **Object Read & Write**
     - **Specify bucket(s):** chọn **Apply to specific buckets only** -> tick `sagedawn-uploads`
     - Bấm **Create API Token**.
   - Lưu ngay 3 giá trị hiện ra (chỉ hiện 1 lần):
     - **Access Key ID** -> biến **`S3_ACCESS_KEY_ID`**
     - **Secret Access Key** -> biến **`S3_SECRET_ACCESS_KEY`**
     - **Use jurisdiction-specific endpoints for S3 clients** -> copy phần gốc URL dạng `https://<ACCOUNT_ID>.r2.cloudflarestorage.com` (**chú ý: KHÔNG kèm `/sagedawn-uploads` ở cuối**) -> biến **`S3_ENDPOINT_URL`**

---

## Bước 4: Tạo Google Cloud Console OAuth 2.0 Client ID & Secret (~2 phút)

1. Truy cập [console.cloud.google.com](https://console.cloud.google.com/) -> ở thanh trên cùng bấm **Select a project** -> **New Project** -> đặt tên `Sagedawn` -> **Create**, sau đó chọn project `Sagedawn`.
2. **Cấu hình màn hình đồng ý (OAuth consent screen):**
   - Mở menu trái (`☰`) -> **APIs & Services** -> **OAuth consent screen** *(hoặc **Google Auth Platform** -> **Overview / Branding / Audience**)*.
   - Nếu được hỏi **User Type**, chọn **External** -> bấm **Create**.
   - Điền thông tin cơ bản:
     - **App name:** `Sagedawn`
     - **User support email:** chọn Gmail của bạn
     - **Developer contact information:** nhập Gmail của bạn
     - Bấm **Save and Continue**.
   - Tại bước **Scopes**:
     - Bấm **Add or Remove Scopes**.
     - Tick chọn 3 quyền chuẩn: `openid`, `.../auth/userinfo.email`, `.../auth/userinfo.profile` (`openid, email, profile`).
     - Bấm **Update** -> **Save and Continue**.
   - Tại bước **Test users** (khi app ở chế độ *Testing*):
     - Bấm **+ Add Users** -> nhập các Gmail dùng để test (hoặc sau khi xong, vào mục **Audience / Publishing status** bấm **Publish App** để bất kỳ học sinh/giáo viên nào có tài khoản Google cũng đăng nhập được ngay).
3. **Tạo OAuth Client ID:**
   - Menu trái -> **APIs & Services** -> **Credentials** *(hoặc **Clients**)*.
   - Bấm **+ Create Credentials** -> chọn **OAuth client ID**.
   - **Application type:** chọn **Web application**.
   - **Name:** `Sagedawn Web`
   - **Authorized JavaScript origins** -> bấm **+ Add URI**, nhập:
     - `https://sagedawn-edu.vercel.app` *(thay bằng domain Vercel chính thức của bạn)*
     - *(Tùy chọn nếu muốn test Google Login trên máy cá nhân)* thêm `http://localhost:5173`
   - **Authorized redirect URIs** -> bấm **+ Add URI**, nhập:
     - `https://sagedawn-edu.vercel.app/api/auth/google/callback` *(khớp đúng domain Vercel chính thức — same-origin qua rewrite `/api/:path*` trong `frontend/vercel.json` để giữ cookie `sagedawn_oauth_state` khi Google chuyển hướng về)*
     - *(Tùy chọn nếu test local qua Vite proxy với `VITE_API_BASE_URL` trống)* thêm `http://localhost:5173/api/auth/google/callback` *(chỉ thêm `http://localhost:8000/api/auth/google/callback` / `http://127.0.0.1:8000/api/auth/google/callback` nếu gọi trực tiếp backend không qua Vite proxy)*
   - Bấm **Create**.
4. Copy **Client ID** (`GOOGLE_CLIENT_ID`) và **Client Secret** (`GOOGLE_CLIENT_SECRET`).

> **Lưu ý kiến trúc OAuth same-origin:** Vì `VITE_API_BASE_URL` bắt buộc để trống trên Vercel, trình duyệt bắt đầu đăng nhập tại `/api/auth/google/login` trên domain Vercel và backend gắn cookie host-only `sagedawn_oauth_state` lên domain đó. Do vậy `GOOGLE_REDIRECT_URI` **phải** trỏ về `https://<domain-vercel-chính-thức>/api/auth/google/callback` (nếu trỏ thẳng về `onrender.com`, cookie sẽ bị rơi và callback trả HTTP `401`). Chỉ khi chủ dự án chủ động cấu hình mô hình cross-origin riêng (đặt `VITE_API_BASE_URL` tương ứng và xử lý hạn chế third-party cookie / dùng custom same-site subdomains với `COOKIE_DOMAIN`) thì callback mới trỏ thẳng tới host backend.

---

## Bước 5: Deploy Backend FastAPI lên Render (~2 phút)

Truy cập [dashboard.render.com](https://dashboard.render.com) -> đăng nhập bằng GitHub. Bạn có thể chọn **Cách A (Blueprint)** hoặc **Cách B (Tạo tay Web Service)**:

### Cách A — Dùng Blueprint (`render.yaml` có sẵn trong repo)
1. Bấm **New +** -> chọn **Blueprint**.
2. Chọn repository `sagedawn` trên GitHub -> bấm **Connect**.
3. Đặt **Blueprint Name** (VD: `sagedawn`) -> Render sẽ đọc file `render.yaml` để cấu hình sẵn Docker (`rootDir: backend`, `dockerfilePath: ./Dockerfile`, `healthCheckPath: /api/health/ready`) và tự tạo `JWT_SECRET_KEY`.
4. Điền các biến còn thiếu (những biến có `sync: false`) theo bảng biến môi trường bên dưới -> bấm **Apply**.

### Cách B — Tạo thủ công Web Service (Khuyên dùng khi muốn kiểm soát từng biến)
1. Bấm **New +** -> chọn **Web Service**.
2. Chọn repository `sagedawn` -> bấm **Connect**.
3. Điền cấu hình dịch vụ:
   - **Name:** `sagedawn-api` *(để nhận URL `https://sagedawn.onrender.com`)*
   - **Region:** chọn **Singapore** (gần Việt Nam nhất)
   - **Branch:** `main`
   - **Root Directory:** `backend`
   - **Language / Runtime:** **Docker**
   - **Dockerfile Path:** `./Dockerfile`
   - **Instance Type:** **Free**
   - Mở mục **Advanced** -> **Health Check Path:** `/api/health/ready` *(readiness probe kiểm tra DB qua `SELECT 1`; dùng `/api/health` nếu chỉ cần kiểm tra tiến trình còn sống)*
4. Trong mục **Environment Variables**, bấm **Add Environment Variable** và nhập đầy đủ bảng sau (khớp 100% mọi key trong `render.yaml` và mọi biến backend trong `.env.example`):

| Key | Giá trị | Ghi chú |
| --- | --- | --- |
| `APP_ENV` | `production` | Bắt buộc. Kích hoạt kiểm tra bảo mật & khóa Dev Auth |
| `ENVIRONMENT` | *(không cần đặt nếu đã có `APP_ENV`)* | Tùy chọn (có trong `.env.example`, không khai báo trong `render.yaml`). Alias dự phòng khi `APP_ENV` chưa được đặt |
| `AUTO_CREATE_TABLES` | `false` | Bắt buộc. Để Alembic quản lý schema chuẩn xác |
| `DEV_AUTH_ENABLED` | `false` | Tắt đăng nhập giả lập (backend cũng tự khóa khi `APP_ENV=production`) |
| `DATABASE_URL` | `postgresql://...?sslmode=require` | Dán Connection String Neon từ **Bước 2** |
| `JWT_SECRET_KEY` | *(chuỗi bí mật dài ≥ 32 ký tự)* | Bấm nút **Generate** hoặc tự tạo chuỗi ngẫu nhiên mạnh (không dùng giá trị mặc định) |
| `JWT_ALGORITHM` | `HS256` | Mặc định |
| `ACCESS_TOKEN_EXPIRE_MINUTES` | `15` | Thời hạn Access Token (phút) |
| `REFRESH_TOKEN_EXPIRE_DAYS` | `7` | Thời hạn Refresh Token (ngày) |
| `COOKIE_SAMESITE` | `lax` | Mặc định `lax`; hoạt động cùng origin nhờ Vercel rewrite `/api/:path*` (giữ `VITE_API_BASE_URL` trống) |
| `COOKIE_SECURE` | `true` | Bắt buộc `true` trên production HTTPS (và bắt buộc nếu `COOKIE_SAMESITE=none`) |
| `COOKIE_DOMAIN` | *(để trống)* | Để trống (host-only cookie trên domain Vercel) khi dùng same-origin proxy; chỉ đặt nếu dùng custom same-site subdomains |
| `ADMIN_EMAILS` | *(VD: `admin@example.edu.vn`)* | **Bắt buộc** nếu cần bootstrap Admin (phân cách dấu phẩy `,`). Mã nguồn không còn hardcode email Super Admin — bỏ trống sẽ không có bootstrap admin; chỉ cấp `admin` qua Google OAuth (không bao giờ qua Dev Login) |
| `GOOGLE_CLIENT_ID` | *(từ Bước 4)* | Client ID của Google OAuth |
| `GOOGLE_CLIENT_SECRET` | *(từ Bước 4)* | Client Secret của Google OAuth |
| `GOOGLE_REDIRECT_URI` | `https://sagedawn-edu.vercel.app/api/auth/google/callback` | Khớp 100% **domain Vercel chính thức** + `/api/auth/google/callback` (same-origin qua rewrite `/api/:path*` trong `frontend/vercel.json` để giữ cookie `sagedawn_oauth_state`) |
| `FRONTEND_URL` | `https://sagedawn-edu.vercel.app` | Domain Vercel chính thức (không có `/` ở cuối) |
| `CORS_ORIGINS` | `https://sagedawn-edu.vercel.app` | Nếu có nhiều domain frontend, ngăn cách bằng dấu phẩy `,` (không có `/` cuối) |
| `GEMINI_API_KEY` | *(tùy chọn)* | API Key Google AI Studio; bỏ trống hệ thống tự fallback Regex+SymPy |
| `GEMINI_MODEL` | `gemini-2.5-flash` | Tùy chọn (có trong `.env.example`, không khai báo trong `render.yaml`) |
| `STORAGE_PROVIDER` | `r2` *(hoặc `local`)* | Đặt `local` nếu bạn bỏ qua Bước 3 |
| `UPLOAD_DIR` | `./uploads` | Tùy chọn (có trong `.env.example`, không khai báo trong `render.yaml`); chỉ dùng khi `STORAGE_PROVIDER=local` |
| `S3_ENDPOINT_URL` | `https://<ACCOUNT_ID>.r2.cloudflarestorage.com` | Chỉ điền nếu `STORAGE_PROVIDER=r2` |
| `S3_BUCKET` | `sagedawn-uploads` | Chỉ điền nếu `STORAGE_PROVIDER=r2` |
| `S3_REGION` | `auto` | Bắt buộc là `auto` với Cloudflare R2 |
| `S3_ACCESS_KEY_ID` | *(từ Bước 3)* | Chỉ điền nếu `STORAGE_PROVIDER=r2` |
| `S3_SECRET_ACCESS_KEY` | *(từ Bước 3)* | Chỉ điền nếu `STORAGE_PROVIDER=r2` |
| `S3_PUBLIC_BASE_URL` | `https://pub-xxxx.r2.dev` | Chỉ điền nếu `STORAGE_PROVIDER=r2` |
| `FORWARDED_ALLOW_IPS` | *(IP/CIDR reverse proxy tin cậy)* | **Không đặt `*` bừa bãi** (tránh giả mạo `X-Forwarded-For`). Nếu bỏ trống, backend mặc định fail-closed `127.0.0.1` — an toàn trước spoofing nhưng mọi user sau LB Render/Railway sẽ dùng chung 1 bucket rate-limit cho tới khi cấu hình đúng CIDR/IP proxy tin cậy |

> **Ghi chú biến môi trường bổ sung:** Biến `PORT` do Render tự cấp khi chạy container (mặc định fallback `8000` trong `backend/entrypoint.sh`). Hai biến `VITE_API_BASE_URL` và `VITE_API_PROXY_TARGET` thuộc frontend (xem **Bước 6** — trên Vercel **bắt buộc để trống** `VITE_API_BASE_URL`).

> **Lưu ý định tuyến `/uploads`:** Nếu dùng `STORAGE_PROVIDER=local` thay vì Cloudflare R2, đảm bảo reverse proxy/rewrite frontend cũng chuyển tiếp `/uploads/:path*` về backend Render (hoặc ưu tiên dùng Cloudflare R2 ở **Bước 3** để không mất tệp khi container khởi động lại).

5. Bấm **Create Web Service** và đợi **3–5 phút** để Render build Docker image.
   - Khi khởi động, `backend/entrypoint.sh` sẽ tự động chạy `alembic upgrade head` (tạo đầy đủ bảng đến migration `0007_security_hardening`) và `python -m app.seed` (nạp sẵn 97 bài học, 865 câu trắc nghiệm, 12 đề thi, 7 kịch bản mô phỏng và 5 tài liệu cộng đồng mẫu).
   - Khi log báo `Live`, copy URL Render chính thức ở góc trên (ví dụ: `https://sagedawn.onrender.com`).

---

## Bước 6: Deploy Frontend React/Vite PWA lên Vercel (~1–2 phút)

1. Truy cập [vercel.com](https://vercel.com) -> đăng nhập bằng GitHub.
2. Bấm **Add New...** -> **Project** -> chọn repository `sagedawn` -> bấm **Import**.
3. Tại màn hình **Configure Project**:
   - **Framework Preset:** `Vite`
   - **Root Directory:** bấm **Edit** -> chọn thư mục **`frontend`** -> **Continue** *(bước này rất quan trọng!)*.
   - **Build and Output Settings:**
     - **Build Command:** `npm run build`
     - **Output Directory:** `dist`
4. Mở mục **Environment Variables**:
   - **Bắt buộc để trống / KHÔNG đặt biến `VITE_API_BASE_URL`** trên Vercel.
   - **Cảnh báo:** `frontend/vercel.json` đã cấu hình sẵn proxy rewrite same-origin `/api/:path*` và `/uploads/:path*` về backend Render để cookie HttpOnly `SameSite=lax` hoạt động đúng. Nếu đặt `VITE_API_BASE_URL` sang URL backend cross-site (ví dụ `https://sagedawn.onrender.com`), trình duyệt sẽ **không gửi cookie xác thực** trên các request API và làm hỏng đăng nhập/refresh token. *(Nếu URL Render khác `sagedawn.onrender.com`, hãy cập nhật `destination` trong `frontend/vercel.json` thay vì đặt `VITE_API_BASE_URL` cross-site.)*
5. Bấm **Deploy** và đợi ~1 phút.
   - *(Ghi chú: File `frontend/vercel.json` đã cấu hình sẵn proxy rewrite same-origin `/api/:path*`, `/uploads/:path*` và SPA rewrite để mọi đường dẫn điều hướng trong app và callback nhận URL fragment `/#oauth_code=...` từ Google OAuth hoạt động đúng — frontend đọc fragment và xóa ngay bằng `history.replaceState` để không lộ mã đổi token vào HTTP log hay header `Referer`.)*
6. Khi deploy xong, Vercel sẽ cấp URL chính thức (ví dụ `https://sagedawn-edu.vercel.app` hoặc `https://sagedawn-xxxx.vercel.app`).

---

## Bước 7: Hoàn tất kết nối & Checklist kiểm tra sau khi lên mạng (~1 phút)

### 7.1 Đồng bộ URL thật giữa Render, Google Cloud và Vercel
Nếu Vercel hoặc Render cấp cho bạn một subdomain hơi khác ví dụ (chẳng hạn `https://sagedawn-vn.vercel.app` hay `https://sagedawn-api-1234.onrender.com`), hãy đồng bộ chính xác ngay:

1. **Trên Render** -> vào Service -> **Environment**:
   - Cập nhật `FRONTEND_URL` = `<URL_Vercel_thật>` (không có `/` cuối).
   - Cập nhật `CORS_ORIGINS` = `<URL_Vercel_thật>` (không có `/` cuối).
   - Kiểm tra `GOOGLE_REDIRECT_URI` = `<URL_Vercel_thật>/api/auth/google/callback` *(same-origin qua rewrite `/api/:path*` trên Vercel để giữ cookie `sagedawn_oauth_state`)*.
   - Bấm **Save Changes** (Render tự restart lại backend).
2. **Trên Google Cloud Console** -> **Credentials** -> bấm vào OAuth client `Sagedawn Web`:
   - Cập nhật **Authorized JavaScript origins** khớp `<URL_Vercel_thật>`.
   - Cập nhật **Authorized redirect URIs** khớp `<URL_Vercel_thật>/api/auth/google/callback` *(chỉ trỏ thẳng tới `<URL_Render_thật>/api/auth/google/callback` nếu chủ dự án chủ động cấu hình kiến trúc cross-origin riêng với `VITE_API_BASE_URL` tương ứng và xử lý hạn chế third-party cookie / custom same-site subdomains)*.
   - Bấm **Save**.
3. **Trên Vercel** -> **Project Settings** -> **Environment Variables**:
   - Đảm bảo `VITE_API_BASE_URL` **vẫn để trống / không được đặt**. Nếu URL Render khác `sagedawn.onrender.com`, hãy sửa `destination` của `/api/:path*` và `/uploads/:path*` trong `frontend/vercel.json` (và `connect-src` / `frame-src` trong CSP) rồi deploy lại.

---

### 7.2 Checklist kiểm tra thực tế (Go-Live Checklist)

- [ ] **1. Kiểm tra Backend Health (Liveness & Readiness):**
  - **Liveness:** mở `https://<URL_Render_thật>/api/health` (chỉ kiểm tra tiến trình còn sống, 0 truy vấn DB) -> kết quả chuẩn HTTP `200`: `{"status":"ok","service":"sagedawn-backend"}`.
  - **Readiness:** mở `https://<URL_Render_thật>/api/health/ready` (kiểm tra kết nối DB `SELECT 1`, dùng cho `healthCheckPath` trên Render/Railway) -> kết quả chuẩn HTTP `200`: `{"status":"ok","service":"sagedawn-backend","database":"ok"}` (HTTP `503` nếu DB không truy cập được).
  - **Lưu ý gói Render Free:** Khi không có người truy cập trong ~15 phút, Render Free sẽ tạm ngủ (sleep). Request đầu tiên đánh thức server sẽ mất khoảng **30–50 giây**; các thao tác ngay sau đó sẽ phản hồi tức thì bình thường.

- [ ] **2. Kiểm tra giao diện & CORS:**
  Mở `https://<URL_Vercel_thật>`.
  - Thấy đủ 3 môn Toán, Vật lý, Hóa học và 97 bài học (Toán: 34, Vật Lí: 40, Hóa Học: 23).
  - Bấm `F12` -> tab **Console** không có lỗi `CORS policy` hay `Mixed Content`.

- [ ] **3. Kiểm tra khóa Dev Auth ở Production:**
  Bấm nút **Đăng nhập / Hồ sơ** ở góc trên bên phải.
  - Chỉ hiển thị nút **Đăng nhập bằng Google**, **không** xuất hiện form Dev Login.
  - Kiểm tra thêm `https://<URL_Render_thật>/api/auth/config` (hoặc `https://<URL_Vercel_thật>/api/auth/config`): giá trị `"dev_login_enabled"` phải là `false` và `"google_enabled"` phải là `true`.

- [ ] **4. Kiểm tra Google OAuth 2.0 một chạm + Gộp dữ liệu khách + Onboarding:**
  1. Khi **chưa đăng nhập** (chế độ khách), thử mở 1 bài học và làm nhanh 1 bài trắc nghiệm nhỏ.
  2. Bấm **Đăng nhập bằng Google** -> chọn tài khoản Google -> xác nhận.
  3. Quay lại Sagedawn:
     - Lần đăng nhập đầu tiên sẽ tự động bật popup **Onboarding** cho phép chọn nhanh **Khối lớp (10 / 11 / 12)**, **Trường THPT** và **Tỉnh / Thành phố** (hoặc bấm **Bỏ qua**). Trường **Vai trò** là **chỉ đọc (read-only)** do server kiểm soát: tài khoản mới mặc định là Học sinh, vai trò Giáo viên do Quản trị viên cấp (và quyền Admin bootstrap chỉ cấp qua Google OAuth cho email trong `ADMIN_EMAILS`).
     - Mở mục **Thành tích** hoặc **Hồ sơ**: kiểm tra tiến độ bài học & điểm trắc nghiệm làm lúc còn là khách đã được tự động gộp vào tài khoản Google và tính vào **Chuỗi ngày học (Streak)**.

- [ ] **5. Kiểm tra tách dữ liệu đa người dùng:**
  Mở một cửa sổ ẩn danh khác (hoặc đăng nhập bằng một tài khoản Google thứ 2) -> xác nhận tiến độ bài học, điểm thi thử và mô phỏng đã lưu hoàn toàn độc lập, không bị đè dữ liệu của tài khoản thứ nhất.

- [ ] **6. Kiểm tra Upload tệp (nếu bật Cloudflare R2):**
  Thử tải lên 1 tệp ảnh/PDF trong bài học hoặc Cộng đồng -> kiểm tra link tệp trả về bắt đầu bằng `S3_PUBLIC_BASE_URL` (`https://pub-...r2.dev/...`) và mở xem bình thường.

---

## Xử lý nhanh các lỗi thường gặp

| Hiện tượng | Nguyên nhân thường gặp | Cách xử lý |
| --- | --- | --- |
| Lỗi `CORS` trên trình duyệt | `CORS_ORIGINS` trên Render thừa dấu `/` cuối hoặc khác subdomain Vercel thật | Sửa `CORS_ORIGINS` thành đúng `https://...vercel.app` (không có `/` cuối) -> Save |
| Google báo `Error 400: redirect_uri_mismatch` | `GOOGLE_REDIRECT_URI` trên Render khác với **Authorized redirect URIs** trên Google Cloud | Đối chiếu từng ký tự URL `<URL_Vercel_thật>/api/auth/google/callback` (same-origin) ở cả Render và Google Cloud |
| Callback Google trả `401` (`OAuth state cookie không hợp lệ hoặc bị thiếu`) | `GOOGLE_REDIRECT_URI` trỏ thẳng về `onrender.com` thay vì domain Vercel trong khi `VITE_API_BASE_URL` để trống (làm rơi cookie host-only `sagedawn_oauth_state`) | Đổi `GOOGLE_REDIRECT_URI` trên Render và Google Cloud về `<URL_Vercel_thật>/api/auth/google/callback` -> Save & thử lại |
| Bấm nút Google Login quay về trang chủ nhưng chưa đăng nhập | `FRONTEND_URL` trên Render trỏ sai hoặc đặt `VITE_API_BASE_URL` cross-site trên Vercel (làm hỏng cookie `SameSite=lax`) | Kiểm tra `FRONTEND_URL` trên Render, xóa/để trống `VITE_API_BASE_URL` trên Vercel, kiểm tra `frontend/vercel.json` rồi Redeploy Vercel |
| Lần đầu mở web thấy tải lâu (~40 giây) | Render Free vừa ngủ sau 15 phút không có truy cập | Đợi 30–50 giây cho request đầu tiên; tải lại trang là mượt ngay |
| Upload file bị mất sau khi deploy lại Render | Đang dùng `STORAGE_PROVIDER=local` trên gói Render Free | Cấu hình Cloudflare R2 theo **Bước 3** (`STORAGE_PROVIDER=r2`) |

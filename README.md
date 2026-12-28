# Sagedawn — Nền tảng Học tập & Mô phỏng 2D/3D THPT

> Monorepo Full-Stack giáo dục STEM dành cho học sinh THPT (**Vật Lí – Toán Học – Hóa Học**), xây dựng trên **FastAPI + SQLAlchemy 2.0 + Alembic (`0001`–`0007`) + SQLite/Neon PostgreSQL + SymPy + Gemini API** (`/backend`) và **React 18.3 + Vite 7.3 PWA + TypeScript 5.9 + Tailwind CSS + Three.js + KaTeX** (`/frontend`).

---

## Cấu trúc thư mục

```text
sagedawn/
├── backend/
│   ├── alembic/versions/                 # Chuỗi migration 0001 → 0007_security_hardening
│   ├── app/
│   │   ├── main.py                       # FastAPI entrypoint, CORS (X-Total-Count), security headers, /uploads
│   │   ├── database.py & models.py       # SQLAlchemy ORM (19 bảng: curriculum, auth, exams, community, audit logs)
│   │   ├── schemas.py                    # Pydantic v2 schemas
│   │   ├── security.py                   # RateLimiter, SecurityHeadersMiddleware, BodySizeLimitMiddleware, validators
│   │   ├── geometry_parser.py            # Safe AST Evaluator + SymPy / Gemini tùy chọn cho hình học 3D
│   │   ├── utils/                        # Tiện ích dùng chung: text.py (normalize_vn), time.py (utc_now)
│   │   ├── services/                     # auth_service, dashboard_service, exam_extractor, exam_grader, storage_service
│   │   ├── seed.py & *_seed.py           # Nạp học liệu GDPT 2018 (97 bài, 865 câu quiz, 12 đề thi, community showcase)
│   │   └── routers/                      # 9 routers: subjects, lessons, geometry, simulations, auth, users, exams, community, admin
│   ├── tests/                            # Pytest suite (curriculum, auth, security, exams, community, architecture)
│   ├── pyproject.toml                    # Cấu hình lint ruff
│   └── requirements.txt
├── frontend/
│   ├── public/                           # Tài sản tối ưu WebP + -thumb.webp & 108 sơ đồ SVG
│   └── src/
│       ├── App.tsx                       # Khung Dashboard cosmic sidebar, topbar & routing lazy-load
│       ├── routes/                       # routes.ts (phân tích URL an toàn, dựng đường dẫn & AbortError helper)
│       ├── components/                   # Views, ErrorBoundary, MathText + {layout,admin,lesson}/
│       ├── labs/                         # 13 phòng Lab 2D/3D + {physics3d,soundFreq,springPendulum,dcCircuit,waveInterference}/
│       ├── context/                      # AuthContext, LanguageContext
│       ├── utils/                        # assetUrls, lessonParser, safeRoute, safeUrl, vnSearch
│       ├── api/                          # {http,auth,curriculum,geometry,exams,community,admin,index,client}.ts (client.ts barrel)
│       └── types/                        # {common,exams,curriculum,community,auth,admin,index}.ts
├── docs/                                 # PRD & Architecture (cập nhật theo stack thực tế)
├── start.ps1                             # Chạy Backend + Frontend bằng 1 lệnh trên Windows
└── start.sh                              # Chạy Backend + Frontend bằng 1 lệnh trên macOS/Linux
```

---

## Cài đặt & Chạy nhanh (Local)

### Cách 1: Chạy 1 lệnh tự động

- **Windows (PowerShell):**
  ```powershell
  .\start.ps1
  ```
- **macOS / Linux:**
  ```bash
  chmod +x start.sh && ./start.sh
  ```

### Cách 2: Chạy thủ công từng service

#### 1. Backend (`/backend`)
```bash
cd backend
python -m venv .venv
# Windows: .venv\Scripts\activate  |  macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
alembic upgrade head  # Áp dụng schema mới nhất (0001 → 0007_security_hardening)
python -m app.seed    # Tự động nạp dữ liệu Toán – Lý – Hóa 10–12, đề thi & community mẫu
uvicorn app.main:app --reload --port 8000
```
- Swagger API Docs: `http://localhost:8000/docs` · Liveness: `http://localhost:8000/api/health` · Readiness (DB): `http://localhost:8000/api/health/ready`
- Biến môi trường: Sao chép `.env.example` thành `.env`. Một số thiết lập bảo mật quan trọng:
  - `DEV_AUTH_ENABLED=false` mặc định (chỉ bật `true` trên môi trường `APP_ENV=development|test|local` khi muốn dùng đăng nhập thử local; production luôn khóa).
  - `ACCESS_TOKEN_EXPIRE_MINUTES=15` (access JWT lưu in-memory; refresh token xoay vòng trong cookie `HttpOnly`).
  - `COOKIE_SAMESITE=lax` (kết hợp Vercel rewrite `/api/:path*` và `/uploads/:path*` cùng origin tới `https://sagedawn.onrender.com` trong `frontend/vercel.json`; đặt `GOOGLE_REDIRECT_URI=https://<domain-vercel-chính-thức>/api/auth/google/callback` để giữ cookie `sagedawn_oauth_state`), `COOKIE_SECURE=true` trên production.
  - `ADMIN_EMAILS=...` (danh sách email bootstrap Admin, không hardcode trong source).
  - `GEMINI_API_KEY=...` (tùy chọn; khi để trống, phòng Lab Hình học 3D vẫn chạy bằng **Regex + SymPy Parser cục bộ**).

#### 2. Frontend (`/frontend`)
```bash
cd frontend
npm install
npm run dev          # Dev server tại http://localhost:5173
npm run typecheck    # Kiểm tra TypeScript (tsc --noEmit)
npm run lint         # Kiểm tra ESLint (eslint .)
npm run test         # Chạy toàn bộ unit/component tests (vitest run)
npm run build        # Kiểm tra TypeScript & build production tách chunk tối ưu
```

#### 3. Kiểm thử, Lint & CI
Tự động hóa bởi [`.github/workflows/ci.yml`](.github/workflows/ci.yml) (gồm `ruff`, Alembic PostgreSQL offline DDL, `pytest`, `typecheck`, `lint`, `test`, `build`, `npm audit --omit=dev --audit-level=low` [chặn lỗi runtime] và `npm audit --audit-level=low` [báo cáo không chặn cho devDependencies]):
```bash
# Từ thư mục gốc repository:
backend/.venv/bin/pytest backend/tests/
cd backend && ruff check app/ tests/ && cd ..
npm --prefix frontend run typecheck
npm --prefix frontend run lint
npm --prefix frontend run test
npm --prefix frontend run build
```

---

## Các tính năng đã hoàn thiện

### 1. Giao diện Dashboard & Không gian học Sagedawn
- **Hệ Banner Sunlit Daylight Glass & Thẻ 3D Kính pha lê nổi khối (Elevated 3D Glass Bevel)**: Bộ ảnh nền phòng lab ngập nắng tối ưu WebP (`hero-daylight-home.webp`, giữ `hero-daylight-home.png` làm fallback `og:image`; `banner-daylight-physics/math/chem.webp`), bộ icon 3D vector không viền (`Home3DIcons.tsx`), thẻ Bento & nút bấm nổi khối 3D có viền vát sáng, đế 4px nhấn lún vật lý (`index.css`), vòng tròn Tiến độ rãnh lõm 3D và thanh Topbar kính nổi (`GlobalSearchBar`).
- **Cosmic Sidebar 8 mục**: `Trang chủ`, `Lý thuyết`, `Bài tập`, `Mô phỏng thí nghiệm`, `Luyện đề / Thi thử`, `Tài liệu`, `Thành tích`, `Cài đặt` với dải màu xanh hoàng gia (`#112365 → #1D2898`), biểu tượng mũ cử nhân–sách mở 3D góc trái trên (`sidebar-top-logo-exact.webp`), nút active phát sáng có mũi tên và cụm hành tinh–tên lửa–thẻ phát sáng–sách mở 3D góc dưới trái (`sidebar-bottom-exact.webp`).
- **Mục lục Chương, Chọn nhanh Môn → Lớp & Trung tâm 3 chế độ Lý thuyết | Bài tập | Mô phỏng (`SubjectView`, `LessonListView`, `ExamHubView` & `LessonWorkspace`)**:
  - **Trang Luyện đề / Thi thử (`ExamHubView`)**: Trung tâm đề thi GDPT 2018 với bộ lọc Môn & Lớp, hỗ trợ thi thử bấm giờ server (`timed_mock`) và luyện tập tức thì (`instant_practice`).
  - **Chọn nhanh đầu vào (`SubjectView`)**: Khi ấn vào *Lý thuyết / Bài tập / Mô phỏng* từ Trang chủ, hiển thị **Bước 1: Chọn Môn học** ở trên đầu → **Bước 2: Chọn Lớp & Bộ sách** ngay bên dưới để 1 chạm vào học.
  - **Chuyển nhanh tức thì `Lý thuyết ↔ Bài tập ↔ Mô phỏng`**: Khi đã vào bên trong, bấm chuyển giữa 3 mục (ở Sidebar hoặc thanh chuyển chế độ trên đầu) sẽ nhảy thẳng sang luôn, giữ nguyên Môn + Lớp + Bộ sách mà không cần chọn lại từ đầu; riêng tab *Mô phỏng* lọc đúng các bài có phòng Lab 2D/3D kèm nút mở *Xưởng Lab tự do*.
  - Bố cục 2 cột: Thẻ **Chương nổi bật** bên trái (biểu tượng 3D vector, nút chọn nhanh Chương I..V / Tất cả, thanh `% hoàn thành`, câu tóm tắt bản chất) và danh sách bài học đánh số `01, 02...` kèm ảnh SVG thu nhỏ theo chuyên đề (`LessonThumbGraphic`), nút **Học bài / Mở phòng Lab** (hoặc **Làm bài tập / Trắc nghiệm**) và menu `...` mở nhanh *Thi trắc nghiệm / Lý thuyết trọng tâm*.
  - Trong từng bài học (`LessonWorkspace`): 4 mục gọn sạch **Lý thuyết**, **Bài tập**, **Mô phỏng 2D / 3D**, **Tài liệu** (kèm chế độ xem Song song với phòng Lab), banner đầu bài + công tắc đổi cỡ chữ (`Aa`), bố cục **2 cột đọc lý thuyết** với Mục lục ghim bên trái, hộp công thức trọng tâm và thẻ callout trực quan (`Lưu ý`, `Thực tế & Lab`, `Ghi nhớ`).
- **Kho học liệu chuẩn Chương trình GDPT 2018 (tự biên soạn sạch bản quyền):** Đã chuẩn hóa **97 bài học** thống nhất trên 3 môn (**Toán Học: 34**, **Vật Lí: 40**, **Hóa Học: 23**) kèm bộ bài tập tự luận phân mức (`Cơ bản / Thông hiểu / Vận dụng / Vận dụng cao`), nút nạp số liệu sang Lab 2D/3D, hệ thống sơ đồ vector SVG tự vẽ (`108` SVG trong `frontend/public/diagrams/`), **12 đề thi thử GDPT 2018** và **865 câu trắc nghiệm bài học**.

### 2. Tìm kiếm thông minh xuyên môn (`GlobalSearchBar` & `SearchResultsView`)
- **Hỗ trợ tiếng Việt không dấu & đa tiêu chí**: Gõ `song am`, `chuan do`, `hinh hoc`, `con lac`... tự động tìm theo Tên bài, Chương, Mô phỏng 2D/3D, Tóm tắt, Lí thuyết trọng tâm và Công cụ nhanh qua `GET /api/search` (có bộ nhớ đệm).
- **Spotlight Dropdown & Trang kết quả đầy đủ**:
  - Phím tắt `Ctrl+K` hoặc `/` bật ô tìm kiếm từ mọi màn hình; dùng `↑` `↓` chọn nhanh, `Enter` mở bài hoặc xem toàn bộ kết quả lọc theo Môn học / Khối lớp / Bài có Mô phỏng, `Esc` để đóng.
  - Lưu 5 từ khóa gần nhất, gợi ý chủ đề nổi bật, tô sáng từ khóa khớp (`HighlightMatch`), và **nút mở thẳng từng chế độ**: `Bài học`, `Mô phỏng`, `Trắc nghiệm`.

### 3. Hệ thống Phòng Lab Mô phỏng Tương tác 2D/3D (chuyên biệt theo từng bài)
| STT | Tên phòng Lab | Component | Chức năng chính |
| --- | --- | --- | --- |
| 1 | **Hình học không gian 3D** | `Geometry3DLab.tsx` | Nhập đề tiếng Việt -> SymPy dựng tọa độ `(x,y,z)` -> Three.js 3D tự tính nét đứt/liền theo góc xoay, thiết diện & góc vuông. |
| 2 | **Khảo sát hàm số bậc ba** | `CubicFunctionLab.tsx` | Đồ thị song song $y=f(x)$ & $y'=f'(x)$, tô vùng đồng biến/nghịch biến, kéo tiếp điểm $M$. |
| 3 | **Dao động cơ & Con lắc** | `SpringPendulumLab.tsx` + `Physics3DViewport.tsx` | Con lắc đơn, lò xo ngang/đứng, tắt dần & cộng hưởng, đường tròn pha, đồ thị $x-v-a$, cơ năng $W_đ/W_t$ kèm thanh chọn nhanh dạng bài tập Dao động & Năng lượng. |
| 4 | **Sóng cơ, Sóng nước & Khe Y-âng** | `WaveInterferenceLab.tsx` + `Physics3DViewport.tsx` | Sóng ngang/dọc, giao thoa hai nguồn mặt nước 2D/3D (kèm chuyển nhanh sang Y-âng), khe Y-âng, sóng dừng cộng hưởng & bộ 4 dạng luyện tập Sóng. |
| 5 | **Sóng điện từ 3D** | `EmWaveLab.tsx` | Vector vuông góc đồng pha $\vec{E} \perp \vec{B} \perp \vec{v}$ xoay 360° & thang sóng điện từ 7 dải (chuyên đề Sóng điện từ Vật lí 11, nạp thẳng từ bài tập). |
| 6 | **Đo tốc độ truyền âm** | `SoundSpeedLab.tsx` | Kéo pít-tông tìm vị trí cộng hưởng $l_1, l_2$ trong ống cột khí kèm phát âm thanh Web Audio & nạp số liệu trực tiếp từ bài tập thực hành. |
| 7 | **Đo tần số sóng âm** | `SoundFrequencyLab.tsx` | Búa gõ / âm thoa kích thích kèm máy dao động kí điện tử Oscilloscope đo chu kì $T$ & tần số $f$ (Thực hành Sóng âm Vật lí 11). |
| 8 | **Điện trường & Tụ điện** | `ElectricFieldLab.tsx` + `Physics3DViewport.tsx` | Tách biệt rõ theo `focusTopic`: Định luật Coulomb, Phổ đường sức, Điện trường đều, Công $A_{MN}$ & Thế năng, Đường đẳng thế & Điện thế $U_{MN}$, Tụ điện. |
| 9 | **Dòng điện & Mạch một chiều** | `DcCircuitLab.tsx` + `Physics3DViewport.tsx` | Electron dẫn vi mô, đặc tuyến $I(U)$, Nguồn & Định luật Ôm, Công suất $P_N(R_N)$ & Năng lượng $A = UIt$ theo thời gian $t$, Thực hành đo $\mathcal{E}, r$ Pin cũ/mới + khóa K. |
| 10 | **Chuyển động ném xiên** | `ProjectileLab.tsx` | Tùy chỉnh $v_0, \alpha, h_0$, môi trường Trái Đất/Mặt Trăng/Sao Hỏa, so sánh quỹ đạo lý tưởng và có lực cản không khí. |
| 11 | **Chuẩn độ Acid – Base** | `TitrationLab.tsx` | Buret nhỏ giọt, bình tam giác có máy khuấy từ, đầu đo pH số, 3 chất chỉ thị màu & đồ thị chuẩn độ. |
| 12 | **Giao thoa ánh sáng khe Y-âng** | `YoungInterferenceLab.tsx` | Mô phỏng vân giao thoa khe Y-âng chuyên biệt. |
| 13 | **Động học phản ứng hóa học** | `ReactionKineticsLab.tsx` | Khảo sát tốc độ phản ứng theo nồng độ, nhiệt độ & chất xúc tác. |

### 4. Tối ưu hiệu năng, cuộn mượt & 60 FPS
- **Tối ưu cuộn & dựng DOM**: Loại bỏ `background-attachment: fixed`, bật `content-visibility: auto` (`.perf-list-item`) trên các danh sách dài, và thay `transition-all` bằng thuộc tính GPU nhẹ.
- **Phản hồi nút & chuyển bài tức thì**:
  - `MathText.tsx` dùng `React.memo` kèm `MATH_HTML_CACHE` (tối đa 500 biểu thức KaTeX) để không parse lại khi chuyển tab hoặc chọn đáp án.
  - `api/curriculum.ts` (re-export qua `api/client.ts`) lưu cache chi tiết bài học trong bộ nhớ (tự động xóa cache khi nộp trắc nghiệm / thêm tài liệu / lưu mô phỏng).
  - `LabContainer.tsx` lưu thông số trượt bằng `useRef` để kéo thanh trượt không gây re-render toàn cây React.
- **Tối ưu GPU 2D/3D**:
  - Giới hạn `devicePixelRatio <= 1.5` kèm `powerPreference: "high-performance"` trên Three.js WebGLRenderer.
  - Cập nhật tại chỗ `Float32Array` buffer cho lò xo, tia sáng Y-âng và bảng tra lượng giác giao thoa sóng nước 2D (không cấp phát geometry/canvas mới mỗi khung hình).
  - Tạm dừng render tự động qua `IntersectionObserver` + `visibilitychange`; riêng `Geometry3DLab` chuyển sang render theo nhu cầu khi xoay/damping.
- **Tách chunk Bundle & Bộ đếm FPS**:
  - Tách riêng `vendor-three`, `vendor-katex`, `vendor-icons`, `vendor-react` trong `vite.config.ts` và lazy-load các phòng Lab/màn hình nặng.
  - Công tắc **Hiển thị bộ đếm FPS thời gian thực** tích hợp trong **Cài đặt** hoặc phím tắt `Ctrl+Shift+F`.

---

## Các API Backend chính (9 routers / 73 endpoints)

| Method | Endpoint | Mô tả |
| --- | --- | --- |
| `GET` | `/api/health` | Liveness probe — kiểm tra tiến trình backend còn sống (không truy vấn DB, `Cache-Control: no-store`) |
| `GET` | `/api/health/ready` | Readiness probe — kiểm tra kết nối DB (`SELECT 1`; trả `200`/`503`, `Cache-Control: no-store`, dùng cho `healthCheckPath` trên Render/Railway) |
| `GET` | `/api/subjects` | Danh sách môn học kèm thống kê tiến độ theo khối/bộ sách (truy vấn SQL grouped) |
| `GET` | `/api/lessons` | Danh sách bài học lọc theo môn, khối, bộ sách, từ khóa tiếng Việt (hỗ trợ `limit`, `offset` & header `X-Total-Count`) |
| `GET` | `/api/lessons/{lesson_id}` | Chi tiết bài học (lý thuyết, bài tập tự luận, trắc nghiệm, tài nguyên, kịch bản) |
| `POST` | `/api/lessons/{lesson_id}/quiz-submit` | Chấm điểm trắc nghiệm & cập nhật tiến độ |
| `GET` | `/api/search` | Tìm kiếm thông minh toàn cục không dấu, xếp hạng & trả về snippet ngữ cảnh (LRU cache) |
| `GET/POST/DELETE` | `/api/simulations` | Quản lý kịch bản thông số thí nghiệm GV / HS |
| `POST` | `/api/geometry/parse` | Phân tích đề toán hình học không gian tiếng Việt ra mô hình 3D (AST evaluator an toàn) |
| `*` | `/api/auth/*` | Google OAuth 2.0, Dev Login (tắt mặc định), refresh cookie rotation, CSRF, logout, `/me` |
| `*` | `/api/users/*` | Dashboard, streak UTC+7, upload avatar/banner, bảng xếp hạng ẩn PII |
| `*` | `/api/exams/*`, `/api/exam-attempts/*` | Đề thi GDPT 2018 (`limit`/`offset` + `X-Total-Count`), thi thử bấm giờ server & luyện tập |
| `*` | `/api/community/*`, `/api/ai/extract-exam` | Chợ học liệu (`min_rating` SQL + `X-Total-Count`), đánh giá, bình luận, remix & bóc tách AI |
| `*` | `/api/admin/*` | Quản trị người dùng, bài học, đề thi, cộng đồng (`limit`/`offset` + `X-Total-Count` & audit log) |

> Chi tiết kiến trúc bảo mật, schema 19 bảng và hướng dẫn triển khai xem tại [`docs/PRD_AND_ARCHITECTURE.md`](docs/PRD_AND_ARCHITECTURE.md).

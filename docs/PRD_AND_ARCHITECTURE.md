# SageDawn — Product Requirements Document & System Architecture

> **Phiên bản:** v2.1 (Full-Stack Production Architecture — post-remediation)  
> **Đối tượng:** Học sinh THPT Việt Nam (Lớp 10, 11, 12), Giáo viên & Quản trị viên — bám sát 3 bộ sách GDPT 2018 (**Kết nối tri thức – KNTT**, **Chân trời sáng tạo – CTST**, **Cánh diều – CD**) cho 3 môn **Toán – Vật Lí – Hóa Học**.  
> **Nguyên tắc thiết kế:** Modular Monorepo, tách biệt rõ Frontend SPA/PWA và Backend FastAPI, bảo mật theo chiều sâu (defense-in-depth), tối ưu chi phí vận hành (Vercel + Render/Railway + Neon PostgreSQL + Cloudflare R2/S3).

---

## 1. Tổng quan Kiến trúc Hệ thống & Tech Stack Thực tế

### 1.1. Sơ đồ Kiến trúc Tổng thể

```mermaid
flowchart LR
    subgraph Client ["Frontend SPA / PWA (Vercel)"]
        React["React 18.3 + TypeScript 5.9\nVite 7.3 + Tailwind CSS 3.4"]
        PWA["vite-plugin-pwa (Workbox)\nWebP Assets + 108 SVG Diagrams"]
        Labs["13 Interactive Labs\n(Three.js 0.169 + 2D Canvas/SVG)"]
        Math["KaTeX 0.16.47 (MathText)"]
        React --> PWA
        React --> Labs
        React --> Math
    end

    subgraph Backend ["Backend API (Docker on Render / Railway)"]
        MW["Middleware Pipeline:\nCORSMiddleware → SecurityHeaders\n→ BodySizeLimit + RateLimiter"]
        API["FastAPI + 9 Routers (73 Endpoints)\n+ /uploads static mount"]
        Auth["Auth Service:\nJWT (HS256, 15m) + HttpOnly\nRefresh Rotation + CSRF"]
        Geo["Geometry Parser:\nSafe AST Evaluator + SymPy\n+ optional Gemini API"]
        MW --> API
        API --> Auth
        API --> Geo
    end

    subgraph Data ["Data & Storage"]
        DB[("SQLite (dev/test)\nNeon PostgreSQL (prod)\nSQLAlchemy 2.0 + Alembic 0001–0007")]
        Store[("Local uploads/ (dev)\nCloudflare R2 / S3 (prod)")]
    end

    Client <-->|HTTPS JSON + SameSite Cookie\n(/api/* rewrite on Vercel)| MW
    API <--> DB
    API <--> Store
    Geo -.->|Optional timeout 15s| Gemini["Google Gemini API\n(google-genai)"]
```

### 1.2. Tech Stack Chi tiết

| Tầng | Công nghệ thực tế | Ghi chú kỹ thuật |
| :--- | :--- | :--- |
| **Frontend** | **React 18.3.1 + TypeScript 5.9.3 + Vite 7.3.8** | SPA có `React.lazy` tách chunk, `ErrorBoundary` nhiều tầng, `vite-plugin-pwa` (Workbox) |
| **Styling & UI** | **Tailwind CSS 3.4.19 + Lucide React 0.454.0** | Responsive desktop/mobile, giao diện Sunlit Daylight Glass & Cosmic Sidebar |
| **Toán & Mô phỏng** | **KaTeX 0.16.47 + Three.js 0.169.0 + HTML5 2D Canvas / SVG** | `threeCleanup.ts` giải phóng GPU resources & xử lý `webglcontextlost`; `MathText` cache biểu thức KaTeX |
| **Assets & Tối ưu** | **WebP + resized `-thumb.webp` + SVG diagrams** | Tổng raster (`PNG + WebP`) giảm từ `23.56 MiB` PNG (`24,703,785 B`) xuống `4.35 MB` (`4.14 MiB` / `4,346,251 B`, −82.4%), gồm `3.98 MB` (`3.79 MiB`) root rasters + `0.37 MB` (`369.9 KB`) `icons/*.png`; giữ PNG cho `icons/*` và `hero-daylight-home.png` (`og:image`); `108` sơ đồ SVG trong `public/diagrams/` |
| **Backend API** | **Python 3.12+ + FastAPI + Pydantic v2 + Uvicorn** | 9 routers, 73 OpenAPI operations, `--proxy-headers`, non-root Docker `appuser` |
| **ORM & Migration** | **SQLAlchemy 2.0+ + Alembic (`0001`–`0007`)** | 19 bảng quan hệ; SQLite bật `PRAGMA foreign_keys=ON`; PostgreSQL `connect_timeout=10` |
| **Hình học 3D & AI** | **SymPy 1.14 + Safe AST Evaluator + `google-genai` (tùy chọn)** | Không dùng `sp.sympify()` trên input người dùng; fallback Regex + SymPy cục bộ khi không có `GEMINI_API_KEY` |
| **Object Storage** | **`storage_service.py` (Local / Cloudflare R2 / S3)** | Kiểm tra magic bytes, bỏ qua MIME do client gửi, xóa file có refcount |
| **Deployment** | **Vercel (`frontend/vercel.json`) + Render (`render.yaml`) / Railway (`railway.json`)** | Rewrite `/api/:path*` và `/uploads/:path*` cùng origin giúp cookie `SameSite=lax` và PDF/image preview hoạt động dưới `frame-src 'self'` (xác minh domain backend thực tế trước khi deploy production) |
| **Quality & Lint** | **Pytest + Ruff + Vitest + ESLint + TypeScript `tsc` + GitHub Actions CI** | Tự động kiểm tra qua `.github/workflows/ci.yml` (`typecheck`, `lint`, `test`, `build`, `pytest`, `ruff`, `alembic --sql`, `npm audit --omit=dev --audit-level=low` [blocking], `npm audit --audit-level=low` [báo cáo không chặn cho devDependencies]) |

---

## 2. Cấu trúc Repository Thực tế

```text
Sagedawn/
├── backend/
│   ├── alembic/versions/         # 0001_baseline_core → 0007_security_hardening
│   ├── app/
│   │   ├── main.py               # FastAPI app, lifespan, middleware, exception handlers, CORS
│   │   ├── database.py           # Engine, SessionLocal, FK pragma (SQLite), connect_timeout (PG)
│   │   ├── models.py             # 19 SQLAlchemy ORM tables
│   │   ├── schemas.py            # Pydantic request/response contracts
│   │   ├── security.py           # RateLimiter, SecurityHeadersMiddleware, BodySizeLimitMiddleware, URL validators
│   │   ├── geometry_parser.py    # Strict AST-to-SymPy evaluator + optional Gemini parser
│   │   ├── utils/                # Shared pure helpers: text.py (normalize_vn), time.py (utc_now)
│   │   ├── routers/              # 9 routers: subjects, lessons, geometry, simulations, auth, users, exams, community, admin
│   │   ├── services/             # auth_service, dashboard_service, exam_extractor, exam_grader, storage_service
│   │   ├── seed.py               # Core curriculum + SUPER ADMIN bootstrap (ADMIN_EMAILS)
│   │   ├── exam_seed.py          # GDPT 2018 exams seed
│   │   └── community_seed.py     # Community showcase seed (bỏ dev users khi production)
│   ├── tests/                    # Pytest suite (curriculum, auth, exams, community, security, architecture)
│   ├── pyproject.toml            # Ruff lint configuration
│   ├── Dockerfile                # Non-root container (`appuser`)
│   ├── entrypoint.sh             # Alembic upgrade + uvicorn --proxy-headers
│   └── requirements.txt
├── frontend/
│   ├── public/                   # WebP + -thumb.webp + fallback PNG + icons/ + diagrams/ (108 SVGs)
│   ├── src/
│   │   ├── api/                  # {http,auth,curriculum,geometry,exams,community,admin,index,client}.ts (in-memory token, refresh mutex, CSRF, timeout)
│   │   ├── context/              # AuthContext, LanguageContext
│   │   ├── routes/               # routes.ts (route parsing, path builders, AbortError helper)
│   │   ├── components/           # Views, modals, ErrorBoundary, MathText + {layout,admin,lesson}/
│   │   ├── labs/                 # 13 labs + LabContainer + threeCleanup + {physics3d,soundFreq,springPendulum,dcCircuit,waveInterference}/
│   │   ├── types/                # {common,exams,curriculum,community,auth,admin,index}.ts
│   │   └── utils/                # assetUrls, lessonParser, safeRoute, safeUrl, vnSearch
│   ├── vercel.json               # CSP, HSTS, X-Frame-Options, Permissions-Policy, /api & /uploads rewrites
│   ├── vite.config.ts
│   └── package.json
├── .github/workflows/ci.yml      # GitHub Actions CI (ruff, alembic --sql, pytest, typecheck, lint, test, build, npm audit --omit=dev --audit-level=low [blocking], npm audit --audit-level=low [non-blocking report])
├── docs/PRD_AND_ARCHITECTURE.md  # Tài liệu kiến trúc này
├── .env.example                  # Mẫu biến môi trường (không chứa secrets thật)
├── docker-compose.yml
├── render.yaml
└── railway.json
```

---

## 3. Học liệu, Phòng Lab & Dữ liệu Khởi tạo

### 3.1. Kho học liệu chuẩn GDPT 2018 (xác minh từ seed in-memory)
- **3 môn học** (`subjects`): Toán (`math`), Vật Lí (`physics`), Hóa Học (`chemistry`).
- **97 bài học** (`lessons`): Toán `34`, Vật Lí `40`, Hóa Học `23` (lọc theo khối `10–12`, bộ sách `KNTT | CTST | CD | ALL`, tìm kiếm không dấu tiếng Việt).
- **865 câu trắc nghiệm bài học** (`quiz_questions`): hỗ trợ 3 dạng `multiple_choice`, `true_false`, `short_answer`.
- **12 đề thi thử GDPT 2018** (`exams`): chế độ `timed_mock` (bộ đếm server wall-clock + ân hạn 60s) và `instant_practice`.
- **5 học liệu cộng đồng khởi tạo** (`community_resources`) và **7 kịch bản mô phỏng mẫu** (`saved_simulations`).

### 3.2. Hệ thống Phòng Lab Tương tác (`frontend/src/labs/`)
13 mô-đun Lab chính kết hợp Three.js 3D (`Physics3DViewport.tsx` + `physics3d/` + `threeCleanup.ts`) và HTML5 2D Canvas/SVG:
- `Geometry3DLab` — Hình học không gian 3D (kết nối `POST /api/geometry/parse`)
- `CubicFunctionLab` — Khảo sát hàm số bậc ba
- `SpringPendulumLab` — Dao động cơ, con lắc lò xo & con lắc đơn
- `WaveInterferenceLab` — Sóng cơ, sóng nước & sóng dừng
- `YoungInterferenceLab` — Giao thoa ánh sáng khe Y-âng
- `EmWaveLab` — Sóng điện từ 3D
- `SoundSpeedLab` — Thực hành đo tốc độ truyền âm
- `SoundFrequencyLab` — Thực hành đo tần số sóng âm (Oscilloscope)
- `ElectricFieldLab` — Điện trường, đường sức & tụ điện
- `DcCircuitLab` — Dòng điện & mạch một chiều
- `ProjectileLab` — Chuyển động ném xiên có/không lực cản
- `ReactionKineticsLab` — Động học phản ứng hóa học
- `TitrationLab` — Chuẩn độ Acid – Base

---

## 4. Kiến trúc Database Schema (SQLAlchemy 2.0 & Alembic `0001`–`0007`)

### 4.1. Chuỗi Migration Alembic
1. `0001_baseline_core` — Core curriculum (`subjects`, `lessons`, `sgk_exercises`, `quiz_questions`, `quiz_attempts`, `lesson_resources`, `saved_simulations`).
2. `0002_auth_and_exams` — Users, Exams, Exam Questions, Exam Attempts.
3. `0003_milestone2_community_and_modes` — Community Marketplace (`community_resources`, `community_ratings`, `community_comments`, `community_collections`) & chế độ luyện thi.
4. `0004_milestone3_user_isolation_and_onboarding` — `user_lesson_progress`, cô lập dữ liệu user/guest, onboarding.
5. `0005_m4_user_profile_media` — `avatar_url`, `banner_url`, `bio`.
6. `0006_admin_ban_fields` — `banned_at`, `ban_reason`.
7. `0007_security_hardening` — Additive, idempotent: thêm `users.token_version`, tạo `refresh_tokens`, `oauth_replay_tokens`, `audit_logs`.

### 4.2. Danh sách 19 Bảng
| Nhóm | Bảng |
| :--- | :--- |
| **Curriculum & Practice** | `subjects`, `lessons`, `sgk_exercises`, `quiz_questions`, `quiz_attempts`, `lesson_resources`, `saved_simulations`, `user_lesson_progress` |
| **Users & Auth/Security** | `users`, `refresh_tokens`, `oauth_replay_tokens`, `audit_logs` |
| **Exams GDPT 2018** | `exams`, `exam_questions`, `exam_attempts` |
| **Community Marketplace** | `community_resources`, `community_ratings`, `community_comments`, `community_collections` |

> **Quy ước timestamp:** Toàn bộ cột `DateTime` lưu naive UTC qua helper `app.utils.time.utc_now()` (`datetime.now(timezone.utc).replace(tzinfo=None)`) để tương thích cả SQLite và PostgreSQL mà không thay đổi schema.

---

## 5. Kiến trúc Bảo mật (Security Remediation)

| Lớp bảo vệ | Triển khai thực tế |
| :--- | :--- |
| **Access JWT** | Ngắn hạn (`ACCESS_TOKEN_EXPIRE_MINUTES=15`), allowlist `HS256`, secret prod ≥ 32 ký tự, claims `sub`, `email`, `role`, `type`, `jti`, `iss="sagedawn-api"`, `aud="sagedawn-web"`, `ver=token_version`. Frontend giữ **chỉ trong bộ nhớ** (không lưu `localStorage`). |
| **Refresh Token & Rotation** | Token mờ CSPRNG (`secrets.token_urlsafe(48)`), lưu SHA-256 hash trong `refresh_tokens`. Trả qua cookie `HttpOnly` `sagedawn_refresh` (`Path=/api/auth`, `SameSite=COOKIE_SAMESITE`, `Secure=COOKIE_SECURE`, optional `COOKIE_DOMAIN`). Rotation nguyên tử (`WHERE revoked_at IS NULL`); phát hiện reuse sẽ thu hồi toàn bộ `family_id`. Logout hỗ trợ thu hồi 1 phiên hoặc `all_devices=true` (tăng `token_version`). |
| **CSRF Protection** | Double-submit cookie `sd_csrf` (`HttpOnly=False`, `Path=/`) + header `X-CSRF-Token` so sánh bằng `hmac.compare_digest`, kết hợp kiểm tra `Origin`/`Referer` theo allowlist `CORS_ORIGINS` trên `/api/auth/refresh` và `/api/auth/logout`. |
| **Fail-closed Dev Login & Admin** | `is_dev_auth_enabled()` chỉ trả `True` khi `APP_ENV ∈ {development, test, local}` **VÀ** `DEV_AUTH_ENABLED=true` (mặc định `false`). Không hardcode email Super Admin; bootstrap qua biến môi trường `ADMIN_EMAILS`. `dev-login` không bao giờ tự cấp `admin`/`teacher` hoặc đăng nhập vào tài khoản `admin`. |
| **Google OAuth Hardening** | Kiểm tra bắt buộc cookie `sagedawn_oauth_state` (thiếu/rỗng/lệch → `401`), lưu nonce và exchange JTI trong bảng DB `oauth_replay_tokens`, bắt buộc `email_verified` là `true`, trả mã đổi một lần qua URL fragment `/#oauth_code=`. |
| **Geometry Parser (chống RCE/DoS)** | Thay thế hoàn toàn `sp.sympify()` bằng bộ đánh giá AST chặt (`ast.parse(..., mode="eval")`: giới hạn độ dài, node count, số mũ/cơ số, chỉ cho phép `a`, `pi`, `sqrt`, `+ - * / **`). Gọi Gemini (nếu có key) kèm `HttpOptions(timeout=15000)`, rate limit `10/min`, lỗi `422` được làm sạch không lộ stack trace. |
| **Authorization, IDOR & Data Safety** | `POST /api/lessons` và `/api/admin/*` bắt buộc `require_admin`; ghi `audit_logs` cho mọi thao tác admin; thu hồi phiên ngay khi ban/hạ quyền; fail-closed với bản ghi mồ côi (`lessons`, `simulations`, `exams`); kiểm tra quyền sở hữu/`is_system` cho `linked_simulation_id`; xác thực UUID `X-Client-Session` khớp header trên endpoints claim; ẩn thông tin cá nhân trên bảng xếp hạng công khai; đồng hồ server wall-clock cho `timed_mock`. |
| **Upload & `/uploads` Static** | Giới hạn dung lượng streaming qua `BodySizeLimitMiddleware` (`2 MB` JSON / `16 MB` upload) và `MAX_PROFILE_MEDIA_BYTES=5 MB`; kiểm tra magic bytes (PDF/PNG/JPEG/WEBP/UTF-8 text chặn HTML/script/null); bỏ qua MIME từ client; refcount khi xóa file; `/uploads/*` gắn `nosniff`, `Content-Disposition: attachment` cho text/md/tệp khác và CSP sandbox cho `.pdf`/`.svg`. |
| **Headers, CORS & Runtime** | `CORSMiddleware` khai báo rõ `allow_methods`, `allow_headers` và `expose_headers` (gồm `X-Total-Count`); `SecurityHeadersMiddleware`; global exception handler trả `request_id` chuẩn hóa; `RateLimiter` sliding-window (`429` + `Retry-After`); `frontend/vercel.json` cấu hình CSP, HSTS, `X-Frame-Options: DENY`, `Referrer-Policy`, `X-Content-Type-Options: nosniff`, `Permissions-Policy: microphone=(self), camera=(), ...`. |

---

## 6. Thiết kế API & Pagination (9 Routers / 73 Endpoints)

| Nhóm Router | Prefix / Endpoints tiêu biểu | Chức năng chính |
| :--- | :--- | :--- |
| **Health** | `GET /api/health`, `GET /api/health/ready` | Liveness (`/api/health`: chỉ kiểm tra tiến trình, 0 truy vấn DB) & Readiness (`/api/health/ready`: kiểm tra DB bằng `SELECT 1`, trả `200`/`503`, dùng làm `healthCheckPath` trên Render/Railway; cả hai gắn `Cache-Control: no-store`) |
| **Subjects** | `GET /api/subjects` | Danh sách 3 môn kèm thống kê tiến độ (1 truy vấn SQL grouped, tránh N+1) |
| **Lessons & Search** | `GET /api/search`, `GET/POST /api/lessons`, `GET /api/lessons/{id}`, `POST /api/lessons/{id}/resources`, `DELETE /api/resources/{id}`, `POST /api/lessons/{id}/progress`, `POST /api/lessons/{id}/quiz-submit` | Tìm kiếm không dấu tiếng Việt (LRU cache tối đa 512 mục theo `(lesson.id, content_hash)`), CRUD bài học (admin cho `POST`), tài nguyên, tiến độ & chấm trắc nghiệm |
| **Geometry** | `POST /api/geometry/parse` | Phân tích đề hình học không gian tiếng Việt ra tọa độ, cạnh nét đứt/liền, thiết diện & số đo |
| **Simulations** | `GET/POST /api/simulations`, `DELETE /api/simulations/{id}` | Lưu và quản lý kịch bản thông số thí nghiệm (cô lập theo user/session, `author_role` lấy phía server) |
| **Auth** | `GET /api/auth/config`, `GET /api/auth/google/login`, `GET /api/auth/google/callback`, `POST /api/auth/oauth-exchange`, `POST /api/auth/google/token`, `POST /api/auth/dev-login`, `POST /api/auth/refresh`, `POST /api/auth/logout`, `GET/PATCH /api/auth/me`, `POST /api/auth/onboarding/skip`, `POST /api/auth/claim-guest-data` | OAuth 2.0, cookie refresh rotation, CSRF, claim dữ liệu khách |
| **Users & Dashboard** | `GET /api/users/me/dashboard`, `PATCH /api/users/me`, `POST /api/users/me/media`, `GET /api/users/leaderboard` | Streak theo UTC+7, phân tích chương yếu, upload avatar/banner, bảng xếp hạng ẩn PII |
| **Exams GDPT 2018** | `GET /api/exams`, `GET /api/exams/analytics/summary`, `GET /api/exams/{id}`, `POST /api/exams/{id}/attempts`, `GET /api/exam-attempts`, `POST /api/exam-attempts/claim`, `GET/PATCH /api/exam-attempts/{id}`, `POST /api/exam-attempts/{id}/check-question`, `POST /api/exam-attempts/{id}/submit` | Thi thử bấm giờ server wall-clock, luyện tập tức thì, phân tích năng lực |
| **Community & AI** | `GET/POST /api/community/resources`, `GET/DELETE /api/community/resources/{id}`, `POST .../rate`, `.../comments`, `.../save`, `.../remix`, `PATCH/DELETE /api/community/comments/{id}`, `GET /api/community/collections`, `POST /api/community/upload`, `POST /api/ai/extract-exam` | Chợ học liệu, đánh giá, bình luận/báo lỗi, remix đề, bóc tách đề AI |
| **Admin** | `GET /api/admin/stats`, CRUD `/api/admin/users` (+ `/ban`, `/unban`), `/api/admin/lessons`, `/api/admin/exams`, `/api/admin/community/resources`, `/api/admin/community/comments` | Quản trị toàn hệ thống, audit log, thu hồi phiên tức thì |

### Quy ước Pagination Tương thích ngược
Các endpoint danh sách chính hỗ trợ query params tùy chọn `limit` & `offset` và luôn trả header `X-Total-Count` (được expose trong `CORSMiddleware`):
- `GET /api/lessons` (`limit` mặc định `200`, tối đa `500`)
- `GET /api/exams` (`limit` mặc định `100`, tối đa `200`)
- `GET /api/community/resources` (`limit` mặc định `20`, tối đa `100`; trả thêm `total` trong JSON; lọc `min_rating` trực tiếp trong SQL)
- `GET /api/admin/users`, `GET /api/admin/lessons`, `GET /api/admin/exams`, `GET /api/admin/community/resources`, `GET /api/admin/community/comments` (`limit` mặc định `100` hoặc `200`, tối đa `500` / `200` cho exams)

Khi không có từ khóa tìm kiếm tiếng Việt không dấu `q`, các endpoint thực hiện `COUNT(*)` và `OFFSET/LIMIT` trực tiếp trong SQL (sử dụng `selectinload` cho quan hệ 1-N `Exam.questions`). Khi có `q`, lọc tiếng Việt không dấu chạy sau tiền lọc SQL và vẫn trả `X-Total-Count` đầy đủ trước khi cắt trang.

---

## 7. Cấu phần Dùng chung & Chất lượng Mã nguồn Backend

- `backend/app/utils/text.py` — `normalize_vn()` dùng chung giữa `lessons.py`, `admin.py`, `community.py`, `exams.py` (loại bỏ phụ thuộc chéo giữa các router; `lessons.py` giữ re-export tương thích ngược).
- `backend/app/utils/time.py` — `utc_now()` thay thế `datetime.utcnow()` đã lỗi thời.
- **LRU Cache có giới hạn** trong `lessons.py` — `OrderedDict` tối đa `512` phần tử, khóa `(lesson.id, content_hash)` SHA-256 rút gọn, có `threading.Lock` bảo vệ an toàn khi chạy đa luồng và tự động mất hiệu lực khi sửa bất kỳ trường tìm kiếm nào.
- **Chuẩn HTTP status** — chuyển sang `HTTP_422_UNPROCESSABLE_CONTENT` và `HTTP_413_CONTENT_TOO_LARGE` theo Starlette hiện đại.
- **Linter** — `backend/pyproject.toml` cấu hình `[tool.ruff]` (`select = ["E", "F", "W", "B", "DTZ003"]`, bỏ qua có chủ đích `E501`, `E741`, `B008` cho FastAPI và exclude file seed dữ liệu chương trình).

---

## 8. Kiểm thử & Giới hạn Vận hành Đã biết

### Lệnh kiểm tra chuẩn
```bash
# Backend tests & lint
backend/.venv/bin/pytest backend/tests/
cd backend && ruff check app/ tests/ && cd ..

# Kiểm tra migration offline SQL cho PostgreSQL
DATABASE_URL="postgresql+psycopg2://u:p@localhost:5432/sagedawn?sslmode=require" \
  AUTO_CREATE_TABLES=false PYTHONPATH=backend \
  backend/.venv/bin/alembic -c backend/alembic.ini upgrade head --sql

# Frontend type-check, lint, unit tests & production build
npm --prefix frontend run typecheck
npm --prefix frontend run lint
npm --prefix frontend run test
npm --prefix frontend run build
```

### Giới hạn & Lưu ý triển khai Production
- **Rate Limiter trong bộ nhớ**: `backend/app/security.py` dùng sliding-window in-memory store; nếu chạy nhiều worker/replica trên production nên chuyển backend lưu trữ sang Redis.
- **Proxy `frontend/vercel.json`**: Hai rewrite `/api/:path*` và `/uploads/:path*` trỏ tới backend production `https://sagedawn.onrender.com`. Nếu bật Cloudflare R2/S3 cho file upload, bổ sung origin CDN/R2 vào directive `frame-src` nếu muốn preview PDF nhúng trực tiếp.
- **Môi trường ngoài sandbox**: Neon PostgreSQL live, Cloudflare R2/S3 live và Google OAuth thực tế cần kiểm tra smoke-test bằng credentials production của chủ dự án.
- **Biến môi trường bắt buộc khi lên production**: `APP_ENV=production`, `AUTO_CREATE_TABLES=false`, `DEV_AUTH_ENABLED=false`, `JWT_SECRET_KEY` (ngẫu nhiên ≥ 32 ký tự), `ADMIN_EMAILS`, `CORS_ORIGINS`, `FRONTEND_URL`, `GOOGLE_REDIRECT_URI` (`https://<domain-vercel-chính-thức>/api/auth/google/callback` khi dùng proxy same-origin Vercel với `VITE_API_BASE_URL` trống), `COOKIE_SAMESITE=lax`, `COOKIE_SECURE=true`, và cấu hình `FORWARDED_ALLOW_IPS` đúng CIDR của reverse proxy.

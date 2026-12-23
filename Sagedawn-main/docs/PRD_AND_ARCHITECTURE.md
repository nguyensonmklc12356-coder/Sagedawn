# Sagedawn v2 — Product Requirements Document & System Architecture

> **Phiên bản:** v2.0 (Full-Stack Production Upgrade)  
> **Đối tượng mục tiêu:** Học sinh THPT Việt Nam (Lớp 10, 11, 12) & Giáo viên — bám sát 3 bộ sách giáo khoa (**Kết nối tri thức – KNTT**, **Chân trời sáng tạo – CTST**, **Cánh diều – CD**) cho 3 môn **Toán – Vật lý – Hóa học**.  
> **Triết lý kỹ thuật:** Pragmatic Solo-Dev Architecture — ít dịch vụ vận hành, type-safe end-to-end, chi phí gần \$0 ở giai đoạn đầu, mở rộng tuyến tính khi có user.

---

## 1. Tổng quan Kiến trúc Hệ thống & Tech Stack (Solo-Dev Optimal)

### 1.1. Sơ đồ Kiến trúc Tổng thể

```mermaid
flowchart LR
    subgraph Client ["Browser (Next.js App Router + React 19)"]
        UI["4-Step Flow & Split-View 50/50"]
        Lab2D["2D Canvas/SVG Labs\n(Lý 10/11, Hóa 11, Toán 12)"]
        Lab3D["Three.js / R3F 3D Lab\n(Hình học không gian Toán 11)"]
        GeoEngine["Deterministic Geometry Engine\n(Shared TS Package)"]
        UI --> Lab2D
        UI --> Lab3D
        Lab3D --> GeoEngine
    end

    subgraph Backend ["Next.js Route Handlers / API (Vercel / Node.js)"]
        API["REST API (/api/v1/*)"]
        Auth["Auth & RBAC Middleware\n(JWT / Session Cookie)"]
        GeoParser["Tier-1 AI Parser\n(@google/genai)"]
        DynEngine["Dynamic Exercise & Grading Engine"]
        API --> Auth
        API --> GeoParser
        API --> DynEngine
        DynEngine --> GeoEngine
    end

    subgraph Data ["Managed Infrastructure"]
        DB[("PostgreSQL (Neon / Supabase)\n+ Drizzle ORM")]
        Cache[("Upstash Redis\n(Rate-limit + AI Parse Cache)")]
        Storage[("Object Storage\n(Cloudflare R2 / Supabase Storage)")]
    end

    Client <-->|HTTPS JSON| API
    API <--> DB
    API <--> Cache
    Client -->|Presigned PUT/GET| Storage
    API -->|Signed URL| Storage
    GeoParser <-->|v1 Interactions API| Gemini["Google Gemini API\n(gemini-3.5-flash-lite / gemini-4-hydrogen)"]
```

### 1.2. Tech Stack Đề Xuất cho 1 Lập trình viên Solo

| Tầng | Công nghệ đề xuất | Lý do tối ưu cho Solo Dev |
| :--- | :--- | :--- |
| **Full-stack Framework** | **Next.js (App Router) + TypeScript** | 1 repo duy nhất cho Frontend, REST API (`/api/v1/*`), SSR SEO cho trang bài học công khai, share code trực tiếp (`packages/core` hoặc `src/lib/*`). |
| **UI & Math Rendering** | **Tailwind CSS + shadcn/ui + KaTeX** | Tốc độ dựng giao diện Split-View 50/50 và CMS rất nhanh; KaTeX render công thức Toán/Lý/Hóa nhẹ và nhanh hơn MathJax. |
| **Simulation Engines** | **Three.js (`@react-three/fiber` + `drei`)** + **HTML5 Canvas / SVG** | Giữ nguyên lõi 5 mô phỏng v1, bọc trong adapter `SimulationBridge` chuẩn hóa `params` & `breakItFlags`. |
| **AI SDK** | **`@google/genai` (>= 3.5.0)** | Dùng `ai.interactions.create()` với `response_format` JSON Schema; model mặc định `gemini-3.5-flash-lite` (nhanh, rẻ), fallback `gemini-4-hydrogen` cho đề bài phức tạp. |
| **Database & ORM** | **PostgreSQL (Supabase hoặc Neon) + Drizzle ORM** | Quan hệ chặt chẽ cho bài học/SGK, hỗ trợ `JSONB` cho thông số mô phỏng & schema hình học; Drizzle nhẹ, migration rõ ràng, zero cold-start overhead. |
| **Auth & Storage** | **Auth.js / Supabase Auth** + **Cloudflare R2** (hoặc Supabase Storage) | Lưu PDF/ảnh giáo viên & học sinh qua Presigned URL để server API không bị nghẽn băng thông upload. |
| **Deploy & Monitoring** | **Vercel** + **Upstash Redis** + **Sentry** | Deploy git-push trong 60s; Redis cache kết quả AI parse hình học theo hash đề bài để tiết kiệm token Gemini. |

---

## 2. Nâng cấp Lõi AI Phân tích Hình học 3D (Toán 11)

### 2.1. Vấn đề ở Prototype v1 & Mục tiêu v2
Ở v1, việc để LLM trực tiếp sinh tọa độ $(x, y, z)$ hoặc mã vẽ Three.js dễ gặp lỗi sai hình học (không đồng phẳng, sai giao điểm thiết diện, lệch góc vuông) và khó sinh lời giải chính xác.

**Giải pháp v2: Pipeline 2 Tầng (Neuro-Symbolic Geometry Pipeline)**
- **Tầng 1 (Semantic Extraction — LLM):** Chỉ làm nhiệm vụ hiểu ngôn ngữ tự nhiên tiếng Việt và ánh xạ sang **Geometric JSON Schema** có cấu trúc chặt chẽ. LLM **không** tự tính tọa độ $(x, y, z)$.
- **Tầng 2 (Deterministic Geometry Engine — Pure TypeScript):** Nhận Geometric JSON, giải hệ ràng buộc để tính tọa độ $(x, y, z)$ chính xác, tự động dựng đa giác thiết diện, tính khoảng cách/góc và sinh lời giải từng bước kèm phép kiểm chứng vector.

```mermaid
flowchart TD
    Input["Đề bài tiếng Việt\n(VD: Cho hình chóp S.ABCD có đáy là hình vuông cạnh a, SA ⊥ (ABCD), SA = a√2...)"]
    Cache{"Redis Cache\nSHA-256(normalized_text)"}
    T1["Tầng 1: Gemini API\n(@google/genai + JSON Schema)"]
    Val{"Zod + Topological\nValidator"}
    T2["Tầng 2: Deterministic Geometry Engine\n1. Coordinate Solver\n2. Plane & Section Clipper\n3. Metric & Proof Generator"]
    Out["Output đồng bộ:\n• Scene 3D Nodes & Edges\n• Section Polygon Mesh\n• Step-by-step LaTeX Solution"]

    Input --> Cache
    Cache -->|Hit| T2
    Cache -->|Miss| T1
    T1 --> Val
    Val -->|Valid| T2
    Val -->|Invalid / Ambiguous| Retry["1x Auto-repair prompt\nhoặc trả lỗi gợi ý sửa đề"]
    T2 --> Out
```

### 2.2. Tầng 1: Geometric JSON Schema Chuẩn

Schema được thiết kế bao phủ >90% dạng bài Hình học không gian Toán 11 (Chóp tam giác/tứ giác, Lăng trụ đứng/xiên, Hộp chữ nhật/Lập phương, Thiết diện, Góc, Khoảng cách).

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "title": "GeometryProblemSpec",
  "type": "object",
  "required": ["solid", "points", "planes", "targets"],
  "properties": {
    "unitScale": {
      "type": "object",
      "description": "Chuẩn hóa tham số chữ (a, b) về hệ số để dựng hình; giữ symbolicExpr để hiển thị lời giải",
      "properties": {
        "symbol": { "type": "string", "default": "a" },
        "defaultNumeric": { "type": "number", "default": 4 }
      }
    },
    "solid": {
      "type": "object",
      "required": ["kind", "base", "apexOrTop"],
      "properties": {
        "kind": {
          "type": "string",
          "enum": ["pyramid", "prism", "tetrahedron", "cuboid", "cube"]
        },
        "base": {
          "type": "object",
          "required": ["shape", "vertices", "dimensions"],
          "properties": {
            "shape": {
              "type": "string",
              "enum": [
                "equilateral_triangle",
                "right_triangle",
                "isosceles_triangle",
                "general_triangle",
                "square",
                "rectangle",
                "rhombus",
                "parallelogram",
                "right_trapezoid",
                "isosceles_trapezoid"
              ]
            },
            "vertices": {
              "type": "array",
              "items": { "type": "string" },
              "example": ["A", "B", "C", "D"]
            },
            "rightAngleAt": { "type": "string", "nullable": true },
            "dimensions": {
              "type": "object",
              "additionalProperties": { "type": "number" },
              "example": { "AB": 1, "AD": 2, "angleBAD": 60 }
            }
          }
        },
        "apexOrTop": {
          "type": "object",
          "required": ["vertices", "altitude"],
          "properties": {
            "vertices": { "type": "array", "items": { "type": "string" }, "example": ["S"] },
            "altitude": {
              "type": "object",
              "required": ["footType", "heightExpr", "heightValue"],
              "properties": {
                "footType": {
                  "type": "string",
                  "enum": [
                    "vertex",
                    "midpoint_of_edge",
                    "center_of_base",
                    "centroid_of_base",
                    "orthocenter_of_base",
                    "ratio_on_edge",
                    "regular_solid",
                    "slant_angle_with_base"
                  ]
                },
                "footTarget": { "type": "string", "example": "A" },
                "edgeRef": { "type": "array", "items": { "type": "string" } },
                "ratio": { "type": "number" },
                "heightExpr": { "type": "string", "example": "a*sqrt(2)" },
                "heightValue": { "type": "number", "example": 1.41421356 }
              }
            }
          }
        }
      }
    },
    "points": {
      "type": "array",
      "description": "Các điểm dựng thêm trên cạnh, mặt hoặc không gian",
      "items": {
        "type": "object",
        "required": ["name", "construction"],
        "properties": {
          "name": { "type": "string", "example": "M" },
          "construction": {
            "type": "string",
            "enum": ["midpoint", "ratio_on_segment", "centroid", "projection", "intersection_line_plane"]
          },
          "refs": { "type": "array", "items": { "type": "string" }, "example": ["S", "C"] },
          "ratio": {
            "type": "number",
            "description": "k sao cho vec(AM) = k * vec(AB), với midpoint thì k = 0.5"
          }
        }
      }
    },
    "planes": {
      "type": "array",
      "description": "Mặt phẳng cần dựng hoặc mặt phẳng cắt thiết diện",
      "items": {
        "type": "object",
        "required": ["label", "definitionType"],
        "properties": {
          "label": { "type": "string", "example": "(P)" },
          "definitionType": {
            "type": "string",
            "enum": ["three_points", "point_and_parallel_plane", "point_and_perpendicular_line", "point_and_two_parallel_lines"]
          },
          "points": { "type": "array", "items": { "type": "string" }, "example": ["A", "M", "N"] },
          "parallelPlanePoints": { "type": "array", "items": { "type": "string" } },
          "normalLine": { "type": "array", "items": { "type": "string" } },
          "computeSection": { "type": "boolean", "default": true }
        }
      }
    },
    "targets": {
      "type": "array",
      "items": {
        "type": "object",
        "required": ["type", "operands"],
        "properties": {
          "type": {
            "type": "string",
            "enum": [
              "section_polygon",
              "distance_point_to_plane",
              "distance_skew_lines",
              "angle_line_plane",
              "angle_two_planes",
              "volume_solid"
            ]
          },
          "operands": {
            "type": "object",
            "example": { "point": "A", "plane": "(SBC)" }
          }
        }
      }
    },
    "ambiguities": {
      "type": "array",
      "description": "Các thông số đề thiếu hoặc mơ hồ cần engine gán giá trị mặc định thông minh",
      "items": { "type": "string" }
    }
  }
}
```

#### Cách gọi Gemini API Tầng 1 (`@google/genai`)

```typescript
import { GoogleGenAI } from "@google/genai";

const ai = new GoogleGenAI({ apiKey: process.env.GEMINI_API_KEY });

export async function parseVietnameseGeometry(problemText: string) {
  const response = await ai.interactions.create({
    model: "gemini-3.5-flash-lite",
    system_instruction:
      "Bạn là bộ phân tích cú pháp hình học không gian THPT Việt Nam. " +
      "Chuyển đề bài tiếng Việt sang Geometric JSON Schema. " +
      "Quy đổi đơn vị tham số a = 1 thành số thực tương ứng trong heightValue/dimensions, giữ nguyên biểu thức chữ trong heightExpr. " +
      "Nếu đề thiếu số đo cụ thể (ví dụ chỉ nói 'hình chóp S.ABCD đáy hình vuông'), đặt mặc định hợp lý và ghi chú vào ambiguities.",
    input: problemText,
    response_format: {
      type: "text",
      mime_type: "application/json",
      schema: GEOMETRY_JSON_SCHEMA,
    },
    store: false,
  });

  return JSON.parse(response.output_text ?? "{}");
}
```

> **Lưu ý kiểm soát chi phí & độ tin cậy:**
> 1. Chuẩn hóa chuỗi đầu vào (`trim`, gộp khoảng trắng) → băm SHA-256 → cache trong Redis 30 ngày. Một lớp học cùng giải 1 bài SGK chỉ tốn đúng 1 lần gọi Gemini API.
> 2. Nếu Zod validator hoặc Topological Validator phát hiện lỗi (VD: điểm tham chiếu `M` chưa được định nghĩa, tỉ lệ `ratio <= 0` hoặc `>= 1` cho đoạn nội tại), gửi 1 lần auto-repair prompt kèm message lỗi cụ thể sang `gemini-4-hydrogen`.

---

### 2.3. Tầng 2: Deterministic Geometry Engine (`src/lib/geometry-engine`)

Tầng 2 hoàn toàn deterministic (không gọi AI), chạy được cả trên **Node.js (API)** lẫn **Browser (Interactive Slider / Break-it Mode)** dưới 5ms.

#### Bước 1: Canonical Coordinate Placement (Đặt hệ trục $Oxyz$ tối ưu)
Quy ước nhất quán cho mặt đáy nằm trên mặt phẳng $z = 0$ (chuyển sang tọa độ Three.js $(x, z_{\text{height}}, -y)$ ở lớp adapter render):
- **Đáy hình vuông / chữ nhật $ABCD$:** $A(0,0,0)$, $B(L,0,0)$, $C(L,W,0)$, $D(0,W,0)$.
- **Đáy hình thoi / bình hành $ABCD$ (góc $\alpha = \widehat{BAD}$):** $A(0,0,0)$, $B(L,0,0)$, $D(W\cos\alpha, W\sin\alpha, 0)$, $C = B + D - A$.
- **Đáy tam giác vuông tại $A$:** $A(0,0,0)$, $B(c,0,0)$, $C(0,b,0)$.
- **Đáy tam giác đều cạnh $a$:** $A(0,0,0)$, $B(a,0,0)$, $C(a/2, a\sqrt{3}/2, 0)$.
- **Chân đường cao $H$:** Tính chính xác theo `footType` (trùng đỉnh, trung điểm cạnh, tâm đáy, trọng tâm $G = \frac{A+B+C}{3}$, trực tâm tam giác bằng giải hệ trực giao 2D, hoặc tỷ lệ đoạn). Đỉnh $S = (H_x, H_y, h)$.
- **Lăng trụ đứng/xiên:** Đỉnh trên $A' = A + \vec{v}_{\text{lateral}}$, $B' = B + \vec{v}_{\text{lateral}}, \dots$ với $\vec{v}_{\text{lateral}} = S - H$.

#### Bước 2: Construction Solver (Tính điểm phụ)
Duyệt mảng `points` theo thứ tự phụ thuộc (topological sort):
- `midpoint(P, Q)` $\Rightarrow \frac{P + Q}{2}$
- `ratio_on_segment(P, Q, k)` $\Rightarrow P + k(Q - P)$
- `projection(P, plane)` $\Rightarrow P - \frac{\vec{n}\cdot(P - P_0)}{\|\vec{n}\|^2}\vec{n}$
- `intersection_line_plane(P, Q, plane)` $\Rightarrow$ giải $t = \frac{\vec{n}\cdot(P_0 - P)}{\vec{n}\cdot(Q - P)}$ (kiểm tra $|\vec{n}\cdot(Q-P)| < \varepsilon \Rightarrow$ song song/nằm trong).

#### Bước 3: Automated Section Builder (Thuật toán Dựng Thiết Diện)
Cho đa diện lồi $\mathcal{P}$ gồm tập đỉnh $V$, tập cạnh $E$, tập mặt $F$, và mặt phẳng cắt $\Pi: \vec{n}\cdot X + d = 0$:
1. **Tính giá trị ký khoảng cách** $s_i = \vec{n}\cdot V_i + d$ với mọi đỉnh $V_i \in V$ (làm tròn về $0$ nếu $|s_i| < 10^{-7}$).
2. **Tìm tập điểm cắt trên cạnh & đỉnh:**
   - Nếu $|s_i| = 0$: đỉnh $V_i$ thuộc thiết diện.
   - Với mỗi cạnh $(V_i, V_j) \in E$: nếu $s_i \cdot s_j < 0$, giao điểm $I = V_i + \frac{|s_i|}{|s_i| + |s_j|}(V_j - V_i)$. Gắn metadata `onEdge: [Vi, Vj]` và `faceIds` chứa cạnh này.
3. **Khử trùng lặp** các điểm cắt có khoảng cách $< 10^{-6}$.
4. **Phân loại trường hợp suy biến (Break-it / Degenerate Check):**
   - Số điểm cắt $= 0$: Không cắt.
   - Số điểm cắt $= 1$: Cắt tại 1 đỉnh (tiếp xúc điểm).
   - Số điểm cắt $= 2$: Cắt theo 1 cạnh/đoạn thẳng.
   - Số điểm cắt $\ge 3$: Nếu tất cả điểm nằm trên cùng 1 mặt của đa diện $\Rightarrow$ trùng mặt; ngược lại là **đa giác thiết diện**.
5. **Sắp xếp thứ tự vòng đa giác thiết diện (Convex Coplanar Ordering):**
   - Tính tâm $C = \frac{1}{k}\sum I_m$.
   - Dựng hệ cơ sở trực chuẩn $(\vec{u}, \vec{v})$ trên mặt phẳng $\Pi$ (với $\vec{u} = \frac{I_0 - C}{\|I_0 - C\|}$, $\vec{v} = \hat{n} \times \vec{u}$).
   - Sắp xếp các điểm $I_m$ tăng dần theo góc cực $\theta_m = \operatorname{atan2}((I_m - C)\cdot\vec{v}, (I_m - C)\cdot\vec{u})$.
   - Xuất danh sách đỉnh đa giác + các đoạn giao tuyến từng mặt (vẽ nét liền/nét đứt chính xác trên Three.js!).

#### Bước 4: Metric & Step-by-Step Solution Generator
Engine tính các đại lượng bằng đại số vector chuẩn xác và format thành các bước giải LaTeX:
- **Khoảng cách điểm $M$ đến mặt phẳng $(PQR)$:**
  - $\vec{n} = \overrightarrow{PQ} \times \overrightarrow{PR}$
  - $d(M, (PQR)) = \frac{|\vec{n} \cdot \overrightarrow{PM}|}{\|\vec{n}\|}$
- **Khoảng cách 2 đường thẳng chéo nhau $d_1(A, B)$ và $d_2(C, D)$:**
  - $\vec{u}_1 = \overrightarrow{AB}, \vec{u}_2 = \overrightarrow{CD}$, kiểm tra $\vec{u}_1 \times \vec{u}_2 \neq \vec{0}$
  - $d(d_1, d_2) = \frac{|(\vec{u}_1 \times \vec{u}_2)\cdot \overrightarrow{AC}|}{\|\vec{u}_1 \times \vec{u}_2\|}$
- **Góc đường thẳng – mặt phẳng & góc hai mặt phẳng:** dùng $\arcsin$ / $\arccos$ của tích vô hướng chuẩn hóa.
- **Nhận diện số đẹp (Rational/Radical Matcher):** Chuyển kết quả float (khi `unitScale = 1`) qua bảng nhận dạng $\sqrt{p/q}$ cho $p, q \le 144$ (VD: `0.70710678` $\rightarrow \frac{\sqrt{2}}{2}a$, `0.57735026` $\rightarrow \frac{\sqrt{3}}{3}a$), giúp lời giải hiển thị chuẩn mực như sách giáo khoa Việt Nam.

---

## 3. Hệ thống Bài tập Thông số Động & Chế độ Sandbox ("Break-it Mode")

### 3.1. Cơ chế Bài tập Thông số Động (Dynamic Parameter Exercises)

Mỗi bài tập trong hệ thống không lưu text cứng mà lưu dưới dạng **Exercise Template** có biến số, miền ràng buộc, công thức đáp án và ánh xạ trực tiếp tới Simulation Lab.

```typescript
interface DynamicExerciseTemplate {
  id: string;
  simType: "geometry_3d" | "cubic_func" | "spring_pendulum" | "projectile_drag" | "acid_base_titration";
  promptTemplate: string; // VD: "Một con lắc lò xo có độ cứng $k = {{k}}$ N/m, vật nặng $m = {{m}}$ kg dao động với biên độ $A = {{A}}$ cm..."
  variables: Record<string, {
    min: number;
    max: number;
    step: number;
    unit: string;
    choices?: number[]; // Tùy chọn sinh số đẹp (VD: [10, 20, 40, 50])
  }>;
  constraints?: string[]; // Biểu thức điều kiện để bài toán hợp lệ, VD: "v0 * sin(theta) > 0"
  simParamMapping: Record<string, string>; // Map biến đề bài -> prop của Lab, VD: { "k": "stiffness", "m": "mass" }
  answerFormula: string; // Biểu thức tính đáp án đúng (evaluate an toàn bằng mathjs sandbox)
  solutionStepsTemplate: string[]; // Các bước giải KaTeX có placeholder {{derived.omega}}
  tolerancePercent: number; // Sai số cho phép khi học sinh nhập số (VD: 1%)
}
```

#### Luồng đồng bộ 2 chiều (Bidirectional Sync):
1. **Đề bài $\rightarrow$ Lab (Practice Mode):** Học sinh bấm **"Thử số liệu mới"** $\rightarrow$ Client/Server sinh `seed` mới $\rightarrow$ Render đề bài KaTeX + tự động đẩy `simParams` qua URL/React Context vào phòng Lab bên phải. Học sinh nhấn Play để quan sát hiện tượng đúng với số liệu vừa sinh trước khi chọn đáp án.
2. **Lab $\rightarrow$ Kiểm chứng (Explore Mode):** Học sinh tự chỉnh slider trên Lab; hệ thống tính toán lại các đại lượng đầu ra (`derivedMetrics`) theo thời gian thực để học sinh đối chiếu với công thức lý thuyết.

### 3.2. Chế độ Sandbox & "Break-it Mode" (Phá Giới Hạn Có Chủ Đích)

**Mục tiêu sư phạm:** Cho phép học sinh đặt các thông số "cực đoan" hoặc "phi thực tế" mà đời thực/SGK không làm được để hiểu sâu bản chất giới hạn của định luật và mô hình toán học, đồng thời bảo vệ UI/Canvas không bao giờ bị `NaN`, `Infinity` hay treo tab.

#### Kiến trúc "Break-it Guardrail"

```typescript
interface SimulationGuardrail {
  paramKey: string;
  normalRange: [number, number];
  breakItRange: [number, number]; // Mở rộng khi bật Sandbox Break-it Mode
  triggers: Array<{
    condition: (params: Record<string, number>) => boolean;
    severity: "info" | "warning" | "limit";
    badge: string;
    explanationVi: string; // Giải thích bản chất khoa học khi phá giới hạn
    visualOverride?: string; // Hành vi render đặc biệt (VD: "zero_gravity_trail", "overflow_beaker")
  }>;
}
```

#### Bảng Kịch bản Break-it Mode cho 5 Mô phỏng Hiện có:

| Mô phỏng | Thông số phá giới hạn | Hành vi Vật lý/Toán học thực thi | Cảnh báo Sư phạm (Pedagogical Alert) |
| :--- | :--- | :--- | :--- |
| **1. Ném xiên có lực cản (Lý 10)** | $g = 0\text{ m/s}^2$ | Bỏ gia tốc trọng trường; nếu $k=0$ vật bay thẳng đều vô tận (camera auto-zoom hoặc clamp viewport tại $t_{\max}$); nếu $k>0$ vật chuyển động chậm dần đều theo phương $\vec{v}_0$ và dừng lơ lửng. | *"Không trọng lực ($g = 0$): Vật không rơi xuống! Nếu không có lực cản, quỹ đạo trở thành đường thẳng theo Định luật I Newton."* |
| | $k_{\text{drag}} \gg 1$ (lực cản cực đại) | Vật gần như khựng lại ngay sau khi rời nòng, rơi thẳng đứng xuống đất với vận tốc giới hạn rất nhỏ. | *"Lực cản không khí quá lớn triệt tiêu động năng ban đầu cực nhanh — tương tự thả một tờ giấy hoặc quả bóng bay."* |
| **2. Con lắc lò xo & Năng lượng (Lý 11)** | $k \to 0$ (lò xo mất đàn hồi) hoặc $A > A_{\text{elastic}}$ | Nếu $k=0$: $\omega = 0$, ngừng dao động điều hòa. Nếu biên độ $A$ vượt giới hạn đàn hồi: hiệu ứng "đứt/giãn vĩnh viễn lò xo", đồ thị cơ năng chuyển sang cảnh báo phi tuyến. | *"Vượt giới hạn đàn hồi (Định luật Hooke không còn đúng): $F = -kx$ chỉ áp dụng trong giới hạn đàn hồi của vật liệu."* |
| **3. Chuẩn độ Acid–Base (Hóa 11)** | Đổ dư Axit/Bazơ cực đại ($V_{\text{titrant}} \gg V_{\text{eq}} \times 3$) | pH tiệm cận nhanh về $0$ hoặc $14$ (logarit bão hòa theo nồng độ thực $C_0$); hiệu ứng dung dịch đổi màu bão hòa + vạch tràn bình nón. | *"Vượt quá điểm tương đương: Dung dịch dư chất chuẩn hoàn toàn, pH bị chi phối bởi nồng độ chất dư nên đường cong chuẩn độ đi ngang."* |
| **4. Khảo sát hàm bậc 3 (Toán 12)** | $a = 0$ (hệ số bậc 3 bằng 0) | Tự động chuyển mô phỏng sang Parabol $y = bx^2 + cx + d$, ẩn điểm uốn, cập nhật lại bảng biến thiên 1 cực trị. | *"Suy biến bậc: Khi $a = 0$, hàm số không còn là hàm bậc 3 mà trở thành hàm bậc 2 (Parabol), mất tâm đối xứng (điểm uốn)."* |
| **5. Hình học 3D (Toán 11)** | Mặt phẳng cắt đi qua đỉnh chóp $S$ hoặc song song mặt đáy không giao | Nếu qua $S$ và 1 điểm đáy: thiết diện suy biến thành đoạn thẳng/điểm; Engine tô sáng điểm tiếp xúc thay vì crash mesh tam giác rỗng. | *"Thiết diện suy biến: Mặt phẳng chỉ tiếp xúc khối chóp tại đỉnh hoặc một cạnh, chưa tạo thành đa giác khép kín."* |

---

## 4. Quản lý Học tập, Tài nguyên & CMS Nhẹ (Backend-driven)

### 4.1. Phân quyền & Chức năng Tài khoản (RBAC)
Hệ thống có 3 vai trò gọn nhẹ:
- **`student` (Học sinh):**
  - Lưu tiến độ bài học (`not_started` / `in_progress` / `completed`) + % thời gian/tab đã học.
  - Lưu lịch sử làm bài trắc nghiệm & bài tập động (`quiz_attempts`), xem lại câu sai kèm lời giải.
  - Bookmark công thức/bài học, tạo ghi chú cá nhân và upload ảnh/PDF bài làm gắn theo từng bài học (`user_resources`).
  - Lưu trạng thái mô phỏng tâm đắc (`saved_simulations` — VD: góc ném tối ưu, thiết diện bài tập về nhà) để chia sẻ link cho bạn bè/giáo viên.
- **`teacher` (Giáo viên):**
  - Toàn bộ quyền của học sinh + truy cập **CMS nhẹ (`/cms`)**.
  - Thêm/sửa/ẩn bài học mới theo Lớp (10/11/12), Bộ sách (KNTT/CTST/CD), Môn học.
  - Soạn thảo tab **Lý thuyết** (Markdown + KaTeX preview realtime), **Bài tập SGK**, **Ngân hàng câu hỏi** (tĩnh hoặc Dynamic Parameter JSON).
  - Upload tài liệu giảng dạy (PDF đề cương, slide, ảnh thí nghiệm) gắn vào tab **Nguồn & Tài liệu** của từng bài.
- **`admin`:** Quản lý phân quyền giáo viên, duyệt tài liệu công khai.

### 4.2. Luồng Upload Tài nguyên An toàn & Nhẹ Server (Presigned URL Flow)

```mermaid
sequenceDiagram
    participant U as Client (Student/Teacher)
    participant API as Next.js API
    participant R2 as Cloudflare R2 / S3
    participant DB as PostgreSQL

    U->>API: POST /api/v1/resources/presign {lessonId, fileName, mimeType, sizeBytes}
    API->>API: Validate RBAC, MIME (pdf/png/jpg/webp), size <= 10MB
    API->>R2: Tạo Presigned PUT URL (expire 5 phút)
    API-->>U: { uploadUrl, objectKey, resourceId }
    U->>R2: PUT file binary trực tiếp lên R2
    U->>API: POST /api/v1/resources/confirm { resourceId }
    API->>DB: Lưu record status = "active" vào bảng user_resources
    API-->>U: { resource }
```

---

## 5. Thiết kế Database Schema (PostgreSQL + Drizzle ORM)

### 5.1. Sơ đồ Quan hệ Thực thể (ERD)

```mermaid
erDiagram
    users ||--o{ quiz_attempts : "takes"
    users ||--o{ user_resources : "uploads/notes"
    users ||--o{ saved_simulations : "saves"
    users ||--o{ lesson_progress : "tracks"
    users ||--o{ lessons : "authors"

    subjects ||--o{ lessons : "contains"
    lessons ||--o{ exercises : "has"
    lessons ||--o{ quiz_attempts : "evaluated_in"
    lessons ||--o{ user_resources : "attached_to"
    lessons ||--o{ saved_simulations : "linked_to"
    lessons ||--o{ lesson_progress : "tracked_by"

    users {
        uuid id PK
        string email UK
        string password_hash
        string full_name
        enum role "student | teacher | admin"
        int default_grade "10 | 11 | 12"
        enum default_book "KNTT | CTST | CD"
        timestamp created_at
    }

    subjects {
        uuid id PK
        string code UK "math | physics | chemistry"
        string name
        int grade "10 | 11 | 12"
        string icon
        int sort_order
    }

    lessons {
        uuid id PK
        uuid subject_id FK
        uuid author_id FK
        string slug UK
        string title
        enum textbook_series "KNTT | CTST | CD | ALL"
        int grade
        string chapter_name
        int sort_order
        string sim_type "geometry_3d | cubic_func | spring_pendulum | projectile_drag | acid_base_titration | none"
        jsonb default_sim_params
        text theory_markdown
        jsonb formulas_json
        enum status "draft | published"
        timestamp updated_at
    }

    exercises {
        uuid id PK
        uuid lesson_id FK
        enum kind "sgk | quiz_static | quiz_dynamic"
        string source_label "VD: Bài 2 trang 45 SGK KNTT"
        text prompt_template
        jsonb dynamic_spec "variables, simParamMapping, answerFormula"
        jsonb options_json "Cho trắc nghiệm A/B/C/D"
        text answer_key
        text solution_markdown
        int difficulty "1 | 2 | 3"
    }

    quiz_attempts {
        uuid id PK
        uuid user_id FK
        uuid lesson_id FK
        int score
        int total_questions
        int duration_sec
        jsonb answers_detail "questionId, seed, userAnswer, isCorrect"
        timestamp submitted_at
    }

    user_resources {
        uuid id PK
        uuid user_id FK
        uuid lesson_id FK
        enum resource_type "pdf | image | note | bookmark"
        enum visibility "private | class_public"
        string title
        text content_markdown
        string file_key
        string mime_type
        int size_bytes
        enum status "pending | active"
        timestamp created_at
    }

    saved_simulations {
        uuid id PK
        uuid user_id FK
        uuid lesson_id FK
        string title
        string sim_type
        jsonb params_json
        jsonb geometry_spec_json "Lưu đề 3D đã parse"
        boolean is_break_it_mode
        string share_code UK
        timestamp created_at
    }

    lesson_progress {
        uuid user_id PK,FK
        uuid lesson_id PK,FK
        enum status "not_started | in_progress | completed"
        int best_quiz_score
        timestamp last_visited_at
    }
```

### 5.2. Chi tiết Các Bảng Chính & Indexes Quan trọng

1. **`users`**:
   - Index: `UNIQUE(email)`
   - Lưu `default_grade` (`10 | 11 | 12`) và `default_book` (`KNTT | CTST | CD`) để khi học sinh đăng nhập vào bước 1 (Chào hỏi) tự động pre-select cấu hình cũ.
2. **`subjects`**:
   - Lưu danh mục 3 môn theo khối lớp (hoặc 3 môn gốc kết hợp filter `grade` trong `lessons`). Index `UNIQUE(code, grade)`.
3. **`lessons`**:
   - Index: `(subject_id, grade, textbook_series, status, sort_order)` + Full-text index (GIN trên `title` & `chapter_name` bằng `simple` config hoặc `pg_trgm` để tìm kiếm tiếng Việt không dấu/có dấu nhanh).
   - `default_sim_params` (`JSONB`): cấu hình mặc định khi mở Split-View 50/50.
   - `formulas_json` (`JSONB`): mảng `{ id, name, latex, note }` để học sinh bấm bookmark trực tiếp từng công thức.
4. **`exercises`**:
   - Index: `(lesson_id, kind, difficulty)`.
   - Phân biệt rõ 3 loại qua `kind`:
     - `sgk`: Bài tập giải tự luận SGK (hiển thị trong tab *Giải bài tập SGK*).
     - `quiz_static`: Câu trắc nghiệm cố định.
     - `quiz_dynamic`: Câu trắc nghiệm/điền số sinh từ `dynamic_spec` (chứa `variables`, `simParamMapping`, `answerFormula`).
5. **`quiz_attempts`**:
   - Index: `(user_id, lesson_id, submitted_at DESC)`.
   - `answers_detail` lưu kèm `seed` của bài tập động để khi học sinh xem lại lịch sử, hệ thống tái tạo đúng đề bài lúc làm.
6. **`user_resources`**:
   - Index: `(lesson_id, visibility, resource_type)` và `(user_id, created_at DESC)`.
   - Đáp ứng cả 2 nhu cầu trong 1 bảng gọn: tài liệu giáo viên upload cho cả lớp xem (`visibility = 'class_public'`) và ghi chú/bookmark/ảnh vở của riêng học sinh (`visibility = 'private'`).
7. **`saved_simulations`**:
   - Index: `UNIQUE(share_code)` và `(user_id, created_at DESC)`.
   - Cho phép chia sẻ nhanh qua URL `/lab/s/{share_code}` (cả thông số Break-it Mode lẫn đề hình học 3D đã parse).

---

## 6. REST API Contract (`/api/v1`)

Mọi response đều tuân theo chuẩn envelope thống nhất:
- Thành công: `{ "ok": true, "data": { ... }, "meta": { ... } }`
- Lỗi: `{ "ok": false, "error": { "code": "VALIDATION_ERROR", "message": "...", "details": [...] } }`

### 6.1. Authentication & Profile

| Method | Endpoint | Mô tả | Auth |
| :--- | :--- | :--- | :--- |
| `POST` | `/api/v1/auth/register` | Đăng ký tài khoản (`student` mặc định) | Public |
| `POST` | `/api/v1/auth/login` | Đăng nhập, trả HttpOnly session/JWT | Public |
| `GET` | `/api/v1/auth/me` | Lấy thông tin user + cấu hình lớp/bộ sách | User |
| `PATCH` | `/api/v1/auth/me` | Cập nhật `default_grade`, `default_book` | User |

### 6.2. Học liệu & Tìm kiếm (4-Step Flow)

| Method | Endpoint | Mô tả | Auth |
| :--- | :--- | :--- | :--- |
| `GET` | `/api/v1/subjects?grade=11` | Danh sách môn học (Toán/Lý/Hóa) + tổng số bài | Public |
| `GET` | `/api/v1/lessons?subject=math&grade=11&book=KNTT&q=chóp` | Lọc & tìm kiếm danh sách bài học | Public |
| `GET` | `/api/v1/lessons/:slug` | Chi tiết bài học (4 tab: Lý thuyết, Bài tập SGK, Trắc nghiệm, Nguồn tài liệu + cấu hình Lab) | Public (kèm progress nếu đã login) |
| `PUT` | `/api/v1/lessons/:id/progress` | Cập nhật trạng thái học (`in_progress` / `completed`) | User |

**Ví dụ `GET /api/v1/lessons/hinh-chop-thiet-dien-kntt-11` (Response rút gọn):**
```json
{
  "ok": true,
  "data": {
    "id": "8f2b1c4a-9d1e-4b3a-8c2f-112233445566",
    "title": "Đường thẳng và mặt phẳng trong không gian. Thiết diện",
    "grade": 11,
    "textbookSeries": "KNTT",
    "simType": "geometry_3d",
    "defaultSimParams": { "preset": "S.ABCD_square_SA_perp", "showAxes": true },
    "theoryMarkdown": "## 1. Giao tuyến của hai mặt phẳng...",
    "formulas": [
      { "id": "f1", "name": "Khoảng cách từ điểm đến mặt phẳng", "latex": "d(M,(P)) = \\frac{|Ax_0+By_0+Cz_0+D|}{\\sqrt{A^2+B^2+C^2}}" }
    ],
    "sgkExercises": [ ... ],
    "publicResources": [ ... ],
    "userProgress": { "status": "in_progress", "bestQuizScore": 8 }
  }
}
```

### 6.3. Lõi AI Hình học 3D (2-Tier Pipeline)

| Method | Endpoint | Mô tả | Auth |
| :--- | :--- | :--- | :--- |
| `POST` | `/api/v1/geometry/parse-and-solve` | Nhận đề bài tiếng Việt $\rightarrow$ Tầng 1 parse JSON + Tầng 2 tính tọa độ, thiết diện & lời giải | Public (rate-limited) / User |
| `POST` | `/api/v1/geometry/recompute` | Chỉ chạy Tầng 2 khi học sinh kéo thanh trượt kích thước/tỉ lệ $M$ trên Lab 3D (0ms AI latency) | Public |

**Ví dụ `POST /api/v1/geometry/parse-and-solve`:**

*Request:*
```json
{
  "problemText": "Cho hình chóp S.ABCD có đáy ABCD là hình vuông cạnh a, SA vuông góc với (ABCD) và SA = a√2. Gọi M là trung điểm SC. Dựng thiết diện của hình chóp cắt bởi mặt phẳng (ABM) và tính khoảng cách từ A đến (SBC).",
  "unitNumeric": 4
}
```

*Response:*
```json
{
  "ok": true,
  "data": {
    "cacheHit": false,
    "spec": {
      "solid": {
        "kind": "pyramid",
        "base": { "shape": "square", "vertices": ["A", "B", "C", "D"], "dimensions": { "AB": 1 } },
        "apexOrTop": {
          "vertices": ["S"],
          "altitude": { "footType": "vertex", "footTarget": "A", "heightExpr": "a*sqrt(2)", "heightValue": 1.41421356 }
        }
      },
      "points": [
        { "name": "M", "construction": "midpoint", "refs": ["S", "C"], "ratio": 0.5 }
      ],
      "planes": [
        { "label": "(ABM)", "definitionType": "three_points", "points": ["A", "B", "M"], "computeSection": true }
      ],
      "targets": [
        { "type": "distance_point_to_plane", "operands": { "point": "A", "plane": "(SBC)" } }
      ]
    },
    "computed": {
      "coordinates": {
        "A": [0, 0, 0], "B": [4, 0, 0], "C": [4, 4, 0], "D": [0, 4, 0],
        "S": [0, 0, 5.656854], "M": [2, 2, 2.828427], "N": [0, 2, 2.828427]
      },
      "section": {
        "status": "polygon",
        "polygonVertices": ["A", "B", "M", "N"],
        "shapeLabel": "Hình thang vuông",
        "newIntersectionPoints": [
          { "name": "N", "edge": ["S", "D"], "ratio": 0.5, "coords": [0, 2, 2.828427] }
        ]
      },
      "results": [
        {
          "targetType": "distance_point_to_plane",
          "numericUnitOne": 0.81649658,
          "symbolicLatex": "\\frac{a\\sqrt{6}}{3}",
          "stepsLatex": [
            "Đặt hệ trục $Oxyz$ với $A(0;0;0)$, $B(a;0;0)$, $C(a;a;0)$, $S(0;0;a\\sqrt{2})$.",
            "Vector pháp tuyến của $(SBC)$: $\\vec{n} = \\overrightarrow{SB} \\times \\overrightarrow{SC} = (a^2\\sqrt{2}; 0; a^2)$.",
            "$d(A, (SBC)) = \\frac{|\\vec{n} \\cdot \\overrightarrow{SA}|}{\\|\\vec{n}\\|} = \\frac{a\\sqrt{6}}{3}$."
          ]
        }
      ]
    }
  }
}
```

### 6.4. Bài tập Thông số Động & Trắc nghiệm

| Method | Endpoint | Mô tả | Auth |
| :--- | :--- | :--- | :--- |
| `POST` | `/api/v1/exercises/:id/generate` | Sinh bộ thông số ngẫu nhiên từ `seed` cho bài `quiz_dynamic` + trả `simParams` đồng bộ Lab | Public / User |
| `POST` | `/api/v1/quizzes/submit` | Nộp bài trắc nghiệm (tĩnh + động), server chấm bằng `seed` & lưu `quiz_attempts` | User |
| `GET` | `/api/v1/quizzes/history?lessonId=...` | Lịch sử điểm & chi tiết các lần làm bài | User |

**Ví dụ `POST /api/v1/exercises/ex-nem-xien-01/generate`:**

*Request:* `{ "seed": 49201 }` (bỏ trống `seed` để server tự random)

*Response:*
```json
{
  "ok": true,
  "data": {
    "exerciseId": "ex-nem-xien-01",
    "seed": 49201,
    "renderedPrompt": "Một vật được ném xiên từ mặt đất với vận tốc ban đầu $v_0 = 25\\text{ m/s}$, góc ném $\\alpha = 30^\\circ$, gia tốc $g = 10\\text{ m/s}^2$, bỏ qua lực cản ($k = 0$). Tính tầm xa cực đại $L$ của vật.",
    "params": { "v0": 25, "angleDeg": 30, "g": 10, "dragCoeff": 0 },
    "simParams": { "initialVelocity": 25, "launchAngle": 30, "gravity": 10, "airDrag": 0 }
  }
}
```

**Ví dụ `POST /api/v1/quizzes/submit`:**

*Request:*
```json
{
  "lessonId": "lesson-nem-xien-10",
  "durationSec": 240,
  "answers": [
    { "exerciseId": "ex-nem-xien-01", "seed": 49201, "userAnswer": "54.13" },
    { "exerciseId": "ex-nem-xien-02", "seed": null, "userAnswer": "B" }
  ]
}
```

*Response:*
```json
{
  "ok": true,
  "data": {
    "attemptId": "att-9911",
    "score": 2,
    "totalQuestions": 2,
    "breakdown": [
      {
        "exerciseId": "ex-nem-xien-01",
        "isCorrect": true,
        "expectedAnswer": "54.1265",
        "solutionMarkdown": "$L = \\frac{v_0^2 \\sin(2\\alpha)}{g} = \\frac{25^2 \\cdot \\sin(60^\\circ)}{10} \\approx 54.13\\text{ m}$"
      },
      {
        "exerciseId": "ex-nem-xien-02",
        "isCorrect": true,
        "expectedAnswer": "B",
        "solutionMarkdown": "..."
      }
    ]
  }
}
```

### 6.5. Tài nguyên Học sinh, Saved Simulations & CMS Giáo viên

| Method | Endpoint | Mô tả | Auth |
| :--- | :--- | :--- | :--- |
| `POST` | `/api/v1/resources/presign` | Xin Presigned URL upload PDF/ảnh ($\le 10\text{MB}$) | User |
| `POST` | `/api/v1/resources/confirm` | Xác nhận upload hoàn tất & gắn vào bài học | User |
| `POST` | `/api/v1/resources/notes` | Tạo ghi chú Markdown hoặc bookmark công thức | User |
| `DELETE` | `/api/v1/resources/:id` | Xóa tài nguyên của chính user (hoặc teacher xóa bài mình tạo) | User |
| `POST` | `/api/v1/simulations/save` | Lưu trạng thái mô phỏng (kèm Break-it / 3D JSON), trả `shareCode` | User |
| `GET` | `/api/v1/simulations/:shareCode` | Mở lại cấu hình mô phỏng từ link chia sẻ | Public |
| `POST` | `/api/v1/cms/lessons` | Tạo bài học mới | Teacher / Admin |
| `PATCH` | `/api/v1/cms/lessons/:id` | Cập nhật lý thuyết, bài tập SGK, cấu hình Lab mặc định | Teacher / Admin |
| `POST` | `/api/v1/cms/exercises` | Thêm bài tập SGK / trắc nghiệm tĩnh / bài tập động | Teacher / Admin |

---

## 7. Lộ trình Triển khai Thực tế cho 1 Lập trình viên Solo (4 Tuần)

| Giai đoạn | Hạng mục triển khai | Tiêu chí hoàn thành (Definition of Done) |
| :--- | :--- | :--- |
| **Tuần 1: Nền tảng & DB** | Khởi tạo Next.js + Drizzle + PostgreSQL (Neon/Supabase); viết migration 8 bảng; dựng Auth & Seed dữ liệu mẫu 5 bài học gắn 5 Lab v1. | Chạy được luồng 4 bước lấy dữ liệu thật từ DB, đăng nhập/đăng ký, lưu `lesson_progress`. |
| **Tuần 2: Lõi Hình học 3D v2** | Cài `@google/genai`, hoàn thiện `GEOMETRY_JSON_SCHEMA` + Redis cache; code **Deterministic Geometry Engine** (Chóp + Lăng trụ + Section Clipper + Rational Matcher). | Nhập 15+ đề Toán 11 (KNTT/CTST/CD) ra đúng hình 3D, đúng thiết diện nét liền/đứt và lời giải LaTeX. |
| **Tuần 3: Dynamic & Break-it** | Xây `DynamicExerciseEngine` (seeded PRNG + mathjs) đồng bộ 2 chiều với 5 Lab; thêm toggle **Break-it Mode** + `PedagogicalAlert` cho 5 Lab. | Đổi thông số đề $\rightarrow$ Lab tự chạy; kéo thông số cực đoan ($g=0$, $a=0$, dư axit) không crash, hiện giải thích chuẩn. |
| **Tuần 4: CMS, Upload & Deploy** | Dựng trang `/cms` (Markdown + KaTeX editor), tích hợp Cloudflare R2 presigned upload PDF/ảnh, `saved_simulations` share link, deploy Vercel. | Giáo viên tạo được bài học + upload PDF mới ngay trên web; học sinh làm quiz, lưu ghi chú & share mô phỏng. |

---

## 8. Rủi ro Kỹ thuật & Biện pháp Giảm thiểu

1. **Đề bài hình học quá phức tạp hoặc chứa giả thiết ẩn (VD: "góc giữa 2 mặt bên bằng $60^\circ$ tính theo định lý cos"):**
   - *Giảm thiểu:* Tầng 1 trả về trường `ambiguities` + `confidence`. Nếu hệ ràng buộc chưa nằm trong tập solver giải tích khép kín ở Tầng 2, Engine báo rõ thông số đang giả định mặc định và mở thanh trượt cho học sinh tự chỉnh góc/chiều cao.
2. **An toàn biểu thức toán học ở `DynamicExerciseTemplate.answerFormula`:**
   - *Giảm thiểu:* Tuyệt đối **không** dùng `eval()` hay `new Function()`. Dùng `mathjs` với scope chỉ định (`evaluate(expr, safeVars)`) hoặc parser AST whitelist (`+ - * / ^ sin cos tan sqrt abs`).
3. **Chi phí Gemini API & Abuse Public Endpoint:**
   - *Giảm thiểu:* Cache Redis theo hash nội dung đề; rate-limit IP (VD: 10 lượt parse/phút cho khách, 40 lượt/phút cho user đăng nhập); dùng `gemini-3.5-flash-lite` làm mặc định và chỉ leo thang `gemini-4-hydrogen` khi validation thất bại.


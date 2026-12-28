import hashlib
import logging
import sys

from sqlalchemy import func
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from .curriculum_chemistry import CHEMISTRY_CURRICULUM
from .curriculum_consolidator import consolidate_all_lessons
from .curriculum_math import MATH_CURRICULUM
from .curriculum_physics import PHYSICS_CURRICULUM
from .database import Base, SessionLocal, engine
from .models import (
    Lesson,
    LessonResource,
    QuizAttempt,
    QuizQuestion,
    SavedSimulation,
    SgkExercise,
    Subject,
    User,
    UserLessonProgress,
)
from .security import get_app_env_value, is_env_truthy, is_prod_like_env
from .services.auth_service import get_admin_emails
from .utils.time import utc_now

logger = logging.getLogger("sagedawn.seed")


def _seed_core_curriculum(db: Session, force: bool = False, commit: bool = True) -> None:
    if force:
        if is_prod_like_env():
            raise RuntimeError(
                f"Refusing destructive _seed_core_curriculum(force=True) in production-like environment (APP_ENV={get_app_env_value()})."
            )
        db.query(QuizAttempt).delete()
        db.query(UserLessonProgress).delete()
        db.query(SavedSimulation).delete()
        db.query(LessonResource).delete()
        db.query(QuizQuestion).delete()
        db.query(SgkExercise).delete()
        db.query(Lesson).delete()
        db.query(Subject).delete()
        db.flush()

    subjects_data = [
        {
            "id": "math",
            "name": "Toán học",
            "tagline": "Hình học không gian 3D, Giải tích & Hàm số tương tác",
            "color_hex": "#2563EB",
            "sort_order": 1,
        },
        {
            "id": "physics",
            "name": "Vật lý",
            "tagline": "Cơ học, Dao động điều hòa, Năng lượng & Đồ thị vector",
            "color_hex": "#F97316",
            "sort_order": 2,
        },
        {
            "id": "chemistry",
            "name": "Hóa học",
            "tagline": "Thí nghiệm chuẩn độ, pH, Dung dịch & Phản ứng trực quan",
            "color_hex": "#10B981",
            "sort_order": 3,
        },
    ]
    for s_data in subjects_data:
        existing_sub = db.query(Subject).filter(Subject.id == s_data["id"]).first()
        if existing_sub is None:
            db.add(Subject(**s_data))
    db.flush()

    # -----------------------------------------------------------------------
    # 5 CORE LAB LESSONS (Full theory, chương trình exercises, quiz, resources)
    # -----------------------------------------------------------------------
    lessons_data = [
        # 1. TOÁN 11 — HÌNH HỌC KHÔNG GIAN 3D
        {
            "id": "math-11-geometry-3d",
            "subject_id": "math",
            "grade": 11,
            "book_series": "ALL",
            "chapter": "Chương IV & VII: Quan hệ song song và Vuông góc trong không gian",
            "title": "Hình chóp, Thiết diện & Khoảng cách trong không gian 3D",
            "summary": "Nhập đề bài tiếng Việt tự do, AI/SymPy tự động dựng hình 3D, cắt thiết diện và tính khoảng cách.",
            "has_lab": True,
            "sim_type": "geometry_3d",
            "sim_config": {
                "defaultPrompt": "Cho hình chóp S.ABCD có đáy ABCD là hình vuông cạnh a, SA vuông góc với (ABCD) và SA = a*sqrt(2). Gọi M là trung điểm của SC. Dựng thiết diện của hình chóp cắt bởi mặt phẳng (ABM) và tính khoảng cách từ A đến (SBC)."
            },
            "sort_order": 1,
            "theory_markdown": (
                "### 5. Thực hành Phòng Lab 3D: Dựng hình chóp & Thiết diện tương tác\n\n"
                "> **[Mẹo giải nhanh]** Nhập trực tiếp đề bài hình học không gian bằng tiếng Việt vào **Phòng Lab 3D** bên phải: hệ thống AI/SymPy sẽ tự động dựng hình chóp/lăng trụ, cắt mặt phẳng thiết diện và hiển thị nét đứt/nét liền trực quan theo góc xoay $360^\\circ$.\n\n"
                "#### Quy trình $3$ bước dựng thiết diện bằng mặt phẳng $(\\alpha)$\n"
                "- **Bước 1 (Giao tuyến gốc):** Tìm giao tuyến giữa $(\\alpha)$ với một mặt phẳng của hình chóp đã chứa sẵn $2$ điểm chung của $(\\alpha)$.\n"
                "- **Bước 2 (Mở rộng điểm mới):** Kéo dài giao tuyến gốc cắt các cạnh khác nằm trong cùng mặt phẳng đó để tìm điểm chung mới trên các cạnh bên hoặc cạnh đáy.\n"
                "- **Bước 3 (Khép kín đa giác):** Nối liên tiếp các đoạn giao tuyến trên các mặt kế tiếp nhau thành đa giác thiết diện khép kín, sau đó đối chiếu trực tiếp với mô hình $3\\text{D}$ trên Lab."
            ),
            "exercises": [
                {
                    "id": "ex-math11-1",
                    "source_label": "Cơ bản · Bài 1 (Hình học 11)",
                    "prompt_markdown": "Cho hình chóp $S.ABCD$ có đáy $ABCD$ là hình vuông cạnh $a$, $SA \\perp (ABCD)$ và $SA = a\\sqrt{2}$. Gọi $M$ là trung điểm của $SC$. Dựng thiết diện cắt bởi $(ABM)$ và tính $d(A, (SBC))$.",
                    "hint_markdown": "Trong $(SCD)$, kẻ đường thẳng qua $M$ song song với $CD$ (vì $AB \\parallel CD$) để cắt $SD$ tại trung điểm $N$. Còn $d(A,(SBC))$ chính là chiều cao $AH$ trong $\\triangle SAB$ vuông tại $A$.",
                    "solution_markdown": (
                        "1. **Thiết diện:** Vì $AB \\parallel CD$ nên giao tuyến của $(ABM)$ với $(SCD)$ là đường thẳng qua $M$ song song $CD$, cắt $SD$ tại trung điểm $N$. Thiết diện là hình thang vuông $ABMN$ (tại $A$ và $N$).\n"
                        "2. **Khoảng cách:** $d(A,(SBC)) = \\frac{SA \\cdot AB}{\\sqrt{SA^2 + AB^2}} = \\frac{a\\sqrt{2} \\cdot a}{\\sqrt{2a^2 + a^2}} = \\frac{a\\sqrt{6}}{3}$."
                    ),
                    "lab_params": {
                        "problemText": "Cho hình chóp S.ABCD có đáy ABCD là hình vuông cạnh a, SA vuông góc với (ABCD) và SA = a*sqrt(2). Gọi M là trung điểm của SC. Dựng thiết diện của hình chóp cắt bởi mặt phẳng (ABM) và tính khoảng cách từ A đến (SBC)."
                    },
                },
                {
                    "id": "ex-math11-2",
                    "source_label": "Cơ bản · Bài 2 (Hình học 11)",
                    "prompt_markdown": "Cho hình chóp tứ giác đều $S.ABCD$ có cạnh đáy $AB = a$, chiều cao $SO = a\\sqrt{2}$. Gọi $M$ là trung điểm $SC$. Tính thể tích khối chóp và quan sát hình chiếu $O$ trên mặt đáy.",
                    "hint_markdown": "Chóp đều có chân đường cao trùng tâm $O$ của hình vuông đáy $ABCD$. Diện tích đáy $S_{ABCD} = a^2$.",
                    "solution_markdown": "Ta có $V_{S.ABCD} = \\frac{1}{3} S_{ABCD} \\cdot SO = \\frac{1}{3} a^2 \\cdot a\\sqrt{2} = \\frac{a^3\\sqrt{2}}{3}$.",
                    "lab_params": {
                        "problemText": "Cho hình chóp đều S.ABCD có đáy hình vuông cạnh a, SO vuông góc với (ABCD), SO = a*sqrt(2). Gọi M là trung điểm của SC."
                    },
                },
            ],
            "quiz": [
                {
                    "id": "q-math11-1",
                    "prompt_markdown": "Cho hình chóp $S.ABCD$ có đáy $ABCD$ là hình vuông cạnh $a$, $SA \\perp (ABCD)$. Khẳng định nào sau đây **đúng**?",
                    "options": [
                        "$BC \\perp (SAB)$",
                        "$AC \\perp (SBC)$",
                        "$BD \\perp (SAB)$",
                        "$SA \\perp SC$ tại $S$",
                    ],
                    "correct_index": 0,
                    "explanation_markdown": "Ta có $BC \\perp AB$ (hình vuông) và $BC \\perp SA$ (vì $SA \\perp (ABCD)$) $\\implies BC \\perp (SAB)$.",
                },
                {
                    "id": "q-math11-2",
                    "prompt_markdown": "Tứ diện đều $S.ABC$ cạnh $a$ có chân đường cao hạ từ $S$ xuống $(ABC)$ rơi vào đâu?",
                    "options": [
                        "Trung điểm $AB$",
                        "Đỉnh $A$",
                        "Trọng tâm $G$ của $\\triangle ABC$",
                        "Trung điểm $BC$",
                    ],
                    "correct_index": 2,
                    "explanation_markdown": "Vì $SA = SB = SC$ nên chân đường cao trùng với tâm đường tròn ngoại tiếp (cũng là trọng tâm $G$) của tam giác đều $ABC$.",
                },
                {
                    "id": "q-math11-3",
                    "prompt_markdown": "Với $SA \\perp (ABCD)$ đáy hình vuông cạnh $a$ và $SA = a\\sqrt{2}$, khoảng cách $d(A, (SBC))$ bằng bao nhiêu?",
                    "options": [
                        "$\\frac{a\\sqrt{2}}{2}$",
                        "$\\frac{a\\sqrt{6}}{3}$",
                        "$\\frac{a\\sqrt{3}}{2}$",
                        "$a\\sqrt{2}$",
                    ],
                    "correct_index": 1,
                    "explanation_markdown": "$\\frac{1}{d^2} = \\frac{1}{SA^2} + \\frac{1}{AB^2} = \\frac{1}{2a^2} + \\frac{1}{a^2} = \\frac{3}{2a^2} \\implies d = \\frac{a\\sqrt{6}}{3}$.",
                },
            ],
            "resources": [
                {
                    "id": "res-m11-1",
                    "resource_type": "note",
                    "title": "Mẹo nhớ nhanh góc nhìn nét đứt/nét liền khi vẽ hình chóp",
                    "content": "Các cạnh nằm ở mặt khuất sau (như AD, CD, SA khi nhìn từ trước-phải) thường vẽ nét đứt. Trên Phòng Lab 3D bên phải, bạn có thể xoay 360° để thấy hệ thống tự động chuyển nét đứt/nét liền theo hướng camera.",
                }
            ],
        },
        # 2. TOÁN 12 — KHẢO SÁT HÀM BẬC BA
        {
            "id": "math-12-cubic-function",
            "subject_id": "math",
            "grade": 12,
            "book_series": "ALL",
            "chapter": "Chương I: Ứng dụng đạo hàm để khảo sát và vẽ đồ thị hàm số",
            "title": "Khảo sát sự biến thiên, cực trị & tiếp tuyến hàm số bậc ba",
            "summary": "Quan sát đồng thời f(x), f'(x), vùng đồng biến/nghịch biến và kéo điểm M(x₀; y₀) để xem tiếp tuyến.",
            "has_lab": True,
            "sim_type": "cubic_func",
            "sim_config": {"a": 1, "b": 0, "c": -3, "d": 1, "x0": 1.2},
            "sort_order": 2,
            "theory_markdown": (
                "### 5. Thực hành Phòng Lab 2D: Khảo sát Hàm bậc ba, Điểm uốn & Tiếp tuyến\n\n"
                "> **[Mẹo giải nhanh]** Trên **Phòng Lab 2D** bên phải, hãy thay đổi trực tiếp các thanh trượt hệ số $a, b, c, d$ của $f(x) = ax^3 + bx^2 + cx + d$ và kéo hoành độ tiếp điểm $x_0$ để quan sát đồng thời đồ thị $f(x)$, đạo hàm $f'(x)$ (nét đứt) và đường tiếp tuyến tại $M(x_0; y_0)$.\n\n"
                "- **Điểm uốn (Tâm đối xứng của đồ thị hàm bậc ba):** Luôn có hoành độ $x_I = -\\frac{b}{3a}$ (nghiệm của $f''(x) = 6ax + 2b = 0$). Tại $x_0 = x_I$, tiếp tuyến cắt ngang qua đồ thị và có hệ số góc đạt cực trị.\n"
                "- **Kiểm chứng cực trị trực quan:** Mọi giao điểm của đường đạo hàm $f'(x)$ với trục hoành $Ox$ đều gióng thẳng đứng tới đúng đỉnh cực đại hoặc cực tiểu của $f(x)$ (khi $\\Delta' = b^2 - 3ac > 0$).\n"
                "- **Phương trình tiếp tuyến tại $M(x_0; y_0)$:** $y = f'(x_0)(x - x_0) + f(x_0)$."
            ),
            "exercises": [
                {
                    "id": "ex-math12-1",
                    "source_label": "Cơ bản · Bài 1 (Giải tích 12)",
                    "prompt_markdown": "Khảo sát hàm số $y = x^3 - 3x + 1$. Tìm các khoảng đồng biến, nghịch biến và phương trình tiếp tuyến tại điểm có hoành độ $x_0 = 2$.",
                    "hint_markdown": "Tính $y' = 3x^2 - 3$, giải $y' = 0 \\implies x = \\pm 1$. Nạp bộ hệ số $a=1, b=0, c=-3, d=1$ vào Lab và kéo $x_0 = 2$ để kiểm chứng.",
                    "solution_markdown": "Hàm số đồng biến trên $(-\\infty; -1)$ và $(1; +\\infty)$, nghịch biến trên $(-1; 1)$. Tại $x_0 = 2$: $y(2) = 3$, $y'(2) = 9$, tiếp tuyến là $y = 9(x - 2) + 3 = 9x - 15$.",
                    "lab_params": {"a": 1, "b": 0, "c": -3, "d": 1, "x0": 2},
                },
                {
                    "id": "ex-math12-2",
                    "source_label": "Bài 2 (Đổi dấu hệ số bậc ba)",
                    "prompt_markdown": "Cho hàm số $y = -x^3 + 3x^2 - 2$. Quan sát số điểm cực trị và tiếp tuyến tại điểm uốn $x_0 = 1$.",
                    "hint_markdown": "Điểm uốn $x_I = -\\frac{b}{3a} = 1$. Tại điểm uốn tiếp tuyến cắt ngang qua đồ thị và hệ số góc đạt cực đại.",
                    "solution_markdown": "Đạo hàm $y' = -3x^2 + 6x = 0 \\iff x=0$ (CĐ) hoặc $x=2$ (CT? Ngược lại: $x=0$ CT, $x=2$ CĐ vì $a < 0$). Tại $x_0=1$, $y=0, y'=3 \\implies y = 3x - 3$.",
                    "lab_params": {"a": -1, "b": 3, "c": 0, "d": -2, "x0": 1},
                },
            ],
            "quiz": [
                {
                    "id": "q-math12-1",
                    "prompt_markdown": "Hàm số $y = ax^3 + bx^2 + cx + d$ ($a \\neq 0$) có **hai điểm cực trị** khi và chỉ khi:",
                    "options": ["$b^2 - 3ac > 0$", "$b^2 - 4ac > 0$", "$b^2 - 3ac \\ge 0$", "$a > 0$"],
                    "correct_index": 0,
                    "explanation_markdown": "Ta có $y' = 3ax^2 + 2bx + c$ có $\\Delta' = b^2 - 3ac$. Có 2 cực trị khi $y'=0$ có 2 nghiệm phân biệt $\\iff \\Delta' > 0$.",
                },
                {
                    "id": "q-math12-2",
                    "prompt_markdown": "Hoành độ điểm uốn (tâm đối xứng) của đồ thị hàm số $y = x^3 - 6x^2 + 9x - 1$ là:",
                    "options": ["$x = 1$", "$x = 2$", "$x = -2$", "$x = 3$"],
                    "correct_index": 1,
                    "explanation_markdown": "$y'' = 6x - 12 = 0 \\iff x = 2$.",
                },
            ],
            "resources": [
                {
                    "id": "res-m12-1",
                    "resource_type": "note",
                    "title": "Liên hệ hình học giữa f(x) và f'(x)",
                    "content": "Trên đồ thị bên phải, mọi điểm cắt trục hoành của đường nét đứt y'(x) đều gióng thẳng đứng tới đúng đỉnh cực đại hoặc cực tiểu của đường cong y(x).",
                }
            ],
        },
    ]

    # -----------------------------------------------------------------------
    # UNIFIED GDPT 2018 CURRICULUM (1 chapter per knowledge domain per grade)
    # -----------------------------------------------------------------------
    all_consolidated = consolidate_all_lessons(
        lessons_data,
        MATH_CURRICULUM + PHYSICS_CURRICULUM + CHEMISTRY_CURRICULUM,
    )

    for item in all_consolidated:
        lid = item["id"]
        sim_type = item.get("sim_type", "none")
        has_lab = bool(item.get("has_lab", sim_type != "none"))

        existing_lesson = db.query(Lesson).filter(Lesson.id == lid).first()
        if existing_lesson is not None:
            existing_res_map = {
                r.id: r
                for r in db.query(LessonResource).filter(LessonResource.lesson_id == lid).all()
            }
            for idx, res in enumerate(item.get("resources", []), start=1):
                res_id = res.get("id", f"res-{lid}-{idx}")
                existing_res = existing_res_map.get(res_id)
                if existing_res is not None and existing_res.user_id is None and existing_res.client_session_id is None:
                    existing_res.is_system = True
            continue

        lesson = Lesson(
            id=lid,
            subject_id=item["subject_id"],
            grade=item["grade"],
            book_series=item["book_series"],
            chapter=item["chapter"],
            title=item["title"],
            summary=item["summary"],
            has_lab=has_lab,
            sim_type=sim_type,
            sim_config=item.get("sim_config", {}),
            theory_markdown=item["theory_markdown"],
            sort_order=item["sort_order"],
            is_completed=False,
        )
        db.add(lesson)
        db.flush()

        for idx, ex in enumerate(item.get("exercises", []), start=1):
            ex_id = f"ex-{lid}-{idx}"
            db.add(
                SgkExercise(
                    id=ex_id,
                    lesson_id=lid,
                    source_label=ex["source_label"],
                    prompt_markdown=ex["prompt_markdown"],
                    hint_markdown=ex["hint_markdown"],
                    solution_markdown=ex["solution_markdown"],
                    lab_params=ex.get("lab_params"),
                    sort_order=idx,
                )
            )

        for idx, q in enumerate(item.get("quiz", []), start=1):
            q_id = q.get("id") or f"q-{lid}-{idx}"
            if q_id.startswith("q-") and not q_id.startswith(f"q-{lid}-"):
                # Keep deterministic canonical quiz IDs per lesson while preserving original idx order
                q_id = f"q-{lid}-{idx}"
            q_type = q.get("question_type", "multiple_choice")
            c_idx = q.get("correct_index")
            c_ans = q.get("correct_answer_json")
            if q_type == "multiple_choice" and c_ans is None and c_idx is not None:
                c_ans = {"index": int(c_idx)}

            db.add(
                QuizQuestion(
                    id=q_id,
                    lesson_id=lid,
                    question_type=q_type,
                    prompt_markdown=q["prompt_markdown"],
                    options=q["options"],
                    correct_index=c_idx,
                    correct_answer_json=c_ans,
                    explanation_markdown=q["explanation_markdown"],
                    sort_order=idx,
                )
            )

        for idx, res in enumerate(item.get("resources", []), start=1):
            res_id = res.get("id", f"res-{lid}-{idx}")
            db.add(
                LessonResource(
                    id=res_id,
                    lesson_id=lid,
                    user_id=None,
                    client_session_id=None,
                    is_system=True,
                    resource_type=res["resource_type"],
                    title=res["title"],
                    content=res["content"],
                )
            )

    # Clean up legacy consolidated lesson rows superseded by merged Math 11/12 topics
    # ONLY when no dependent user/attempt/resource/simulation rows exist.
    superseded_ids = {"math-11-ctst-1", "math-12-ctst-1"} - {item["id"] for item in all_consolidated}
    for old_lid in superseded_ids:
        old_lesson = db.query(Lesson).filter(Lesson.id == old_lid).first()
        if old_lesson is not None:
            has_deps = (
                db.query(QuizAttempt.id).filter(QuizAttempt.lesson_id == old_lid).first() is not None
                or db.query(UserLessonProgress.id).filter(UserLessonProgress.lesson_id == old_lid).first() is not None
                or db.query(LessonResource.id).filter(LessonResource.lesson_id == old_lid).first() is not None
                or db.query(SavedSimulation.id).filter(SavedSimulation.lesson_id == old_lid).first() is not None
            )
            if has_deps:
                logger.warning(
                    "Skipping cleanup of legacy lesson '%s' because dependent user or attempt rows exist.",
                    old_lid,
                )
            else:
                db.delete(old_lesson)

    # -----------------------------------------------------------------------
    # STARTER SAVED SIMULATIONS (Thí dụ GV giảng trên lớp & HS thực hành)
    # -----------------------------------------------------------------------
    starter_sims = [
        SavedSimulation(
            id="sim-preset-bai01-phase",
            lesson_id="phys-11-kntt-bai-01",
            user_id=None,
            client_session_id=None,
            is_system=True,
            sim_type="spring_pendulum",
            title="Mẫu GV: So sánh lệch pha Δφ = π/2 giữa 2 con lắc",
            author_role="teacher",
            description="Minh họa đường tròn pha và đồ thị x(t) cho Dao động điều hòa.",
            params_json={"mode": "phase", "k": 40, "m": 0.4, "amplitude": 0.1, "phi0": 0, "phi2": -1.57, "damping": False, "speed": 0.5},
        ),
        SavedSimulation(
            id="sim-preset-bai06-resonance",
            lesson_id="phys-11-kntt-bai-06",
            user_id=None,
            client_session_id=None,
            is_system=True,
            sim_type="spring_pendulum",
            title="Mẫu GV: Đỉnh cộng hưởng cơ tại f = f₀",
            author_role="teacher",
            description="Điều chỉnh tần số ngoại lực trùng tần số riêng để quan sát biên độ tăng vọt.",
            params_json={"mode": "resonance", "k": 40, "m": 0.4, "amplitude": 0.1, "damping": True, "driveFreq": 1.59, "speed": 1},
        ),
        SavedSimulation(
            id="sim-preset-bai10-sound",
            lesson_id="phys-11-kntt-bai-10",
            user_id=None,
            client_session_id=None,
            is_system=True,
            sim_type="sound_frequency",
            title="Mẫu GV: Đo tần số âm thoa chuẩn A4 (440 Hz)",
            author_role="teacher",
            description="Đặt micro cách âm thoa 20 cm, thang 500 µs/ô rồi bấm STOP đo 1 chu kì.",
            params_json={"forkFreq": 440, "distanceCm": 20},
        ),
        SavedSimulation(
            id="sim-preset-bai12-young",
            lesson_id="phys-11-kntt-bai-12",
            user_id=None,
            client_session_id=None,
            is_system=True,
            sim_type="wave_interference",
            title="Mẫu GV: Ánh sáng đỏ λ = 650 nm qua khe Young",
            author_role="teacher",
            description="Đo khoảng vân i = λD/a trực tiếp trên màn giao thoa.",
            params_json={"mode": "young", "slitAMm": 1.0, "screenDM": 2.0, "lightNm": 650, "screenXMm": 2.6},
        ),
        SavedSimulation(
            id="sim-preset-bai13-standing",
            lesson_id="phys-11-kntt-bai-13",
            user_id=None,
            client_session_id=None,
            is_system=True,
            sim_type="wave_interference",
            title="HS tự thực hành: Sóng dừng 3 bụng (k = 3)",
            author_role="student",
            description="Thử nghiệm điều chỉnh tần số tạo 3 bó sóng trên dây dài 1,2 m.",
            params_json={"mode": "standing", "stringLenM": 1.2, "fixedEnds": 2, "standSpeed": 24, "standFreq": 30},
        ),
        SavedSimulation(
            id="sim-preset-bai17-dipole",
            lesson_id="phys-11-kntt-bai-17",
            user_id=None,
            client_session_id=None,
            is_system=True,
            sim_type="electric_field",
            title="Mẫu GV: Phổ đường sức lưỡng cực điện (+q, -q)",
            author_role="teacher",
            description="Quan sát đường sức đi ra từ +4 μC và kết thúc ở -4 μC.",
            params_json={"mode": "charges", "q1": 4, "q2": -4, "distanceCm": 14, "eps": 1},
        ),
        SavedSimulation(
            id="sim-preset-bai26-shortcircuit",
            lesson_id="phys-11-kntt-bai-26",
            user_id=None,
            client_session_id=None,
            is_system=True,
            sim_type="dc_circuit",
            title="Mẫu GV: Khảo sát nguồn E = 12V, r = 1,5Ω & Đoản mạch",
            author_role="teacher",
            description="Thay đổi Rₙ để ghi điểm đo đồ thị Uₙ(I) và xem cảnh báo công suất cực đại khi Rₙ = r.",
            params_json={"mode": "source", "emf": 12.0, "rInt": 1.5, "rExt": 1.5},
        ),
    ]
    starter_sim_ids = [s.id for s in starter_sims]
    existing_sim_map = {
        s.id: s
        for s in db.query(SavedSimulation).filter(SavedSimulation.id.in_(starter_sim_ids)).all()
    }
    sim_lesson_ids = {s.lesson_id for s in starter_sims if s.lesson_id is not None}
    existing_lesson_ids = {
        row[0]
        for row in db.query(Lesson.id).filter(Lesson.id.in_(sim_lesson_ids)).all()
    }
    for sim in starter_sims:
        existing_sim = existing_sim_map.get(sim.id)
        if existing_sim is None:
            if sim.lesson_id is not None and sim.lesson_id not in existing_lesson_ids:
                logger.warning(
                    "Skipping starter simulation '%s': lesson '%s' does not exist.",
                    sim.id,
                    sim.lesson_id,
                )
                continue
            db.add(sim)
        elif existing_sim.user_id is None and existing_sim.client_session_id is None:
            existing_sim.is_system = True

    if commit:
        db.commit()
    else:
        db.flush()


def _seed_super_admins(db: Session, commit: bool = True) -> None:
    admin_emails = sorted(get_admin_emails())
    if not admin_emails:
        return
    now = utc_now()
    for admin_email in admin_emails:
        existing = db.query(User).filter(func.lower(User.email) == admin_email).first()
        if existing is not None:
            # Never force-unban or silently overwrite existing accounts' moderation status
            continue
        display_name = admin_email.split("@")[0]
        deterministic_id = f"usr-admin-{hashlib.sha256(admin_email.encode('utf-8')).hexdigest()[:12]}"
        try:
            with db.begin_nested():
                db.add(
                    User(
                        id=deterministic_id,
                        email=admin_email,
                        full_name=display_name,
                        role="admin",
                        auth_provider="google",
                        is_active=True,
                        onboarding_completed=True,
                        token_version=0,
                        created_at=now,
                        last_login_at=now,
                    )
                )
                db.flush()
        except IntegrityError as exc:
            # Another worker/replica inserted this admin concurrently; keep existing row untouched.
            existing = db.query(User).filter(func.lower(User.email) == admin_email).first()
            if existing is not None:
                continue
            by_id = db.query(User).filter(User.id == deterministic_id).first()
            if by_id is not None:
                if (by_id.email or "").strip().lower() == admin_email:
                    continue
                logger.error(
                    "Super-admin bootstrap ID collision for %s: existing row has a different email.",
                    deterministic_id,
                )
                raise RuntimeError(
                    f"Super-admin bootstrap ID collision for {deterministic_id}: existing row has a different email."
                ) from exc
            err_msg = str(exc.orig).lower() if exc.orig is not None else ""
            is_unique_violation = "unique" in err_msg or "duplicate key" in err_msg
            if is_unique_violation and (
                "users.email" in err_msg
                or "users.id" in err_msg
                or "ix_users_email" in err_msg
            ):
                continue
            raise
    if commit:
        db.commit()
    else:
        db.flush()


def seed_database(db: Session, force: bool = False) -> None:
    if force and is_prod_like_env():
        raise RuntimeError(
            f"Refusing destructive seed_database(force=True) in production-like environment (APP_ENV={get_app_env_value()})."
        )
    from .community_seed import seed_community
    from .exam_seed import seed_exams

    try:
        _seed_core_curriculum(db, force=force, commit=False)
        _seed_super_admins(db, commit=False)
        seed_exams(db, force=force, commit=False)
        seed_community(db, force=force, commit=False)
        db.commit()
    except Exception:
        db.rollback()
        raise


if __name__ == "__main__":
    force_flag = "--force" in sys.argv[1:]
    if force_flag and is_prod_like_env():
        print(
            f"Refusing destructive seed --force in production-like environment (APP_ENV={get_app_env_value()}).",
            file=sys.stderr,
        )
        sys.exit(1)
    if is_env_truthy("AUTO_CREATE_TABLES", default=not is_prod_like_env()):
        Base.metadata.create_all(bind=engine)
    with SessionLocal() as session:
        seed_database(session, force=force_flag)
        print("Seeded Sagedawn database successfully!")


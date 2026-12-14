import json
import logging
import os
import re
import uuid
from typing import Any, Dict, List, Literal, Optional

from pydantic import BaseModel, Field, ValidationError

from ..schemas import (
    CommunityExamDraft,
    CommunityQuestionDraft,
    ExamExtractOut,
)

try:
    from google import genai
    from google.genai import types
except Exception:  # pragma: no cover
    genai = None
    types = None

logger = logging.getLogger("sagedawn.extractor")

INLINE_GEMINI_MAX_BYTES = 9 * 1024 * 1024  # 9 MB (safely below 20 MB request cap)

SUBJECT_DEFAULT_CHAPTER = {
    "math": "Ứng dụng đạo hàm để khảo sát hàm số",
    "physics": "Vật lí nhiệt",
    "chemistry": "Ester - Lipid",
}


class ExtractedQuestionSchema(BaseModel):
    sort_order: int = 1
    question_type: Literal["multiple_choice", "true_false", "short_answer"] = "multiple_choice"
    part_number: int = 1
    chapter: str = ""
    difficulty: Literal["easy", "medium", "hard"] = "medium"
    prompt_markdown: str
    options_list: Optional[List[str]] = None
    short_answer_unit: Optional[str] = None
    correct_index: Optional[int] = None
    correct_tf_values: Optional[List[bool]] = None
    correct_short_text: Optional[str] = None
    points: float = 0.25
    explanation_markdown: str = ""


class ExtractedExamDraft(BaseModel):
    title: str
    description: str = ""
    subject_id: Literal["math", "physics", "chemistry"] = "math"
    grade: int = 12
    book_series: Literal["KNTT", "CTST", "CD", "ALL"] = "ALL"
    exam_type: Literal["15m", "midterm", "final", "thptqg"] = "thptqg"
    duration_minutes: int = 50
    questions: List[ExtractedQuestionSchema] = Field(default_factory=list)


def _new_temp_id() -> str:
    return f"tmp-{uuid.uuid4().hex[:10]}"


def _normalize_grade(val: Any, fallback: int = 12) -> Literal[10, 11, 12]:
    if val in (10, 11, 12):
        return val
    return fallback if fallback in (10, 11, 12) else 12


def _parse_short_numeric(text: str) -> Optional[float]:
    cleaned = (text or "").strip().replace(",", ".").replace(" ", "")
    if not cleaned:
        return None
    try:
        val = float(cleaned)
    except ValueError:
        return None
    import math

    return val if math.isfinite(val) else None


def _build_short_correct(raw_ans: str) -> Dict[str, Any]:
    cleaned = (raw_ans or "").strip() or "0"
    dot_form = cleaned.replace(",", ".").replace(" ", "")
    comma_form = dot_form.replace(".", ",")
    accepted = []
    for cand in (cleaned, dot_form, comma_form):
        if cand and cand not in accepted:
            accepted.append(cand)
    num_val = _parse_short_numeric(dot_form)
    out: Dict[str, Any] = {"accepted": accepted, "tolerance": 0.01}
    if num_val is not None:
        out["numeric_value"] = num_val
    else:
        out["numeric_value"] = 0.0
    return out


def _normalize_extracted_to_draft(
    extracted: ExtractedExamDraft,
    *,
    subject_id: str,
    grade: int,
    title: Optional[str],
) -> CommunityExamDraft:
    norm_subject: Literal["math", "physics", "chemistry"] = (
        subject_id if subject_id in ("math", "physics", "chemistry") else extracted.subject_id
    )
    norm_grade = _normalize_grade(grade, _normalize_grade(extracted.grade, 12))
    default_chapter = SUBJECT_DEFAULT_CHAPTER.get(norm_subject, "Chuyên đề tổng hợp")

    questions_out: List[CommunityQuestionDraft] = []
    for idx, q in enumerate(extracted.questions, start=1):
        q_type = q.question_type
        if q_type == "true_false":
            part_num: Literal[1, 2, 3] = 2
            opts = list(q.options_list or [])
            while len(opts) < 4:
                label = chr(ord("a") + len(opts))
                opts.append(f"{label}) Mệnh đề {label}")
            opts = opts[:4]
            tf_vals = list(q.correct_tf_values or [])
            while len(tf_vals) < 4:
                tf_vals.append(False)
            correct_ans: Dict[str, Any] = {"values": [bool(v) for v in tf_vals[:4]]}
            pts = float(q.points) if q.points > 0 else 1.0
        elif q_type == "short_answer":
            part_num = 3
            opts = {"unit": q.short_answer_unit or "", "placeholder": "Tô tối đa 4 ký tự"}
            correct_ans = _build_short_correct(q.correct_short_text or "0")
            pts = float(q.points) if q.points > 0 else (0.5 if norm_subject == "math" else 0.25)
        else:
            q_type = "multiple_choice"
            part_num = 1
            opts = list(q.options_list or [])
            while len(opts) < 4:
                opts.append(f"Phương án {chr(65 + len(opts))}")
            opts = opts[:4]
            c_idx = q.correct_index if isinstance(q.correct_index, int) and 0 <= q.correct_index <= 3 else 0
            correct_ans = {"index": c_idx}
            pts = float(q.points) if q.points > 0 else 0.25

        questions_out.append(
            CommunityQuestionDraft(
                temp_id=_new_temp_id(),
                sort_order=q.sort_order if q.sort_order > 0 else idx,
                question_type=q_type,
                part_number=part_num,
                chapter=(q.chapter or "").strip() or default_chapter,
                difficulty=q.difficulty,
                prompt_markdown=(q.prompt_markdown or "").strip() or f"Câu {idx}. (Đang cập nhật)",
                options=opts,
                correct_answer=correct_ans,
                points=pts,
                explanation_markdown=(q.explanation_markdown or "").strip(),
            )
        )

    final_title = (title or "").strip() or (extracted.title or "").strip() or "Đề thi bóc tách mới"
    duration = max(5, min(240, int(extracted.duration_minutes or (90 if norm_subject == "math" else 50))))
    return CommunityExamDraft(
        title=final_title[:255],
        description=(extracted.description or "").strip(),
        subject_id=norm_subject,
        grade=norm_grade,
        book_series=extracted.book_series,
        exam_type=extracted.exam_type,
        duration_minutes=duration,
        questions=questions_out,
    )


def _try_normalize_direct_draft(
    data: Dict[str, Any],
    *,
    subject_id: str,
    grade: int,
    title: Optional[str],
) -> Optional[CommunityExamDraft]:
    """Support direct CommunityExamDraft-shaped JSON payloads if returned/mocked."""
    if not isinstance(data, dict) or "questions" not in data:
        return None
    raw_questions = data.get("questions")
    if not isinstance(raw_questions, list) or not raw_questions:
        return None
    if "correct_answer" not in raw_questions[0]:
        return None

    normalized_qs: List[Dict[str, Any]] = []
    for idx, q in enumerate(raw_questions, start=1):
        if not isinstance(q, dict):
            continue
        item = dict(q)
        item.setdefault("temp_id", _new_temp_id())
        item.setdefault("sort_order", idx)
        q_type = item.get("question_type", "multiple_choice")
        item["question_type"] = q_type
        item.setdefault("part_number", 2 if q_type == "true_false" else (3 if q_type == "short_answer" else 1))
        item.setdefault("chapter", SUBJECT_DEFAULT_CHAPTER.get(subject_id, "Chuyên đề tổng hợp"))
        item.setdefault("difficulty", "medium")
        item.setdefault("explanation_markdown", "")
        normalized_qs.append(item)

    payload = {
        "title": (title or "").strip() or str(data.get("title") or "Đề thi bóc tách mới")[:255],
        "description": str(data.get("description") or ""),
        "subject_id": subject_id if subject_id in ("math", "physics", "chemistry") else data.get("subject_id", "math"),
        "grade": _normalize_grade(grade, _normalize_grade(data.get("grade"), 12)),
        "book_series": data.get("book_series", "ALL"),
        "exam_type": data.get("exam_type", "thptqg"),
        "duration_minutes": max(5, min(240, int(data.get("duration_minutes") or 50))),
        "questions": normalized_qs,
    }
    return CommunityExamDraft.model_validate(payload)


def _parse_local_vietnamese_text(
    raw_text: str,
    *,
    subject_id: str,
    grade: int,
    title: Optional[str],
) -> Optional[CommunityExamDraft]:
    text = (raw_text or "").replace("\r\n", "\n").strip()
    if not text:
        return None

    norm_subject: Literal["math", "physics", "chemistry"] = (
        subject_id if subject_id in ("math", "physics", "chemistry") else "math"
    )
    norm_grade = _normalize_grade(grade, 12)
    default_chapter = SUBJECT_DEFAULT_CHAPTER.get(norm_subject, "Chuyên đề tổng hợp")

    # Track current section hint from PHẦN I / II / III headers
    part_hint = 1
    question_blocks: List[tuple[int, str]] = []

    section_split = re.split(r"(?im)^.*?(PHẦN\s+(?:I{1,3}|1|2|3)\b.*)$", text)
    if len(section_split) > 1:
        # Process chunks with their detected part header
        for chunk in section_split:
            stripped = chunk.strip()
            if not stripped:
                continue
            upper = stripped.upper()
            if upper.startswith("PHẦN"):
                if "III" in upper or "3" in upper or "TRẢ LỜI NGẮN" in upper:
                    part_hint = 3
                elif "II" in upper or "2" in upper or "ĐÚNG" in upper:
                    part_hint = 2
                else:
                    part_hint = 1
                continue
            parts = re.split(r"(?im)(?=^\s*Câu\s+\d+\s*[.:])", stripped)
            for p in parts:
                if re.match(r"^\s*Câu\s+\d+\s*[.:]", p.strip(), re.IGNORECASE):
                    question_blocks.append((part_hint, p.strip()))
    else:
        parts = re.split(r"(?im)(?=^\s*Câu\s+\d+\s*[.:])", text)
        for p in parts:
            if re.match(r"^\s*Câu\s+\d+\s*[.:]", p.strip(), re.IGNORECASE):
                question_blocks.append((0, p.strip()))

    if not question_blocks:
        return None

    questions: List[CommunityQuestionDraft] = []
    for idx, (sec_part, block) in enumerate(question_blocks, start=1):
        # Extract explanation if present
        explanation = ""
        exp_match = re.search(r"(?is)(?:Hướng dẫn|Lời giải)\s*:\s*(.+)$", block)
        body_part = block
        if exp_match:
            explanation = exp_match.group(1).strip()
            body_part = block[: exp_match.start()].strip()

        # Extract answer line ("Đáp án: B", "Đáp án: Đ,S,Đ,S", "Đáp số: 12,5")
        ans_raw = ""
        ans_match = re.search(r"(?im)^\s*(?:Đáp án|Đáp số)\s*:\s*(.+)$", body_part)
        if ans_match:
            ans_raw = ans_match.group(1).strip()
            body_part = (
                body_part[: ans_match.start()] + "\n" + body_part[ans_match.end() :]
            ).strip()

        # Strip leading "Câu N."
        body_no_prefix = re.sub(r"^\s*Câu\s+\d+\s*[.:]\s*", "", body_part, flags=re.IGNORECASE).strip()

        # Check True/False items a) b) c) d)
        tf_matches = list(
            re.finditer(r"(?m)(?:^|\s)([a-d])\)\s*(.+?)(?=(?:\s[a-d]\)|\Z))", body_no_prefix, re.DOTALL)
        )
        # Check MCQ options A. B. C. D.
        mc_matches = list(
            re.finditer(r"(?m)(?:^|\s)([A-D])\.\s*(.+?)(?=(?:\s[A-D]\.|\Z))", body_no_prefix, re.DOTALL)
        )

        if sec_part == 2 or (len(tf_matches) >= 2 and sec_part != 1):
            first_pos = tf_matches[0].start() if tf_matches else len(body_no_prefix)
            prompt = body_no_prefix[:first_pos].strip() or body_no_prefix
            stmts = [f"{m.group(1)}) {m.group(2).strip()}" for m in tf_matches[:4]]
            while len(stmts) < 4:
                ch = chr(ord("a") + len(stmts))
                stmts.append(f"{ch}) Mệnh đề {ch}")

            tf_vals = [True, False, True, False]
            if ans_raw:
                tokens = re.findall(r"[ĐDSđdsTFtf]", ans_raw)
                if len(tokens) >= 4:
                    tf_vals = [t.upper() in ("Đ", "D", "T") for t in tokens[:4]]

            questions.append(
                CommunityQuestionDraft(
                    temp_id=_new_temp_id(),
                    sort_order=idx,
                    question_type="true_false",
                    part_number=2,
                    chapter=default_chapter,
                    difficulty="medium",
                    prompt_markdown=prompt,
                    options=stmts,
                    correct_answer={"values": tf_vals},
                    points=1.0,
                    explanation_markdown=explanation,
                )
            )
        elif sec_part == 1 or len(mc_matches) >= 2:
            first_pos = mc_matches[0].start() if mc_matches else len(body_no_prefix)
            prompt = body_no_prefix[:first_pos].strip() or body_no_prefix
            opts = [m.group(2).strip() for m in mc_matches[:4]]
            while len(opts) < 4:
                opts.append(f"Phương án {chr(65 + len(opts))}")

            c_idx = 0
            if ans_raw:
                m_letter = re.search(r"[A-D]", ans_raw.upper())
                if m_letter:
                    c_idx = ord(m_letter.group(0)) - ord("A")

            questions.append(
                CommunityQuestionDraft(
                    temp_id=_new_temp_id(),
                    sort_order=idx,
                    question_type="multiple_choice",
                    part_number=1,
                    chapter=default_chapter,
                    difficulty="medium",
                    prompt_markdown=prompt,
                    options=opts,
                    correct_answer={"index": c_idx},
                    points=0.25,
                    explanation_markdown=explanation,
                )
            )
        else:
            # Short answer
            sa_ans = ans_raw or "0"
            questions.append(
                CommunityQuestionDraft(
                    temp_id=_new_temp_id(),
                    sort_order=idx,
                    question_type="short_answer",
                    part_number=3,
                    chapter=default_chapter,
                    difficulty="medium",
                    prompt_markdown=body_no_prefix,
                    options={"unit": "", "placeholder": "Tô tối đa 4 ký tự"},
                    correct_answer=_build_short_correct(sa_ans),
                    points=0.5 if norm_subject == "math" else 0.25,
                    explanation_markdown=explanation,
                )
            )

    if not questions:
        return None

    return CommunityExamDraft(
        title=(title or "").strip() or "Đề thi bóc tách từ văn bản",
        description="Bản nháp tự động phân tích theo cấu trúc đề GDPT 2018.",
        subject_id=norm_subject,
        grade=norm_grade,
        book_series="ALL",
        exam_type="thptqg",
        duration_minutes=90 if norm_subject == "math" else 50,
        questions=questions,
    )


def _build_manual_fallback_draft(
    *,
    subject_id: str,
    grade: int,
    title: Optional[str],
) -> CommunityExamDraft:
    norm_subject: Literal["math", "physics", "chemistry"] = (
        subject_id if subject_id in ("math", "physics", "chemistry") else "math"
    )
    norm_grade = _normalize_grade(grade, 12)
    default_chapter = SUBJECT_DEFAULT_CHAPTER.get(norm_subject, "Chuyên đề tổng hợp")
    sa_pts = 0.5 if norm_subject == "math" else 0.25

    questions = [
        CommunityQuestionDraft(
            temp_id=_new_temp_id(),
            sort_order=1,
            question_type="multiple_choice",
            part_number=1,
            chapter=default_chapter,
            difficulty="easy",
            prompt_markdown="Câu 1 (Phần I - Trắc nghiệm 4 lựa chọn): Nhập nội dung câu hỏi và công thức LaTeX tại đây.",
            options=[
                "Phương án A",
                "Phương án B",
                "Phương án C",
                "Phương án D",
            ],
            correct_answer={"index": 0},
            points=0.25,
            explanation_markdown="Nhập lời giải chi tiết cho câu hỏi Phần I.",
        ),
        CommunityQuestionDraft(
            temp_id=_new_temp_id(),
            sort_order=2,
            question_type="true_false",
            part_number=2,
            chapter=default_chapter,
            difficulty="medium",
            prompt_markdown="Câu 2 (Phần II - Đúng/Sai): Cho mệnh đề tổng quát, xét tính đúng sai của 4 phát biểu sau:",
            options=[
                "a) Phát biểu a",
                "b) Phát biểu b",
                "c) Phát biểu c",
                "d) Phát biểu d",
            ],
            correct_answer={"values": [True, False, True, False]},
            points=1.0,
            explanation_markdown="Giải thích từng ý a), b), c), d).",
        ),
        CommunityQuestionDraft(
            temp_id=_new_temp_id(),
            sort_order=3,
            question_type="short_answer",
            part_number=3,
            chapter=default_chapter,
            difficulty="medium",
            prompt_markdown="Câu 3 (Phần III - Trả lời ngắn): Tính giá trị và điền kết quả tối đa 4 ký tự (VD: `12,5`).",
            options={"unit": "", "placeholder": "Tô tối đa 4 ký tự"},
            correct_answer={"accepted": ["12,5", "12.5"], "numeric_value": 12.5, "tolerance": 0.01},
            points=sa_pts,
            explanation_markdown="Nhập hướng dẫn giải cho câu trả lời ngắn.",
        ),
    ]

    return CommunityExamDraft(
        title=(title or "").strip() or "Bản nháp đề thi GDPT 2018",
        description="Bản nháp khởi tạo 3 phần chuẩn Bộ GD&ĐT 2025/2026 để chỉnh sửa song song.",
        subject_id=norm_subject,
        grade=norm_grade,
        book_series="ALL",
        exam_type="thptqg",
        duration_minutes=90 if norm_subject == "math" else 50,
        questions=questions,
    )


def extract_exam_draft(
    *,
    file_bytes: Optional[bytes] = None,
    filename: Optional[str] = None,
    mime_type: Optional[str] = None,
    raw_text: Optional[str] = None,
    subject_id: str = "math",
    grade: int = 12,
    title: Optional[str] = None,
    source_file_url: Optional[str] = None,
) -> ExamExtractOut:
    warnings: List[str] = []
    norm_subject = subject_id if subject_id in ("math", "physics", "chemistry") else "math"
    norm_grade = _normalize_grade(grade, 12)

    # Extract readable text from .txt/.md files if raw_text is empty
    effective_text = (raw_text or "").strip()
    ext = os.path.splitext(filename or "")[1].lower()
    if not effective_text and file_bytes and ext in (".txt", ".md"):
        try:
            effective_text = file_bytes.decode("utf-8").strip()
        except UnicodeDecodeError:
            try:
                effective_text = file_bytes.decode("utf-8", errors="ignore").strip()
            except Exception:
                effective_text = ""

    # Tier 1: Gemini Multimodal when API key is configured and SDK is available
    api_key = os.getenv("GEMINI_API_KEY", "").strip()
    has_file = bool(file_bytes)
    within_inline_cap = (not has_file) or (len(file_bytes or b"") <= INLINE_GEMINI_MAX_BYTES)

    if api_key and genai is not None and types is not None:
        if not within_inline_cap:
            warnings.append(
                "Tệp vượt quá giới hạn 9 MB cho Gemini inline; hệ thống chuyển sang bộ phân tích dự phòng."
            )
        elif has_file or effective_text:
            try:
                client = genai.Client(api_key=api_key)
                model_name = (os.getenv("GEMINI_MODEL", "gemini-2.5-flash") or "gemini-2.5-flash").strip()
                instruction_prompt = (
                    "Bạn là trợ lý chuyên bóc tách đề thi THPT Quốc gia Việt Nam theo cấu trúc GDPT 2018 (3 phần: "
                    "Phần I multiple_choice 4 phương án A/B/C/D; Phần II true_false gồm 4 mệnh đề a/b/c/d; "
                    "Phần III short_answer tối đa 4 ký tự). Hãy trích xuất toàn bộ câu hỏi thành JSON đúng schema.\n"
                    "Quy ước bắt buộc:\n"
                    "- Mọi công thức toán/lý/hóa phải bọc bằng KaTeX `$...$`.\n"
                    "- `question_type`: 'multiple_choice' (part_number=1), 'true_false' (part_number=2), 'short_answer' (part_number=3).\n"
                    "- Với `short_answer`, điền `correct_short_text` ngắn gọn (tối đa 4 ký tự nếu là số, dùng dấu phẩy hoặc chấm).\n"
                    f"- Môn mặc định: {norm_subject}, Lớp: {norm_grade}.\n"
                )
                if effective_text:
                    instruction_prompt += f"\nNội dung văn bản bổ sung:\n{effective_text}\n"

                contents: List[Any] = []
                if has_file and file_bytes is not None:
                    resolved_mime = (mime_type or "").strip() or (
                        "application/pdf" if ext == ".pdf" else "image/png"
                    )
                    contents.append(types.Part.from_bytes(data=file_bytes, mime_type=resolved_mime))
                contents.append(instruction_prompt)

                config = types.GenerateContentConfig(
                    response_mime_type="application/json",
                    response_json_schema=ExtractedExamDraft.model_json_schema(),
                    temperature=0.1,
                    max_output_tokens=8192,
                    http_options=types.HttpOptions(timeout=45000),
                )
                response = client.models.generate_content(
                    model=model_name,
                    contents=contents,
                    config=config,
                )
                raw_json = json.loads(response.text or "{}")
                direct_draft = _try_normalize_direct_draft(
                    raw_json,
                    subject_id=norm_subject,
                    grade=norm_grade,
                    title=title,
                )
                if direct_draft is not None:
                    return ExamExtractOut(
                        extractor_source="gemini",
                        source_file_url=source_file_url,
                        source_file_name=filename,
                        source_mime_type=mime_type,
                        warnings=warnings,
                        draft=direct_draft,
                    )

                extracted = ExtractedExamDraft.model_validate(raw_json)
                if extracted.questions:
                    draft = _normalize_extracted_to_draft(
                        extracted,
                        subject_id=norm_subject,
                        grade=norm_grade,
                        title=title,
                    )
                    return ExamExtractOut(
                        extractor_source="gemini",
                        source_file_url=source_file_url,
                        source_file_name=filename,
                        source_mime_type=mime_type,
                        warnings=warnings,
                        draft=draft,
                    )
                warnings.append("Gemini không trích xuất được câu hỏi nào; chuyển sang bộ phân tích dự phòng.")
            except (json.JSONDecodeError, ValidationError) as exc:
                logger.warning("Gemini returned invalid structured JSON: %s", exc)
                warnings.append(
                    "Phản hồi AI chưa đúng cấu trúc JSON chuẩn; hệ thống chuyển sang bộ phân tích dự phòng."
                )
            except Exception as exc:
                logger.warning("Gemini extraction failed: %s", exc)
                warnings.append(
                    "Không thể gọi Gemini AI lúc này (hết hạn mức hoặc mất kết nối); đã chuyển sang chế độ dự phòng."
                )
    else:
        if has_file and not effective_text:
            warnings.append(
                "Chưa cấu hình GEMINI_API_KEY nên chưa thể OCR tự động ảnh/PDF. Tệp gốc đã được giữ ở khung bên trái để bạn đối chiếu và nhập/dán văn bản ở khung bên phải."
            )

    # Tier 2a: Local Vietnamese Regex Parser
    if effective_text:
        parsed_draft = _parse_local_vietnamese_text(
            effective_text,
            subject_id=norm_subject,
            grade=norm_grade,
            title=title,
        )
        if parsed_draft is not None:
            return ExamExtractOut(
                extractor_source="local_parser",
                source_file_url=source_file_url,
                source_file_name=filename,
                source_mime_type=mime_type,
                warnings=warnings,
                draft=parsed_draft,
            )
        warnings.append(
            "Không nhận diện được các mục 'Câu 1.', 'Câu 2.' trong văn bản; đã tạo khung mẫu 3 phần để bạn chỉnh sửa trực tiếp."
        )

    # Tier 2b: Manual 3-part fallback template
    if not warnings:
        warnings.append(
            "Đã tạo mẫu đề 3 phần GDPT 2018. Bạn có thể dán văn bản đề thi để tách nhanh hoặc chỉnh sửa trực tiếp từng câu."
        )

    fallback_draft = _build_manual_fallback_draft(
        subject_id=norm_subject,
        grade=norm_grade,
        title=title,
    )
    return ExamExtractOut(
        extractor_source="manual_fallback",
        source_file_url=source_file_url,
        source_file_name=filename,
        source_mime_type=mime_type,
        warnings=warnings,
        draft=fallback_draft,
    )

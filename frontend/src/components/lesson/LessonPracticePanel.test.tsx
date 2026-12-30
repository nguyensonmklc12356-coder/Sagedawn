import { fireEvent, render, screen, waitFor } from "@testing-library/react";
import { describe, expect, it, vi } from "vitest";
import { LanguageProvider } from "../../context/LanguageContext";
import { submitQuiz } from "../../api/curriculum";
import type { LessonDetail, QuizQuestion } from "../../types";
import { LessonWorkspace } from "../LessonWorkspace";
import { isQuizQuestionAnswered } from "./quizHelpers";

vi.mock("../../api/curriculum", () => ({ submitQuiz: vi.fn() }));
vi.mock("../../labs/LabContainer", () => ({ LabContainer: () => null }));

const question: QuizQuestion = {
  id: "q1", question_type: "multiple_choice", prompt_markdown: "Chọn đáp án",
  options: ["Một", "Hai"], correct_index: 1, correct_answer: {index:1}, explanation_markdown: "Giải thích mẫu",
};
const lesson: LessonDetail = {
  id: "demo", subject_id: "physics", grade: 11, book_series: "KNTT", chapter: "Chương I", title: "Dao động",
  summary: "", theory_markdown: "", has_lab: false, sim_type: "none", sim_config: {}, is_completed: false,
  quiz_questions: [question, {...question, id: "q2"}], quiz_attempts: [], resources: [],
  exercises: [{ id:"e1", source_label:"Cơ bản · Đọc đồ thị", prompt_markdown:"Tính li độ", hint_markdown:"Xem trục tung", solution_markdown:"Lời giải mẫu", lab_params:null }],
};

function setup() {
  const sync = vi.fn();
  render(<LanguageProvider><LessonWorkspace lesson={lesson} initialViewMode="practice"
    onBack={vi.fn()} onLessonUpdated={vi.fn()} onPracticeLocation={sync}/></LanguageProvider>);
  return sync;
}
function click(name: string | RegExp) {
  fireEvent.click(screen.getByRole("button", {name}));
}

describe("Practice in lesson workspace", () => {
  it("retains answers between questions and clears outdated feedback when edited", () => {
    setup();
    fireEvent.click(screen.getByText("Một"));
    click("Kiểm tra đáp án");
    expect(screen.getByText(/Chưa đúng/)).toBeTruthy();
    fireEvent.click(screen.getByText("Hai"));
    expect(screen.queryByText(/Chưa đúng/)).toBeNull();
    click("Kiểm tra đáp án");
    click("Câu sau");
    expect(screen.queryByText(/Chính xác/)).toBeNull();
    click("Câu trước");
    expect(screen.getByText(/Chính xác/)).toBeTruthy();
  });

  it("requires all four true/false statements for completion", () => {
    const tf = {...question, question_type:"true_false" as const};
    expect(isQuizQuestionAnswered(tf, {tf:[false, true, null, null]})).toBe(false);
    expect(isQuizQuestionAnswered(tf, {tf:[false, true, false, false]})).toBe(true);
  });

  it("warns before submitting incomplete work and can filter errors after grading", async () => {
    vi.mocked(submitQuiz).mockResolvedValueOnce({
      attempt_id:"attempt", score:1, total:2, percentage:50, is_completed:false,
      breakdown: ["q1", "q2"].map((id, i) => ({
        question_id:id, correct_index:1, selected_index:i ? null : 1, is_correct:!i, explanation_markdown:"",
      })),
    });
    setup();
    fireEvent.click(screen.getByText("Hai"));
    click("Nộp bài");
    expect(submitQuiz).not.toHaveBeenCalled();
    click("Làm tiếp");
    expect(screen.getByRole("heading", {name:"Câu 2"})).toBeTruthy();
    click("Nộp bài");
    click("Vẫn nộp bài");
    await waitFor(() => expect(screen.getByText(/1\/2 điểm/)).toBeTruthy());
    expect(submitQuiz).toHaveBeenCalledWith("demo", {q1:{choice:1}});
    click("Chỉ xem câu sai");
    expect(screen.queryByRole("button", {name:/Câu 1 ·/})).toBeNull();
    click("Làm lại");
    expect(screen.getByText("0/2 câu")).toBeTruthy();
  });

  it("keeps the question across practice tabs and reveals only requested help", () => {
    const sync = setup();
    click("Câu sau");
    click("Tự luận 1");
    expect(sync).toHaveBeenLastCalledWith("demo", "exercises");
    expect(screen.queryByText("Xem trục tung")).toBeNull();
    click("Gợi ý");
    expect(screen.getByText("Xem trục tung")).toBeTruthy();
    expect(screen.queryByText("Lời giải mẫu")).toBeNull();
    click("Trắc nghiệm 2");
    expect(screen.getByRole("heading", {name:"Câu 2"})).toBeTruthy();
    click("Xem tất cả");
    expect(screen.getAllByRole("article")).toHaveLength(2);
  });
});

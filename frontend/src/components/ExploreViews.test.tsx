import { fireEvent, render, screen, waitFor } from "@testing-library/react";
import { describe, expect, it, vi } from "vitest";
import { LanguageProvider } from "../context/LanguageContext";
import { SimulationGalleryView } from "./SimulationGalleryView";
import { ExamHubView } from "./ExamHubView";
import { SANDBOX_LABS, resolveInitialLab } from "./labCatalog";
import { buildLabPath, parseLocationRoute } from "../routes/routes";
import { startOrResumeExamAttempt } from "../api/client";

vi.mock("../context/AuthContext", () => ({useAuth:()=>({user:null})}));
vi.mock("../api/client", async importOriginal => ({
  ...await importOriginal<typeof import("../api/client")>(),
  fetchExams:vi.fn().mockResolvedValue([{id:"exam1",slug:"demo",title:"Đề cơ học",grade:11,
    subject_id:"physics",exam_type:"midterm",duration_minutes:45,question_count:8,best_score:null,total_points:10,
    part_counts:{multiple_choice:6,true_false:1,short_answer:1}}]),
  fetchExamAttempts:vi.fn().mockResolvedValue([{exam_id:"exam1",status:"in_progress",mode:"timed_mock"}]),
  fetchExamAnalytics:vi.fn().mockResolvedValue(null),
  startOrResumeExamAttempt:vi.fn().mockRejectedValue(new Error("Test offline")),
}));
function gallery() {
  const launch = vi.fn();
  render(<LanguageProvider><SimulationGalleryView onLaunchLab={launch} onBack={vi.fn()} onOpenLessonLab={vi.fn()}/></LanguageProvider>);
  return launch;
}
describe("Explore pages",()=>{
  it("preserves the selected experiment when opening a bookmarked link",()=>{
    for (const lab of SANDBOX_LABS) {
      const search = "?" + new URLSearchParams({preset:JSON.stringify(lab.defaultConfig)});
      const route = parseLocationRoute(buildLabPath(lab.simType),search);
      if (route.kind!=="sandbox") throw Error(lab.id);
      expect(resolveInitialLab(route.sim,route.preset).id).toBe(lab.id);
    }
  });
  it("includes hybrid labs for both filters and finds Young without accents",()=>{
    const launch = gallery();
    for(const value of ["2D","3D"]) {
      fireEvent.change(screen.getByLabelText("Kiểu mô phỏng"), {target:{value}});
      expect(screen.getByRole("button",{name:"Mở Con lắc lò xo"})).toBeTruthy();
    }
    fireEvent.change(screen.getByLabelText("Tìm thí nghiệm"),{target:{value:"khe y ang"}});
    expect(screen.getAllByRole("article")).toHaveLength(1);
    fireEvent.click(screen.getByRole("button",{name:"Mở Giao thoa khe Young"}));
    expect(launch).toHaveBeenCalledWith("wave_interference",expect.objectContaining({mode:"young"}));
  });
  it("filters by subject and clears a search with no matches",()=>{
    gallery();
    fireEvent.click(screen.getByRole("button",{name:"Hóa học"}));
    expect(screen.getByRole("button",{name:/Mở Chuẩn độ/})).toBeTruthy();
    fireEvent.change(screen.getByLabelText("Tìm thí nghiệm"),{target:{value:"xyz"}});
    fireEvent.click(screen.getByText("Xóa bộ lọc"));
    expect(screen.getAllByRole("article")).toHaveLength(SANDBOX_LABS.length);
  });
  it("keeps resume separate from starting over and uses the selected exam mode",async()=>{
    render(<LanguageProvider><ExamHubView onBack={vi.fn()} onGoToStudy={vi.fn()} onOpenLabFromExam={vi.fn()}/></LanguageProvider>);
    fireEvent.click(await screen.findByRole("button",{name:"Thi tiếp"}));
    expect(startOrResumeExamAttempt).toHaveBeenCalledWith("exam1",false,"timed_mock");
    await waitFor(()=>expect(screen.getByText("Test offline")).toBeTruthy());
    fireEvent.click(screen.getByRole("button",{name:"Luyện tập"}));
    await waitFor(()=>expect(startOrResumeExamAttempt).toHaveBeenCalledWith("exam1",false,"instant_practice"));
  });
});

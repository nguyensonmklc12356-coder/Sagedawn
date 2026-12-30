import { useState } from "react";
import {
  ArrowLeft, CheckCircle2, ChevronRight, FlaskConical, List, Plus, Search, Trophy, X
} from "lucide-react";
import type {
  BookSeries, GradeFilter, LessonDetail, LessonListItem, PracticeTabMode,
  StudyDifficulty, StudyMode, SubjectId, WorkspaceLaunchMode
} from "../types";
import { PracticeHubView } from "./PracticeHubView";
import { MathText } from "./MathText";
import { GradePicker, ModePicker, subjectIds, useStudyNames } from "./lesson/StudyControls";

interface LessonListViewProps {
  lastLesson?: LessonDetail | null;
  subjectId: SubjectId;
  studyMode: StudyMode;
  onStudyModeChange: (mode: StudyMode) => void;
  onSubjectChange: (subject: SubjectId) => void;
  lessons: LessonListItem[];
  loading: boolean;
  grade: GradeFilter;
  book: BookSeries;
  searchQuery: string;
  onGradeChange: (g: GradeFilter) => void;
  onBookChange: (b: BookSeries) => void;
  onSearchChange: (q: string) => void;
  onSelectLesson: (
    lessonId: string,
    initialMode?: WorkspaceLaunchMode,
    difficulty?: StudyDifficulty,
    practiceTab?: PracticeTabMode
  ) => void;
  onOpenAddModal?: () => void;
  onOpenSandbox?: () => void;
  onOpenAchievements?: () => void;
  onBack: () => void;
}

function chapterKey(item: LessonDetail | LessonListItem) {
  return item.grade + "::" + item.chapter;
}

export function LessonListView(props: LessonListViewProps) {
  const { subjectId, lessons, lastLesson, loading, studyMode, grade, searchQuery, onSelectLesson,
    onSearchChange, onOpenSandbox, onOpenAchievements, onOpenAddModal } = props;
  const names = useStudyNames();
  const [selected, setSelected] = useState(() =>
    lastLesson?.subject_id === subjectId ? chapterKey(lastLesson) : "");
  const [status, setStatus] = useState("all");
  const practice = studyMode === "practice";
  const labs = studyMode === "simulation";
  const searching = !!searchQuery.trim();
  const available = lessons.filter(l => l.subject_id === subjectId && (grade === "all" || l.grade === grade) && (!labs || l.has_lab));
  const filtered = practice && status !== "all";
  const items = filtered ? available.filter(l => l.is_completed === (status === "done")) : available;
  const groups = new Map<string, LessonListItem[]>();
  for (const item of items) {
    const key = chapterKey(item);
    if (!groups.has(key)) groups.set(key, []);
    groups.get(key)!.push(item);
  }
  const chapters = [...groups.entries()];
  const current = searching || selected === "all" ? "all" : groups.has(selected) ? selected : chapters[0]?.[0];
  const completed = available.filter(l => l.is_completed).length;
  const selectChapter = (key: string) => {
    setSelected(key);
    if (searching) onSearchChange("");
    window.scrollTo(0, 0);
  };
  const label = (lesson: LessonListItem) => (grade === "all" ? "Lớp " + lesson.grade + " · " : "") + lesson.chapter;
  return <div className="dawn-wrap study-page">
    {practice ? <PracticeHubView {...props} onSubjectChange={id => { setSelected(""); props.onSubjectChange(id); }}/> :
    <header className={"study-course dawn-" + subjectId}>
      <div aria-hidden="true" className="study-art"><span className="dawn-still"/></div>
      <div>
        <button onClick={props.onBack} className="study-back"><ArrowLeft size={16}/> Các môn học</button>
        <h1>{names[subjectId]} {grade !== "all" && grade}</h1>
      </div>
      <div className="study-filters">
        <select aria-label="Đổi môn học" value={subjectId} onChange={e => { setSelected(""); props.onSubjectChange(e.target.value as SubjectId); }}>
          {subjectIds.map(s => <option key={s} value={s}>{names[s]}</option>)}
        </select>
        <GradePicker {...props}/>
      </div>
    </header>}
    <div className="study-row study-options">
      <ModePicker {...props}/>
      <div className="study-filters">
        {practice && <select aria-label="Trạng thái bài" value={status} onChange={e => setStatus(e.target.value)}>
          <option value="all">Mọi trạng thái</option>
          <option value="todo">Chưa hoàn thành</option>
          <option value="done">Đã hoàn thành</option>
        </select>}
        {labs && onOpenSandbox && <button className="study-link" onClick={onOpenSandbox}>Lab tự do</button>}
        {onOpenAddModal && <button className="study-link" onClick={onOpenAddModal}><Plus size={16}/> Thêm bài</button>}
        <label className="study-search"><Search size={18}/><input value={searchQuery} onChange={e => onSearchChange(e.target.value)} aria-label="Tìm trong môn học" placeholder={"Tìm bài " + names[subjectId] + "…"} />
          {searchQuery && <button aria-label="Xóa tìm kiếm" onClick={() => onSearchChange("")}><X size={16}/></button>}
        </label>
      </div>
    </div>
    <div className="study-grid" aria-busy={loading}>
      <aside>
        <div className="study-chapters">
          <h2><List size={19}/> Mục lục</h2>
          <button aria-pressed={current === "all"} onClick={() => selectChapter("all")}>{searching ? "Tất cả kết quả" : "Tất cả các bài"} <small>{items.length}</small></button>
          {chapters.map(([key, list]) => <button key={key} aria-pressed={key === current} onClick={() => selectChapter(key)}>
            <span>{label(list[0])}</span><small>{list.length}</small>
          </button>)}
        </div>
        <select className="study-mobile-chapters" aria-label="Chọn chương" value={current ?? "all"} onChange={e => selectChapter(e.target.value)}>
          <option value="all">{searching ? "Tất cả kết quả" : "Tất cả các bài"}</option>
          {chapters.map(([key, list]) => <option key={key} value={key}>{label(list[0])}</option>)}
        </select>
        {!searching && !!available.length && onOpenAchievements && <button className="study-stats" onClick={onOpenAchievements}>
          <Trophy size={18}/> Hoàn thành {completed}/{available.length} bài <ChevronRight size={15}/>
          <progress value={completed} max={available.length}/>
        </button>}
      </aside>
      <div aria-live="polite">
        {loading ? <div className="study-empty">Đang tải bài học…</div> : !items.length ?
          <div className="study-empty">
            {filtered ? "Không có bài phù hợp với bộ lọc." : searching ? "Không tìm thấy bài phù hợp." : labs ? "Chưa có mô phỏng cho lớp này." : "Chưa có bài học cho lớp này."}
            <button className="study-link" onClick={() => filtered ? setStatus("all") : searching ? onSearchChange("") : labs ? props.onStudyModeChange("theory") : props.onGradeChange("all")}>
              {filtered ? "Xem mọi trạng thái" : searching ? "Xóa tìm kiếm" : labs ? "Xem lý thuyết" : "Xem tất cả các lớp"}
            </button>
          </div> :
          chapters.filter(([key]) => current === "all" || current === key).map(([key, list]) =>
            <section className="study-chapter" key={key}>
              <h2 className={current === "all" ? "" : "study-current-chapter"}>{label(list[0])}</h2>
              <ol>
                {list.map((lesson, i) => {
                  const number = lesson.id.match(/-bai-(\d+)$/)?.[1];
                  if (practice) return <li key={lesson.id} className="practice-row">
                    <button className="study-item" onClick={() => onSelectLesson(lesson.id, "practice", "all", "exercises")}>
                      <span className="study-number">{lesson.is_completed ? <CheckCircle2 aria-label="Đã học" size={21}/> : number || String(i+1).padStart(2, "0")}</span>
                      <MathText text={lesson.title} inline/>
                    </button>
                    <div className="practice-actions">
                      <button aria-label={"Tự luận · " + lesson.title} onClick={() => onSelectLesson(lesson.id, "practice", "all", "exercises")}>Tự luận</button>
                      {lesson.quiz_count > 0 && <button aria-label={"Trắc nghiệm · " + lesson.title} onClick={() => onSelectLesson(lesson.id, "practice", "all", "quiz")}>
                        Trắc nghiệm <span>{lesson.quiz_count}</span>
                      </button>}
                    </div>
                  </li>;
                  return <li key={lesson.id}>
                    <button className="study-item" onClick={() => onSelectLesson(lesson.id, labs ? "lab" : "lesson")}>
                      <span className="study-number">{lesson.is_completed ? <CheckCircle2 aria-label="Đã học" size={21}/> : number || String(i+1).padStart(2, "0")}</span>
                      <MathText text={lesson.title} inline/>
                      <ChevronRight size={19}/>
                    </button>
                    {!labs && lesson.has_lab && <button className="study-shortcut" aria-label={"Mở mô phỏng " + lesson.title} onClick={() => onSelectLesson(lesson.id, "lab")}><FlaskConical size={16}/><span>Mô phỏng</span></button>}
                  </li>;
                })}
              </ol>
            </section>
          )}
      </div>
    </div>
  </div>;
}

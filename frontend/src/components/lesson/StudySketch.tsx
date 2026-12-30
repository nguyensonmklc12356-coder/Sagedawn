import type { SubjectId } from "../../types";

// Small margin drawings for the lesson title, in the subject colours used on the home page.
export function StudySketch({ subject }: { subject: SubjectId }) {
  return <svg className="study-sketch" viewBox="0 0 215 84" fill="none" strokeWidth="2.4" strokeLinecap="round" strokeLinejoin="round" aria-hidden="true">
    <g stroke="#4757cf">
      {subject === "physics" && <>
        <path d="M8 43H204M22 13v59" stroke="#aebcef" strokeWidth="1.5" strokeDasharray="4 5"/>
        <path d="M22 43q23-58 46 0t46 0 46 0 46 0" />
        <circle cx="45" cy="14" r="5.4" fill="#ffc532"/>
        <circle cx="91" cy="72" r="5.4" fill="#8ac9ff"/>
        <path d="m184 19 5-7 5 7" stroke="#94a7ed" />
      </>}
      {subject === "math" && <>
        <path d="m73 10 44 48-66 12Z" fill="#e7e3ff"/>
        <path d="m73 10 88 14-44 34Z" fill="#cac6fc"/>
        <path d="m51 70 110-46m-88-14 29 39" strokeDasharray="3 5"/>
        <circle cx="73" cy="10" r="4.6" fill="#ffbd31"/><circle cx="117" cy="58" r="4.6" fill="#fff"/>
      </>}
      {subject === "chemistry" && <g stroke="#127683">
        <path d="M43 59 74 35l35 13 30-27 32 14m-62 13 8 23M74 35 69 9"/>
        <circle cx="74" cy="35" r="13" fill="#89e5d5"/><circle cx="109" cy="48" r="10" fill="#b0cafa"/>
        <circle cx="139" cy="21" r="12" fill="#89e5d5"/><circle cx="171" cy="35" r="7" fill="#ffcf52"/>
        <circle cx="43" cy="59" r="8" fill="#fff"/><circle cx="69" cy="9" r="6" fill="#ffcf52"/><circle cx="117" cy="71" r="6" fill="#fff"/>
      </g>}
    </g>
    <path d="m17 59 3 8 8 3-8 3-3 8-3-8-8-3 8-3zm145-56 2 6 6 2-6 2-2 6-2-6-6-2 6-2z" fill="#ffc230"/>
  </svg>;
}

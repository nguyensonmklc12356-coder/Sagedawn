export type SubjectId = "math" | "physics" | "chemistry";
export type GradeFilter = "all" | 10 | 11 | 12;
export type BookSeries = "ALL" | "KNTT" | "CTST" | "CD";
export type SimType =
  | "geometry_3d"
  | "cubic_func"
  | "spring_pendulum"
  | "wave_interference"
  | "em_wave"
  | "sound_speed"
  | "sound_frequency"
  | "electric_field"
  | "dc_circuit"
  | "projectile_drag"
  | "acid_base_titration"
  | "none";

export type WorkspaceLaunchMode = "lesson" | "lab" | "practice";
export type StudyMode = "theory" | "practice" | "simulation";
export type StudyDifficulty = "all" | "basic" | "apply" | "advanced";
export type PracticeTabMode = "exercises" | "quiz";

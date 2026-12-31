import raw from "./bank.json";
import syllabus from "./syllabus.json";

export type Question = {
  id: string;
  kind: "mcq" | "predict" | "identify" | "fix" | "complete" | "write";
  req: number;
  topic: string;
  subtopic: string;
  title: string;
  difficulty: string;
  objective: string;
  minutes: number;
  marks: number;
  group: string;
  prompt: string;
  code: string;
  needs: string;
  output?: string;
  answer: string;
  why: string;
  steps: string[];
  mistake: string;
  marking: string[];
  lesson: string;
  options?: string[];
  right?: number;
  line?: number;
  category?: string;
  seen?: string;
  template?: string;
  full?: string;
  hints?: string[];
  signature?: string;
  starter?: string;
  tests?: { call: string; expected: string }[];
  samples?: number;
  alternative?: string;
};
export const bank = raw.questions as unknown as Question[];
export const practice = raw.practice as unknown as Question[];
export const diagnostic = raw.diagnostic.map((id) =>
  bank.find((q) => q.id === id)!,
);
export { syllabus };
/** Practice sets reached from the examination menu. */
export const sets = [
  ["predict", "Predict the output", "P"],
  ["find-error", "Find the error", "I"],
  ["fix", "Fix the code", "K"],
  ["complete", "Complete the code", "C"],
  ["functions", "Write a function", "W"],
  ["problems", "Programming problems", "R"],
  ["oop", "Object-oriented programming", "O"],
  ["files", "Files and exceptions", "H"],
] as const;
export const kindName = (q: Question) =>
  practice.includes(q) ? "practice" : q.id[0];
/** Full program for the tracer, including a first call for functions. */
export const runnable = (q: Question) =>
  q.kind === "write"
    ? q.answer + "\n\nprint(" + q.tests![0].call + ")"
    : q.kind === "complete"
      ? q.full!
      : q.kind === "predict" || q.kind === "mcq"
        ? q.code
        : q.answer;

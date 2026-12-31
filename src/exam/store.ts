import { useSyncExternalStore } from "react";
import type { VirtualFiles } from "./python";

const key = "ahmed-salama.python.exam.v1";
/** ok is the fraction of the marks earned. r is the syllabus item. s is seconds. */
export type Attempt = {
  q: string;
  r: number;
  k: string;
  ok: number;
  s: number;
  t: number;
};
export type Mark = { marks: number; note: string };
export type MockRun = {
  started: number;
  deadline: number;
  answers: Record<string, string>;
  flags: string[];
  submitted?: number;
  auto?: boolean;
  marks?: Record<string, Mark>;
};
export type MockResult = {
  exam: number;
  score: number;
  total: number;
  at: number;
};
export type ExamState = {
  attempts: Attempt[];
  saved: string[];
  drafts: Record<string, string>;
  runs: Record<string, MockRun>;
  results: MockResult[];
  files: VirtualFiles | null;
};
export const blank = (): ExamState => ({
  attempts: [],
  saved: [],
  drafts: {},
  runs: {},
  results: [],
  files: null,
});
const object = (x: unknown): x is Record<string, unknown> =>
  !!x && typeof x === "object" && !Array.isArray(x);
const number = (x: unknown) => typeof x === "number" && Number.isFinite(x);
const words = (x: unknown): x is string[] =>
  Array.isArray(x) && x.every((v) => typeof v === "string");
const texts = (x: unknown) =>
  object(x) && Object.values(x).every((v) => typeof v === "string");

/** Reject a damaged backup before any of it is used. */
export function validate(p: unknown): ExamState {
  if (
    !object(p) ||
    !Array.isArray(p.attempts) ||
    !p.attempts.every(
      (a) =>
        object(a) &&
        typeof a.q === "string" &&
        typeof a.k === "string" &&
        [a.r, a.ok, a.s, a.t].every(number) &&
        (a.ok as number) >= 0 &&
        (a.ok as number) <= 1,
    ) ||
    !words(p.saved) ||
    !texts(p.drafts) ||
    !object(p.runs) ||
    !Object.values(p.runs).every(
      (r) =>
        object(r) &&
        number(r.started) &&
        number(r.deadline) &&
        texts(r.answers) &&
        words(r.flags) &&
        (r.submitted === undefined || number(r.submitted)) &&
        (r.marks === undefined ||
          (object(r.marks) &&
            Object.values(r.marks).every(
              (m) => object(m) && number(m.marks) && typeof m.note === "string",
            ))),
    ) ||
    !Array.isArray(p.results) ||
    !p.results.every(
      (r) => object(r) && [r.exam, r.score, r.total, r.at].every(number),
    ) ||
    !(
      p.files === null ||
      (object(p.files) &&
        Object.values(p.files).every(
          (f) =>
            object(f) &&
            (typeof f.text === "string" || typeof f.b64 === "string"),
        ))
    )
  )
    throw Error("Invalid exam data");
  const { attempts, saved, drafts, runs, results, files } =
    p as unknown as ExamState;
  return { attempts, saved, drafts, runs, results, files };
}
let state = blank();
try {
  state = validate(JSON.parse(localStorage.getItem(key) || "null"));
} catch {}
const listeners = new Set<() => void>();
export const get = () => state;
export function put(next: Partial<ExamState>) {
  state = { ...state, ...next };
  if (state.attempts.length > 3000)
    state = { ...state, attempts: state.attempts.slice(-3000) };
  try {
    localStorage.setItem(key, JSON.stringify(state));
  } catch {
    alert("Storage is full or unavailable. Export your progress now.");
  }
  listeners.forEach((f) => f());
}
export const useExam = () =>
  useSyncExternalStore((f) => {
    listeners.add(f);
    return () => listeners.delete(f);
  }, get);

export function band(percent: number) {
  if (percent < 50) return "Review the foundational lessons.";
  if (percent < 70) return "Complete additional guided practice.";
  if (percent < 85) return "Focus on weaker topics and timed exercises.";
  return "Progress to the challenging mock examinations.";
}
export const ENOUGH = 20;
export const AREAS = 4;
const mean = (a: number[]) =>
  a.length ? a.reduce((s, v) => s + v, 0) / a.length : 0;
const percent = (a: Attempt[]) => Math.round(100 * mean(a.map((x) => x.ok)));

/** Summarize attempts. The latest attempt at each question decides its status. */
export function analyse(
  attempts: Attempt[],
  topics: { id: number; category: string }[],
) {
  const byQuestion = new Map<string, Attempt[]>();
  for (const a of attempts)
    byQuestion.set(a.q, [...(byQuestion.get(a.q) || []), a]);
  const latest = [...byQuestion.values()].map((a) => a.at(-1)!);
  const topic = new Map<number, { count: number; score: number }>();
  for (const { id } of topics) {
    const mine = latest.filter((a) => a.r === id);
    if (mine.length)
      topic.set(id, { count: mine.length, score: percent(mine) });
  }
  const category = (id: number) => topics.find((t) => t.id === id)?.category;
  const areas = new Set(latest.map((a) => category(a.r))).size;
  const repeated = [...byQuestion.values()].filter((a) => a.length > 1);
  return {
    attempted: latest.length,
    correct: attempts.filter((a) => a.ok === 1).length,
    incorrect: attempts.filter((a) => a.ok < 1).length,
    accuracy: percent(latest),
    seconds: Math.round(mean(attempts.map((a) => a.s))),
    topic,
    areas,
    ready: latest.length >= ENOUGH && areas >= AREAS,
    wrong: latest.filter((a) => a.ok < 1).map((a) => a.q),
    mistakes: [...byQuestion.entries()]
      .filter(([, a]) => a.filter((x) => x.ok < 1).length > 1)
      .map(([q, a]) => ({
        q,
        times: a.filter((x) => x.ok < 1).length,
        solved: a.at(-1)!.ok === 1,
      })),
    improvement: repeated.length
      ? percent(repeated.map((a) => a.at(-1)!)) -
        percent(repeated.map((a) => a[0]))
      : null,
    kinds: Object.fromEntries(
      [...new Set(latest.map((a) => a.k))].map((k) => [
        k,
        percent(latest.filter((a) => a.k === k)),
      ]),
    ) as Record<string, number>,
    kindCounts: Object.fromEntries(
      [...new Set(latest.map((a) => a.k))].map((k) => [
        k,
        latest.filter((a) => a.k === k).length,
      ]),
    ) as Record<string, number>,
  };
}

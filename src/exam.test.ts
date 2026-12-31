import { expect, test } from "vitest";
import {
  bank,
  diagnostic,
  practice,
  syllabus,
  type Question,
} from "./exam/data";
import lessons from "./exam/lessons.json";
import papers from "./exam/mocks.json";
import outline from "./exam/outline.json";
import { tidy } from "./exam/python";
import { analyse, band, blank, validate, type Attempt } from "./exam/store";

const mocks = papers as unknown as {
  minutes: number;
  marks: number;
  sections: { questions: Question[] }[];
}[];
const count = (prefix: string) => bank.filter((q) => q.id[0] === prefix).length;
test("question bank matches the requested distribution", () => {
  expect(["P", "I", "K", "C", "W", "R", "O", "H"].map(count)).toEqual([
    40, 30, 30, 30, 25, 25, 10, 10,
  ]);
  expect(
    ["Foundational", "Intermediate", "Challenging"].map(
      (d) => bank.filter((q) => q.difficulty === d).length,
    ),
  ).toEqual([60, 90, 50]);
  expect(new Set(bank.map((q) => q.id)).size).toBe(200);
  expect(
    ["Loops", "Scope and functions", "Exceptions", "Files"].map(
      (g) => practice.filter((q) => q.group === g).length,
    ),
  ).toEqual([25, 20, 25, 20]);
  expect(diagnostic).toHaveLength(12);
});
test("every question carries the required information", () => {
  const every = [
    ...bank,
    ...practice,
    ...mocks.flatMap((m) => m.sections.flatMap((s) => s.questions)),
  ];
  expect(new Set(every.map((q) => q.id)).size).toBe(every.length);
  for (const q of every) {
    for (const field of [
      "title",
      "topic",
      "subtopic",
      "difficulty",
      "objective",
      "prompt",
      "needs",
      "answer",
      "why",
      "mistake",
      "lesson",
    ] as const)
      expect(q[field], q.id + " " + field).toBeTruthy();
    expect(q.minutes).toBeGreaterThan(0);
    expect(q.marks).toBeGreaterThan(0);
    expect(q.steps.length, q.id).toBeGreaterThan(0);
    expect(q.marking.length, q.id).toBeGreaterThan(0);
    if (q.kind === "write") expect(q.tests!.length).toBeGreaterThan(1);
    else if (q.kind !== "mcq") expect(q.output).toBeTruthy();
  }
});
test("mock papers have the published marks and no shared questions", () => {
  expect(mocks.map((m) => [m.minutes, m.marks])).toEqual([
    [60, 50],
    [90, 75],
    [120, 100],
  ]);
  expect(
    mocks.map((m) =>
      m.sections.map((s) => s.questions.reduce((n, q) => n + q.marks, 0)),
    ),
  ).toEqual([
    [10, 10, 10, 10, 10],
    [10, 15, 15, 15, 10, 10],
    [10, 15, 15, 10, 15, 10, 15, 10],
  ]);
  const text = (q: { title: string; code: string; answer: string }) =>
    q.title + q.code + q.answer;
  const used = mocks.flatMap((m) =>
    m.sections.flatMap((s) => s.questions.map(text)),
  );
  expect(new Set(used).size).toBe(used.length);
  const known = new Set(bank.map(text));
  expect(used.filter((x) => known.has(x))).toEqual([]);
});
test("lessons and syllabus are complete", () => {
  const ids = (k: string) => lessons.lessons.filter((l) => l.id[0] === k);
  expect(["A", "B", "C", "D", "T"].map((k) => ids(k).length)).toEqual([
    8, 9, 11, 10, 2,
  ]);
  expect(outline.map((l) => l.id)).toEqual(lessons.lessons.map((l) => l.id));
  expect(lessons.reference).toHaveLength(15);
  expect(syllabus.map((s) => s.id)).toEqual(
    Array.from({ length: 40 }, (_, i) => i + 1),
  );
  for (const s of syllabus.filter((s) => s.id < 35))
    expect(bank.filter((q) => q.req === s.id).length).toBe(s.questions);
});
const attempt = (q: string, r: number, ok: number): Attempt => ({
  q,
  r,
  k: "P",
  ok,
  s: 10,
  t: 1,
});
test("readiness waits for enough evidence and uses the latest answer", () => {
  let a = analyse([attempt("P01", 4, 0), attempt("P01", 4, 1)], syllabus);
  expect([a.attempted, a.accuracy, a.improvement, a.ready]).toEqual([
    1,
    100,
    100,
    false,
  ]);
  expect(a.wrong).toEqual([]);
  a = analyse([attempt("P01", 4, 0), attempt("P01", 4, 0)], syllabus);
  expect(a.mistakes).toEqual([{ q: "P01", times: 2, solved: false }]);
  const many = Array.from({ length: 20 }, (_, i) =>
    attempt("Q" + i, [1, 8, 14, 21][i % 4], i < 10 ? 1 : 0),
  );
  expect(analyse(many, syllabus)).toMatchObject({ ready: true, accuracy: 50 });
  expect(
    analyse(
      many.map((x) => ({ ...x, r: 1 })),
      syllabus,
    ).ready,
  ).toBe(false);
  expect([49, 50, 69, 70, 84, 85].map((n) => band(n).split(" ")[0])).toEqual([
    "Review",
    "Complete",
    "Complete",
    "Focus",
    "Focus",
    "Progress",
  ]);
});
test("damaged exam backups are refused", () => {
  expect(validate(JSON.parse(JSON.stringify(blank())))).toEqual(blank());
  for (const bad of [
    null,
    {},
    { ...blank(), attempts: [{ q: "P01" }] },
    { ...blank(), attempts: [attempt("P01", 1, 7)] },
    { ...blank(), runs: { 1: { started: 1 } } },
    { ...blank(), files: { a: 3 } },
  ])
    expect(() => validate(bad)).toThrow();
});
test("output comparison ignores only outer blank lines and trailing spaces", () => {
  expect(tidy("a \nb\n")).toBe("a\nb");
  expect(tidy(" a")).not.toBe("a");
  expect(tidy("a\n\nb")).not.toBe("a\nb");
});

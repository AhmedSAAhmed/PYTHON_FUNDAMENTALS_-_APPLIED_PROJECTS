import { expect, test } from "vitest";
import c from "./course.json";
import m from "./map.json";
import sources from "../sources.json";
test("complete ordered coverage", () => {
  expect(m.map((x) => [x.source, x.heading])).toEqual(
    sources.flatMap((p) => p.sec.map(([a, h]) => [p.url + "#" + a, h])),
  );
  expect(new Set(m.map((x) => x.id)).size).toBe(327);
  expect(c.lessons.map((l) => l.exerciseIds.length)).toEqual([
    15, 15, 20, 15, 15, 15, 15, 10,
  ]);
  expect(c.lessons.flatMap((l) => l.exerciseIds)).toEqual(
    c.tasks.map((t) => t.id),
  );
  expect(
    ["Beginner", "Intermediate", "Challenging"].map(
      (d) => c.tasks.filter((t) => t.difficulty === d).length,
    ),
  ).toEqual([60, 42, 18]);
  expect([c.bugs.length, c.optional.length, c.traces.length]).toEqual([
    30, 12, 20,
  ]);
});

import book from "./reader.json";
import meanings from "./function-notes.json";
test("book keeps the ordered companion headings and indexes every call", () => {
  const sections = book.flat();
  expect(book.length).toBe(22);
  expect(new Set(sections.map((x) => x.key)).size).toBe(344);
  expect(
    sections
      .filter((x) => !x.key.startsWith("p") && x.key !== "02-comments")
      .map((x) => x.title),
  ).toEqual(m.filter((x) => x.chapter < 20).map((x) => x.heading));
  expect(sections.filter((x) => x.code && x.output)).toHaveLength(280);
  expect([...new Set(sections.flatMap((x) => x.calls))].sort()).toEqual(
    Object.keys(meanings)
      .map((x) => x + "()")
      .sort(),
  );
});

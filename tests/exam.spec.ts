import { test, expect, type Page } from "@playwright/test";
import bank from "../src/exam/bank.json" with { type: "json" };
import lessons from "../src/exam/lessons.json" with { type: "json" };
import mocks from "../src/exam/mocks.json" with { type: "json" };
import structured from "../src/exam/structured.json" with { type: "json" };
import syllabus from "../src/exam/syllabus.json" with { type: "json" };
const url =
  process.env.TEST_URL ||
  "http://127.0.0.1:4180/PYTHON_FUNDAMENTALS_-_APPLIED_PROJECTS/";
const key = "ahmed-salama.python.exam.v1";
test.use({
  launchOptions: process.platform === "win32" ? { channel: "msedge" } : {},
  reducedMotion: "reduce",
});
test.describe.configure({ mode: "parallel" });
test.setTimeout(100000);
const python = { timeout: 40000 };
const read = (page: Page) =>
  page.evaluate((k) => JSON.parse(localStorage.getItem(k) || "null"), key);
async function edit(page: Page, label: string, text: string) {
  await page.getByLabel(label, { exact: true }).click();
  await page.keyboard.press("Control+a");
  await page.keyboard.insertText(text);
}
type Question = {
  id: string;
  kind: string;
  answer: string;
  right?: number;
  line?: number;
  category?: string;
};
const paper = (n: number) =>
  mocks[n].sections.flatMap((s) => s.questions) as unknown as Question[];
const model = (n: number) =>
  Object.fromEntries(
    paper(n).flatMap((q) => [
      [q.id, q.kind === "mcq" ? String(q.right) : q.answer],
      ...(q.kind === "identify"
        ? [
            [q.id + ".line", String(q.line)],
            [q.id + ".type", q.category!],
          ]
        : []),
    ]),
  );

test("every supplementary and syllabus route opens", async ({ page }) => {
  const errors: string[] = [];
  page.on("pageerror", (e) => errors.push(e.message));
  await page.setViewportSize({ width: 390, height: 844 });
  await page.goto(url + "#/exam-preparation");
  await expect(page.locator("main h1")).toHaveText("Exam Preparation");
  const routes = new Set([
    ...lessons.lessons.map((l) => "/supplement/" + l.id),
    ...syllabus.flatMap((s) => [
      s.lesson,
      s.interactive,
      s.exercise,
      s.question,
    ]),
    ...[
      "predict",
      "find-error",
      "fix",
      "complete",
      "functions",
      "problems",
      "oop",
      "files",
      "topics",
      "topics/24",
      "mocks",
      "readiness",
      "syllabus",
      "diagnostic",
    ].map((x) => "/exam-preparation/" + x),
    "/supplement",
    "/supplement/notebooks",
    "/practice",
    "/tracer",
    "/exceptions",
    "/file-lab",
  ]);
  for (const route of routes) {
    await page.goto(url + "#" + route);
    await expect(page.locator("main h1, main h2").first(), route).toBeVisible();
    await expect(page.getByText("Return to course home"), route).toHaveCount(0);
    await expect(page.getByText("Page unavailable"), route).toHaveCount(0);
    if (route.startsWith("/exam-preparation/")) {
      expect(page.url(), route).toContain(route);
    }
    expect(
      await page.evaluate(() => document.body.scrollWidth <= innerWidth),
      route + " fits a phone",
    ).toBeTruthy();
  }
  expect(errors).toEqual([]);
});
test("layouts and chapter integration", async ({ page }) => {
  for (const [chapter, text] of [
    ["07", "Understanding while loops"],
    ["03", "Local versus global names"],
    ["06", "The LEGB rule"],
    ["13", "try and except"],
    ["11", "Nested loops"],
  ]) {
    await page.goto(url + "#/book/" + chapter + "-00");
    await page.locator("main").getByText(text, { exact: true }).click();
    await expect(page.locator("main h1")).toHaveText(text);
  }
  await page.getByRole("link", { name: "Exam Preparation" }).first().click();
  await expect(page.locator("main h1")).toHaveText("Exam Preparation");
  for (const theme of ["light", "dark"]) {
    for (const width of [390, 768, 1024, 1366, 1440, 1920]) {
      await page.setViewportSize({ width, height: 850 });
      expect(
        await page.evaluate(() => document.body.scrollWidth <= innerWidth),
      ).toBeTruthy();
    }
    await page.getByLabel("Light theme").click();
    await expect(page.locator("html")).toHaveAttribute(
      "data-theme",
      theme === "light" ? "dark" : "light",
    );
  }
});
test("prediction mode hides the answer, then explains it", async ({ page }) => {
  await page.goto(url + "#/exam-preparation/q/P25");
  await expect(page.getByText("Explained solution")).toHaveCount(0);
  await expect(page.getByText("Step through in the tracer")).toHaveCount(0);
  await expect(page.getByText("Submit prediction")).toBeDisabled();
  await page.getByLabel("Your predicted output").fill("[[0], [4], [0]]");
  await page.getByText("Submit prediction").click();
  await expect(page.getByText("Not correct yet")).toBeVisible();
  await expect(page.locator(".different")).toHaveCount(1);
  await expect(page.getByText("Line 2: rows becomes")).toBeVisible();
  await page.getByText("Try again").click();
  await page.getByLabel("Your predicted output").fill("[[4], [4], [4]]");
  await page.getByText("Submit prediction").click();
  await expect(page.getByRole("status").getByText("Correct")).toBeVisible();
  await page.getByText("Save for later").click();
  await page.goto(url + "#/exam-preparation/readiness");
  await expect(page.getByText("+100 points")).toBeVisible();
  await expect(page.getByText("A readiness level appears after")).toBeVisible();
  await page.reload();
  await expect(page.getByText("+100 points")).toBeVisible();
});
test("real Python marks functions, repairs and blanks", async ({ page }) => {
  await page.goto(url + "#/exam-preparation/q/W01");
  await edit(page, "Your answer", "def prime(n):\n    return n % 2 == 1");
  await page.getByText("Check answer").click();
  await expect(page.getByText("Partly correct")).toBeVisible(python);
  await page.getByText("Try again").click();
  await edit(page, "Your answer", "def prime(n):\n    while True: pass");
  await page.getByText("Check answer").click();
  await expect(page.getByText("Not correct yet")).toBeVisible(python);
  await expect(
    page.getByText("Stopped after too many steps").first(),
  ).toBeVisible();
  // A different valid answer must be accepted for a blank.
  await page.goto(url + "#/exam-preparation/q/C10");
  await page.getByText("Show a hint").click();
  await expect(page.getByText("Hint 1.")).toBeVisible();
  await page.goto(url + "#/exam-preparation/q/C04");
  await page.getByLabel("Replacement for the blank").fill("n = n + n");
  await page.getByText("Check answer").click();
  await expect(
    page.getByRole("status").getByText("Correct", { exact: true }),
  ).toBeVisible(python);
  const q = bank.questions.find((x) => x.id === "I02") as unknown as Question;
  await page.goto(url + "#/exam-preparation/q/I02");
  await page.getByLabel("Faulty line").selectOption(String(q.line));
  await page.getByLabel("Kind of error").selectOption(q.category!);
  await edit(page, "Your answer", q.answer);
  await page.getByText("Check answer").click();
  await expect(
    page.getByRole("status").getByText("Correct", { exact: true }),
  ).toBeVisible(python);
});
for (const n of [0, 1, 2])
  test(
    "mock " + (n + 1) + " gives model answers full marks",
    async ({ page }) => {
      const exam = mocks[n];
      await page.goto(url + "#/exam-preparation/mock/" + (n + 1));
      await page.getByText("Start the").click();
      await expect(page.getByRole("timer")).toHaveText(
        new RegExp(
          "0" +
            Math.floor((exam.minutes - 1) / 60) +
            ":59:|0" +
            Math.floor(exam.minutes / 60) +
            ":" +
            String(exam.minutes % 60).padStart(2, "0") +
            ":00|:29:",
        ),
      );
      await page.evaluate(
        ([k, id, answers]) => {
          const s = JSON.parse(localStorage.getItem(k as string)!);
          s.runs[id as string].answers = answers;
          localStorage.setItem(k as string, JSON.stringify(s));
        },
        [key, String(n + 1), model(n)] as const,
      );
      await page.reload();
      await page.getByText("Review and submit").click();
      await expect(page.getByText("Every question is answered.")).toBeVisible();
      await page.getByText("Submit the exam").click();
      await expect(
        page.getByText(`Practice score: ${exam.marks} of ${exam.marks}`),
      ).toBeVisible({ timeout: 90000 });
      const state = await read(page);
      expect(state.results).toHaveLength(1);
      expect(state.attempts).toHaveLength(paper(n).length);
    },
  );
test("mock answers, flags and deadline survive a refresh, and time ends the exam", async ({
  page,
}) => {
  await page.goto(url + "#/exam-preparation/mock/1");
  await page.getByText("Start the").click();
  await page.getByRole("radio").first().check();
  await page.getByText("Flag for review").click();
  await expect(page.getByText("Show a hint")).toHaveCount(0);
  await expect(page.getByText("Run code")).toHaveCount(0);
  const before = (await read(page)).runs[1];
  await page.reload();
  await expect(page.getByText("1 of 27 answered")).toBeVisible();
  await expect(page.getByRole("radio").first()).toBeChecked();
  await expect(page.getByText("Remove flag")).toBeVisible();
  expect((await read(page)).runs[1].deadline).toBe(before.deadline);
  await page.getByLabel("Question 11,").click();
  await page.getByLabel("Output", { exact: true }).fill("5 3 19.0");
  await page.getByText("Review and submit").click();
  await expect(page.getByText("Not answered: 25")).toBeVisible();
  await expect(page.getByText("Flagged for review: 1")).toBeVisible();
  // Move the stored deadline into the past, as if the student had been away.
  await page.evaluate((k) => {
    const s = JSON.parse(localStorage.getItem(k)!);
    s.runs[1].deadline = Date.now() - 1000;
    localStorage.setItem(k, JSON.stringify(s));
  }, key);
  await page.reload();
  await expect(
    page.getByText("Submitted automatically when the time expired."),
  ).toBeVisible(python);
  await expect(page.getByText("Practice score: 3 of 50")).toBeVisible();
  expect((await read(page)).results).toHaveLength(1);
  await page.reload();
  await expect(page.getByText("Practice score: 3 of 50")).toBeVisible();
  expect((await read(page)).results).toHaveLength(1);
  for (const view of ["paper", "key"]) {
    await page.goto(url + "#/exam-preparation/mock/1/" + view);
    await expect(page.locator(".paper-question")).toHaveCount(27);
  }
  await page.emulateMedia({ media: "print" });
  await expect(page.locator("header")).toBeHidden();
  await expect(page.getByText("Print or save as PDF")).toBeHidden();
});
test("tracer controls and limits", async ({ page }) => {
  await page.goto(url + "#/tracer");
  await page.getByText("Trace this program").click();
  await expect(page.getByText("Step 1 of")).toBeVisible(python);
  await page.getByRole("button", { name: "Next step" }).click();
  await page.getByRole("button", { name: "Next step" }).click();
  await expect(page.getByText("Step 3 of")).toBeVisible();
  await page.getByRole("button", { name: "Previous step" }).click();
  await expect(page.getByText("Step 2 of")).toBeVisible();
  await page.getByLabel("Speed").selectOption("300");
  await page.getByText("Resume", { exact: true }).click();
  // Each step is on screen briefly, so wait for progress and not for one step.
  await expect(page.getByText(/Step ([3-9]|1\d) of/)).toBeVisible();
  await page.getByText("Pause", { exact: true }).click();
  const held = await page.getByText(/^Step \d+ of/).textContent();
  await page.waitForTimeout(800);
  await expect(page.getByText(/^Step \d+ of/)).toHaveText(held!);
  await page.getByRole("button", { name: "Run to completion" }).click();
  await expect(page.locator(".trace .output pre")).toHaveText("9");
  await page.getByText("Reset", { exact: true }).click();
  await expect(page.getByText("Step 1 of")).toBeVisible();
  for (const [code, message] of [
    ["while True: pass", "Tracing stopped at the limit"],
    ["x = [1]\nprint(x[3])", "IndexError: list index out of range (line 2)"],
    ["print(1", "SyntaxError"],
  ]) {
    await edit(page, "Python code", code);
    await page.getByText("Trace this program").click();
    const end = page.getByRole("button", { name: "Run to completion" });
    if (!message.startsWith("Syntax")) {
      await expect(end.or(page.getByRole("alert")).first()).toBeVisible(python);
      if (await end.isVisible()) await end.click();
    }
    await expect(page.getByText(message).first()).toBeVisible(python);
  }
});
test("lesson visualizers", async ({ page }) => {
  await page.goto(url + "#/supplement/A-1");
  for (let i = 0; i < 5; i++) await page.getByText("Forward").click();
  await expect(page.getByText("Loop ends")).toBeVisible();
  await expect(page.getByText("Forward")).toBeDisabled();
  await page.getByText("Back", { exact: true }).click();
  await expect(page.getByText("Loop ends")).toHaveCount(0);
  await page.goto(url + "#/supplement/B-6");
  await page.getByRole("button", { name: "place" }).click();
  await page.getByText("Search the next scope").click();
  await page.getByText("Search the next scope").click();
  await expect(page.getByText("Found place in the global scope")).toBeVisible();
  await page.getByLabel("Any name").fill("missing_name");
  for (let i = 0; i < 3; i++)
    await page.getByText("Search the next scope").click();
  await expect(page.getByText("Python raises NameError")).toBeVisible();
  await page.goto(url + "#/supplement/B-3");
  await page.getByRole("button", { name: "Run to completion" }).click();
  await expect(page.locator(".trace .output pre")).toContainText("5\n10");
  await page.goto(url + "#/supplement/C-11");
  await page.getByRole("button", { name: "9", exact: true }).click();
  await expect(page.getByText("No handler matched")).toBeVisible(python);
  await expect(page.locator(".flow .visited")).toHaveCount(5);
  await page.getByRole("button", { name: "2", exact: true }).click();
  await expect(page.getByText("The program continued normally.")).toBeVisible(
    python,
  );
  await expect(page.locator(".flow li", { hasText: "Run else" })).toHaveClass(
    "visited",
  );
});
test("file laboratory, exception reference and backup", async ({ page }) => {
  page.on("dialog", (d) => d.accept());
  await page.goto(url + "#/file-lab");
  await page.getByText("Run on these files").click();
  await expect(page.getByText("Created report.txt.")).toBeVisible(python);
  await page.getByRole("button", { name: "report.txt" }).click();
  await expect(page.getByLabel("Contents of report.txt")).toHaveValue(
    "Total: 240.00\n",
  );
  await page.reload();
  await expect(page.getByRole("button", { name: "report.txt" })).toBeVisible();
  await page.getByLabel("New file name").fill("notes.txt");
  await page.getByText("Create file").click();
  await page.getByLabel("Contents of notes.txt").fill("first");
  await page.locator("input[type=file]").setInputFiles({
    name: "extra.csv",
    mimeType: "text/csv",
    buffer: Buffer.from("a,b\n1,2\n"),
  });
  await expect(page.getByLabel("Contents of extra.csv")).toHaveValue(
    "a,b\n1,2\n",
  );
  const got = page.waitForEvent("download");
  await page.getByText("Download file").click();
  expect((await got).suggestedFilename()).toBe("extra.csv");
  await page.goto(url + "#/progress");
  const file = page.waitForEvent("download");
  await page.getByText("Export progress").click();
  const path = await (await file).path();
  await page.getByText("Reset progress").click();
  expect((await read(page)).files).toBeNull();
  await page.locator("input[type=file]").setInputFiles(path!);
  await expect(page.getByText("Imported.")).toBeVisible();
  expect((await read(page)).files["notes.txt"].text).toBe("first");
  await page.goto(url + "#/file-lab");
  await page.getByText("Reset sample files").click();
  await expect(page.getByRole("button", { name: "notes.txt" })).toHaveCount(0);
  await page.goto(url + "#/exceptions");
  await expect(page.locator("main details")).toHaveCount(15);
  await page.getByRole("searchbox").fill("missing extension");
  await page.locator("summary", { hasText: "FileNotFoundError" }).click();
  await edit(page, "FileNotFoundError practice code", "print([])");
  await page.getByText("Check", { exact: true }).click();
  await expect(page.getByText("Correct.")).toBeVisible(python);
});
test("notebook index and downloads", async ({ page }) => {
  await page.goto(url + "#/supplement/notebooks");
  await expect(page.locator("main a[download]")).toHaveCount(117);
  const links = await page
    .locator("main a[download]")
    .evaluateAll((a) => a.map((x) => (x as HTMLAnchorElement).href));
  await Promise.all(
    links.map(async (href) => {
      const r = await page.request.get(href);
      expect(r.ok(), href).toBeTruthy();
      const text = await r.text();
      if (href.endsWith(".ipynb")) expect(JSON.parse(text).nbformat).toBe(4);
      else expect(text).toContain("Ahmed Salama");
    }),
  );
  await expect(
    page.locator('main a[href*="colab.research.google.com"]'),
  ).toHaveCount(78);
});

type Part = { kind: string; marks: number; output?: string; solution?: string };
for (const group of [0, 1, 2, 3])
  test(
    "structured questions accept model answers, group " + (group + 1),
    async ({ page }) => {
      const mine = structured.filter((_, i) => i % 4 === group);
      await page.goto(url + "#/exam-preparation/structured");
      await expect(page.locator("main .row")).toHaveCount(16);
      // Load the model answers as saved drafts, then mark them through the page.
      await page.evaluate(
        ([k, drafts]) =>
          localStorage.setItem(
            k as string,
            JSON.stringify({
              attempts: [],
              saved: [],
              drafts,
              runs: {},
              results: [],
              files: null,
            }),
          ),
        [
          key,
          Object.fromEntries(
            mine.flatMap((q) =>
              (q.parts as Part[]).map((p, i) => [
                q.id + "." + i,
                p.solution ?? p.output ?? "My explanation",
              ]),
            ),
          ),
        ] as const,
      );
      await page.reload();
      for (const q of mine) {
        await page.goto(url + "#/exam-preparation/structured/" + q.id);
        await expect(page.locator("main h1")).toHaveText(q.title);
        for (const [i, p] of (q.parts as Part[]).entries()) {
          const part = page.getByRole("region", {
            name: "Part " + "abcdef"[i],
            exact: true,
          });
          await part
            .getByRole("button", {
              name: p.kind === "written" ? "Compare with" : "Check part",
            })
            .click();
          await expect(part.getByRole("button", { name: "again" })).toBeVisible(
            python,
          );
          for (const box of await part.getByRole("checkbox").all())
            await box.check();
        }
        await expect(
          page.getByText(`Practice score: ${q.marks} of ${q.marks}`),
        ).toBeVisible();
        await page.getByText("Save this result").click();
        await expect(page.getByText("Result saved")).toBeVisible();
      }
      const state = await read(page);
      expect(
        state.attempts.map((a: { q: string; ok: number }) => [a.q, a.ok]),
      ).toEqual(mine.map((q) => [q.id, 1]));
    },
  );

test("data type, structure and go further lessons", async ({ page }) => {
  await page.goto(url + "#/supplement/E-1");
  await page.getByRole("button", { name: "[1, 2]" }).click();
  await expect(
    page.getByText("is of type list and counts as true"),
  ).toBeVisible(python);
  await expect(page.getByText("Not possible: TypeError").first()).toBeVisible();
  await page.getByLabel("Python value").fill("hello");
  await page.getByRole("button", { name: "Describe it" }).click();
  await expect(page.getByText("Text needs quotation marks.")).toBeVisible(
    python,
  );
  await page.goto(url + "#/supplement/G-1");
  for (let i = 0; i < 3; i++)
    await page.getByRole("button", { name: /^Add / }).click();
  await page.getByRole("button", { name: "Take from the top" }).click();
  await expect(page.getByText('stack.pop() gives "Lina"')).toBeVisible();
  await page.goto(url + "#/supplement/G-2");
  for (let i = 0; i < 3; i++)
    await page.getByRole("button", { name: /^Add / }).click();
  await page.getByRole("button", { name: "Serve the first" }).click();
  await expect(page.getByText('line.popleft() gives "Mona"')).toBeVisible();
  await page.goto(url + "#/supplement/G-3");
  await page.getByRole("button", { name: "Next check" }).click();
  await page.getByLabel("Number to find").fill("4");
  while (await page.getByRole("button", { name: "Next check" }).isEnabled())
    await page.getByRole("button", { name: "Next check" }).click();
  await expect(page.getByText("so 4 is not in the list")).toBeVisible();
  for (const [chapter, title] of [
    ["05", "Clear choices with match"],
    ["09", "Sorting your way with key"],
    ["15", "Dataclasses and friendlier objects"],
  ]) {
    await page.goto(url + "#/book/" + chapter + "-00");
    await page.locator("main").getByText(title, { exact: true }).click();
    await expect(page.locator("main h1")).toHaveText(title);
    await expect(
      page.getByRole("heading", { name: "In a nutshell" }),
    ).toBeVisible();
    await expect(page.locator('main .row a[href*="/practice/G"]')).toHaveCount(
      3,
    );
  }
});
const added = bank.practice.filter((q) =>
  /^[DQGT]/.test(q.id),
) as unknown as (Question & { output?: string })[];
for (const group of [0, 1, 2, 3])
  test(
    "new exercises accept their model answers, group " + (group + 1),
    async ({ page }) => {
      const mine = added.filter((_, i) => i % 4 === group);
      await page.goto(url + "#/practice");
      await page.evaluate(
        ([k, drafts]) =>
          localStorage.setItem(
            k as string,
            JSON.stringify({
              attempts: [],
              saved: [],
              drafts,
              runs: {},
              results: [],
              files: null,
            }),
          ),
        [
          key,
          Object.fromEntries(
            mine.map((q) => [
              q.id,
              q.kind === "mcq" ? String(q.right) : q.answer,
            ]),
          ),
        ] as const,
      );
      await page.reload();
      for (const q of mine) {
        await page.goto(url + "#/practice/" + q.id);
        await page
          .getByText(
            q.kind === "predict" ? "Submit prediction" : "Check answer",
          )
          .click();
        await expect(
          page.getByRole("status").getByText("Correct", { exact: true }),
          q.id,
        ).toBeVisible(python);
      }
      expect(
        (await read(page)).attempts.every((a: { ok: number }) => a.ok === 1),
      ).toBeTruthy();
    },
  );
test("toolkit lessons show commands for Windows first and remember a Mac", async ({
  page,
  context,
}) => {
  await context.grantPermissions(["clipboard-read", "clipboard-write"]);
  await page.goto(url + "#/supplement");
  await page.goto(url + "#/supplement/K-1");
  const box = page.locator(".command").first();
  await expect(box).toContainText("PS> python --version");
  await box.getByRole("button", { name: "Copy" }).click();
  expect(await page.evaluate(() => navigator.clipboard.readText())).toBe(
    "python --version",
  );
  await box.getByRole("button", { name: "Mac" }).click();
  await expect(page.locator(".command").nth(1)).toContainText("python3 -c");
  await page.goto(url + "#/supplement/K-6");
  await page.reload();
  await expect(page.locator(".command").first()).toContainText(
    "source .venv/bin/activate",
  );
  await page.goto(url + "#/supplement/K-3");
  await expect(
    page.getByRole("link", { name: "antigravity.google/download" }),
  ).toHaveAttribute("href", "https://antigravity.google/download");
  await expect(
    page.locator(".lesson li strong", { hasText: "Antigravity IDE" }),
  ).toBeVisible();
  await expect(page.locator(".lesson")).not.toContainText("**");
  await page.goto(url + "#/supplement/K-2");
  const pdf = await page
    .getByText("printable command sheet")
    .getAttribute("href");
  expect(
    (
      await (await page.request.get(new URL(pdf!, page.url()).href)).body()
    ).toString("ascii", 0, 4),
  ).toBe("%PDF");
});
test("the supplement guide leads through every module", async ({ page }) => {
  await page.goto(url + "#/supplement");
  await expect(page.locator(".guide li > strong")).toHaveText([
    "Start here",
    "With the course",
    "Before an exam",
    "After the course",
  ]);
  await expect(page.locator(".guide button")).toHaveCount(9);
  await expect(page.locator("main .row")).toHaveCount(lessons.lessons.length);
  await page
    .locator(".guide")
    .getByRole("button", { name: "Data structures" })
    .click();
  await expect(page.locator("#module-G")).toBeInViewport();
  await page
    .getByRole("link", { name: "Start: Installing Python properly" })
    .click();
  await expect(page.locator("main h1")).toHaveText(
    "Installing Python properly",
  );
  await page.getByText("Mark complete").click();
  await page.goto(url + "#/supplement");
  await expect(
    page.getByRole("link", { name: "Continue: The command line" }),
  ).toBeVisible();
  await expect(page.getByText("1 of 10 lessons completed")).toBeVisible();
});

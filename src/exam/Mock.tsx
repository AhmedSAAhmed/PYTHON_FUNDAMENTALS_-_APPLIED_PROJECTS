import { useEffect, useRef, useState } from "react";
import { Link } from "react-router-dom";
import { Code, Source } from "./Code";
import raw from "./mocks.json";
import type { Question } from "./data";
import { python, tidy, type Grade } from "./python";
import {
  categories,
  emptyAnswer,
  gradeJob,
  Solution,
  Statement,
} from "./Question";
import { get, put, useExam, type Mark, type MockRun } from "./store";
import syllabus from "./syllabus.json";

type Exam = {
  id: number;
  title: string;
  minutes: number;
  marks: number;
  sections: {
    title: string;
    kind: string;
    marks: number;
    questions: Question[];
  }[];
};
export const mocks = raw as unknown as Exam[];
const all = (e: Exam) => e.sections.flatMap((s) => s.questions);
const saveRun = (id: number, run: MockRun) =>
  put({ runs: { ...get().runs, [id]: run } });
const half = (n: number) => Math.round(n * 2) / 2;
const own = (run: MockRun, q: Question) => run.answers[q.id] ?? emptyAnswer(q);
/** A question counts as answered once the student changes it. */
export const answered = (run: MockRun, q: Question) =>
  q.kind === "identify"
    ? !!(
        run.answers[q.id + ".line"] ||
        run.answers[q.id + ".type"] ||
        own(run, q) !== q.code
      )
    : own(run, q).trim() !== "" && own(run, q) !== emptyAnswer(q);

async function gradeAll(jobs: object[], tell: (s: string) => void) {
  tell("Marking " + jobs.length + " programs");
  try {
    return await python("grade", { jobs }).done;
  } catch {
    // One stuck program must not lose the marks for the others.
    const out: Grade[] = [];
    for (const [i, job] of jobs.entries()) {
      tell(`Marking program ${i + 1} of ${jobs.length}`);
      try {
        out.push((await python("grade", { jobs: [job] }).done)[0]);
      } catch (e) {
        out.push({
          passed: 0,
          total: 1,
          cases: [
            {
              label: "Program",
              ok: false,
              expected: "",
              got: "",
              error: {
                type: "Limit",
                message: (e as Error).message,
                line: null,
              },
            },
          ],
        });
      }
    }
    return out;
  }
}
async function markExam(e: Exam, run: MockRun, tell: (s: string) => void) {
  const marks: Record<string, Mark> = {},
    waiting: Question[] = [];
  for (const q of all(e)) {
    if (!answered(run, q)) marks[q.id] = { marks: 0, note: "Not answered" };
    else if (q.kind === "mcq" || q.kind === "predict") {
      const ok =
        q.kind === "mcq"
          ? +own(run, q) === q.right
          : tidy(own(run, q)) === tidy(q.output!);
      marks[q.id] = {
        marks: ok ? q.marks : 0,
        note: ok ? "Correct" : "Incorrect",
      };
    } else waiting.push(q);
  }
  const grades = waiting.length
    ? await gradeAll(
        waiting.map((q) => gradeJob(q, own(run, q))),
        tell,
      )
    : [];
  waiting.forEach((q, i) => {
    const g = grades[i];
    if (q.kind === "identify") {
      const parts = [
        +run.answers[q.id + ".line"] === q.line,
        run.answers[q.id + ".type"] === q.category,
        g.passed === g.total,
      ];
      marks[q.id] = {
        marks: half((q.marks * parts.filter(Boolean).length) / 3),
        note: ["Line", "Category", "Repair"]
          .map((n, j) => n + (parts[j] ? " correct" : " incorrect"))
          .join(". "),
      };
    } else
      marks[q.id] = {
        marks: half((q.marks * g.passed) / g.total),
        note:
          q.kind === "write"
            ? `${g.passed} of ${g.total} tests passed`
            : g.passed
              ? "Correct output"
              : "Output does not match",
      };
  });
  return marks;
}
const busy = new Set<number>();
async function finish(e: Exam, auto: boolean, tell: (s: string) => void) {
  if (busy.has(e.id)) return;
  busy.add(e.id);
  try {
    let run = get().runs[e.id];
    if (!run || run.marks) return;
    if (!run.submitted) {
      run = { ...run, submitted: Math.min(Date.now(), run.deadline), auto };
      saveRun(e.id, run);
    }
    const marks = await markExam(e, run, tell),
      at = Date.now(),
      list = all(e);
    const seconds = Math.round(
      (run.submitted! - run.started) / 1000 / list.length,
    );
    saveRun(e.id, { ...run, marks });
    put({
      results: [
        ...get().results,
        {
          exam: e.id,
          score: list.reduce((s, q) => s + marks[q.id].marks, 0),
          total: e.marks,
          at,
        },
      ],
      attempts: [
        ...get().attempts,
        ...list
          .filter((q) => answered(run, q))
          .map((q) => ({
            q: q.id,
            r: q.req,
            k: "mock",
            ok: marks[q.id].marks / q.marks,
            s: seconds,
            t: at,
          })),
      ],
    });
  } finally {
    busy.delete(e.id);
  }
}
function Timer({ deadline, end }: { deadline: number; end: () => void }) {
  const [now, tick] = useState(Date.now());
  useEffect(() => {
    const t = setInterval(() => tick(Date.now()), 500);
    return () => clearInterval(t);
  }, []);
  const left = Math.max(0, Math.ceil((deadline - now) / 1000));
  useEffect(() => {
    if (!left) end();
  }, [left]);
  return (
    <strong role="timer" className={left < 300 ? "urgent" : ""}>
      {[Math.floor(left / 3600), Math.floor(left / 60) % 60, left % 60]
        .map((n) => String(n).padStart(2, "0"))
        .join(":")}
    </strong>
  );
}
function Field({
  q,
  run,
  set,
}: {
  q: Question;
  run: MockRun;
  set: (k: string, v: string) => void;
}) {
  const value = own(run, q);
  if (q.kind === "mcq")
    return (
      <fieldset>
        <legend className="sr">Choose one answer</legend>
        {q.options!.map((o, i) => (
          <label key={o} className="option">
            <input
              type="radio"
              name={q.id}
              checked={value === String(i)}
              onChange={() => set(q.id, String(i))}
            />{" "}
            {"ABCD"[i]}. <code>{o}</code>
          </label>
        ))}
      </fieldset>
    );
  return (
    <>
      {q.kind === "identify" && (
        <div className="flex">
          <label>
            Faulty line{" "}
            <select
              value={run.answers[q.id + ".line"] || ""}
              onChange={(e) => set(q.id + ".line", e.target.value)}
            >
              <option value="">Choose</option>
              {q.code.split("\n").map((_, n) => (
                <option key={n}>{n + 1}</option>
              ))}
            </select>
          </label>
          <label>
            Kind of error{" "}
            <select
              value={run.answers[q.id + ".type"] || ""}
              onChange={(e) => set(q.id + ".type", e.target.value)}
            >
              <option value="">Choose</option>
              {categories.map((c) => (
                <option key={c}>{c}</option>
              ))}
            </select>
          </label>
        </div>
      )}
      {q.kind === "predict" || q.kind === "complete" ? (
        <label>
          {q.kind === "predict" ? "Output" : "Replacement for the blank"}
          <textarea
            className="mono"
            rows={q.kind === "predict" ? 5 : 2}
            spellCheck={false}
            value={value}
            onChange={(e) => set(q.id, e.target.value)}
          />
        </label>
      ) : (
        <Code
          value={value}
          onChange={(v) => set(q.id, v)}
          label="Your answer"
        />
      )}
      {(q.kind === "identify" || q.kind === "fix") && (
        <label>
          Explain the cause. This part is marked by hand.
          <textarea
            value={run.answers[q.id + ".note"] || ""}
            onChange={(e) => set(q.id + ".note", e.target.value)}
          />
        </label>
      )}
    </>
  );
}
function Paper({ e, answers }: { e: Exam; answers: boolean }) {
  return (
    <div className="paper">
      <div className="flex no-print">
        <button className="primary" onClick={() => window.print()}>
          Print or save as PDF
        </button>
        <Link to={"/exam-preparation/mock/" + e.id}>Back to the mock exam</Link>
      </div>
      <h1>
        Mock examination {e.id}
        {answers && ": answer key"}
      </h1>
      <p>
        Ahmed Salama | {e.title} | {e.minutes} minutes | {e.marks} marks
      </p>
      <p>
        Original practice paper. This is not an official university paper.
        {!answers &&
          " Answer every question. Write code clearly and show the indentation."}
      </p>
      {!answers && <p>Name: ____________________ Date: ____________</p>}
      {e.sections.map((s) => (
        <section key={s.title}>
          <h2>
            {s.title} ({s.questions.reduce((n, q) => n + q.marks, 0)} marks)
          </h2>
          {s.questions.map((q) => (
            <div key={q.id} className="paper-question">
              <h3>
                {all(e).indexOf(q) + 1}. {q.title} ({q.marks})
              </h3>
              {answers ? (
                <Solution q={q} />
              ) : (
                <>
                  <Statement q={q} />
                  {q.kind === "mcq" ? (
                    <ol type="A">
                      {q.options!.map((o) => (
                        <li key={o}>
                          <code>{o}</code>
                        </li>
                      ))}
                    </ol>
                  ) : (
                    <div className={"lines " + q.kind}>
                      {q.kind === "identify" &&
                        "Line: ______ Kind of error: __________________"}
                    </div>
                  )}
                </>
              )}
            </div>
          ))}
        </section>
      ))}
    </div>
  );
}
function Results({ e, run }: { e: Exam; run: MockRun }) {
  const marks = run.marks!,
    list = all(e),
    total = list.reduce((s, q) => s + marks[q.id].marks, 0);
  const topics = syllabus
    .map((t) => {
      const mine = list.filter((q) => q.req === t.id);
      return {
        t,
        got: mine.reduce((s, q) => s + marks[q.id].marks, 0),
        of: mine.reduce((s, q) => s + q.marks, 0),
      };
    })
    .filter((x) => x.of)
    .sort((a, b) => a.got / a.of - b.got / b.of);
  return (
    <>
      <h2 role="status">
        Practice score: {total} of {e.marks} (
        {Math.round((100 * total) / e.marks)}%)
      </h2>
      <p>
        {run.auto
          ? "Submitted automatically when the time expired. "
          : "Submitted by you. "}
        This score comes from automatic checks. It is not an official grade.
      </p>
      <h3>Sections</h3>
      <table>
        <thead>
          <tr>
            <th>Section</th>
            <th>Marks</th>
          </tr>
        </thead>
        <tbody>
          {e.sections.map((s) => (
            <tr key={s.title}>
              <td>{s.title}</td>
              <td>
                {s.questions.reduce((n, q) => n + marks[q.id].marks, 0)} of{" "}
                {s.questions.reduce((n, q) => n + q.marks, 0)}
              </td>
            </tr>
          ))}
        </tbody>
      </table>
      <h3>Topics, weakest first</h3>
      <table>
        <thead>
          <tr>
            <th>Topic</th>
            <th>Marks</th>
          </tr>
        </thead>
        <tbody>
          {topics.map(({ t, got, of }) => (
            <tr key={t.id}>
              <td>
                <Link to={t.lesson}>{t.name}</Link>
              </td>
              <td>
                {got} of {of}
              </td>
            </tr>
          ))}
        </tbody>
      </table>
      <h3>Marking by hand</h3>
      <p>
        Automatic checks cannot judge a written explanation or a good plan with
        a small slip. For each written cause, compare it with the model
        explanation. It is satisfactory when it names the faulty instruction and
        says what value it produced. For code that failed every test, use the
        marking criteria under the question to award partial marks. Keep those
        marks separate from the practice score.
      </p>
      <h2>Model answers</h2>
      {list.map((q, i) => (
        <details key={q.id}>
          <summary>
            {i + 1}. {q.title}: {marks[q.id].marks} of {q.marks}.{" "}
            {marks[q.id].note}
          </summary>
          <Statement q={q} />
          <h4>Your answer</h4>
          {q.kind === "mcq" ? (
            <p>
              <code>{q.options![+own(run, q)] || "None"}</code>
            </p>
          ) : (
            <Source code={own(run, q) || "None"} />
          )}
          {run.answers[q.id + ".note"] && (
            <p>Your explanation: {run.answers[q.id + ".note"]}</p>
          )}
          <Solution q={q} />
        </details>
      ))}
    </>
  );
}
export function MockExam({ id, view }: { id: string; view?: string }) {
  const e = mocks.find((m) => String(m.id) === id),
    { runs, results } = useExam();
  const [at, go] = useState(0),
    [review, setReview] = useState(false),
    [state, tell] = useState("");
  const heading = useRef<HTMLHeadingElement>(null);
  const run = e && runs[e.id];
  const pending = !!run?.submitted && !run.marks;
  useEffect(() => {
    // Continue marking if the page was refreshed after submission.
    if (e && pending) finish(e, !!run!.auto, tell);
  }, [pending]);
  useEffect(
    () => heading.current?.focus({ preventScroll: true }),
    [at, review],
  );
  if (!e) return <Link to="/exam-preparation/mocks">Choose a mock exam</Link>;
  if (view === "paper" || view === "key")
    return <Paper e={e} answers={view === "key"} />;
  const list = all(e),
    start = () => {
      const started = Date.now();
      go(0);
      setReview(false);
      saveRun(e.id, {
        started,
        deadline: started + e.minutes * 60000,
        answers: {},
        flags: [],
      });
    };
  const links = (
    <p>
      <Link to={`/exam-preparation/mock/${id}/paper`}>Printable paper</Link> /{" "}
      <Link to={`/exam-preparation/mock/${id}/key`}>Printable answer key</Link>
    </p>
  );
  if (!run)
    return (
      <>
        <h1>
          Mock {e.id}: {e.title}
        </h1>
        <p>
          {e.minutes} minutes / {e.marks} marks / {list.length} questions
        </p>
        <h2>Instructions</h2>
        <ul>
          <li>The clock starts when you press Start and cannot be paused.</li>
          <li>
            Answers are saved in this browser as you work. You may refresh or
            return later, but the deadline does not move.
          </li>
          <li>
            Hints and the ability to run code are switched off, as in a written
            exam.
          </li>
          <li>Flag a question to return to it before you submit.</li>
          <li>The paper is submitted for you when the time expires.</li>
          <li>
            This is an original practice paper. It is not an official university
            paper.
          </li>
        </ul>
        <table>
          <thead>
            <tr>
              <th>Section</th>
              <th>Questions</th>
              <th>Marks</th>
            </tr>
          </thead>
          <tbody>
            {e.sections.map((s) => (
              <tr key={s.title}>
                <td>{s.title}</td>
                <td>{s.questions.length}</td>
                <td>{s.questions.length * s.marks}</td>
              </tr>
            ))}
          </tbody>
        </table>
        <button className="primary" onClick={start}>
          Start the {e.minutes} minute exam
        </button>
        {links}
      </>
    );
  if (run.submitted)
    return (
      <>
        <h1>
          Mock {e.id}: {e.title}
        </h1>
        {run.marks ? (
          <>
            <Results e={e} run={run} />
            <p>
              Completed attempts:{" "}
              {results.filter((r) => r.exam === e.id).length}
            </p>
            <button
              onClick={() =>
                confirm("Clear these answers and start the exam again?") &&
                start()
              }
            >
              Take this exam again
            </button>
            {links}
          </>
        ) : (
          <p role="status">{state || "Marking your answers"}…</p>
        )}
      </>
    );
  const q = list[at],
    set = (k: string, v: string) => {
      const live = get().runs[e.id];
      if (!live || live.submitted || Date.now() >= live.deadline) return;
      saveRun(e.id, { ...live, answers: { ...live.answers, [k]: v } });
    };
  const count = list.filter((x) => answered(run, x)).length,
    missing = list.filter((x) => !answered(run, x)),
    flagged = run.flags.includes(q.id);
  const jump = (x: Question) => {
    go(list.indexOf(x));
    setReview(false);
  };
  const numbers = (items: Question[]) => (
    <div className="numbers">
      {items.map((x) => (
        <button
          key={x.id}
          aria-current={x === q && !review ? "step" : undefined}
          className={
            (answered(run, x) ? "answered " : "") +
            (run.flags.includes(x.id) ? "flagged" : "")
          }
          aria-label={
            "Question " +
            (list.indexOf(x) + 1) +
            (answered(run, x) ? ", answered" : ", not answered") +
            (run.flags.includes(x.id) ? ", flagged" : "")
          }
          onClick={() => jump(x)}
        >
          {list.indexOf(x) + 1}
        </button>
      ))}
    </div>
  );
  return (
    <div className="exam">
      <div className="exam-bar">
        <span>Mock {e.id}</span>
        <label>
          {count} of {list.length} answered{" "}
          <progress max={list.length} value={count} />
        </label>
        <Timer deadline={run.deadline} end={() => finish(e, true, tell)} />
      </div>
      {numbers(list)}
      {review ? (
        <>
          <h1 ref={heading} tabIndex={-1}>
            Before you submit
          </h1>
          <h2>Not answered: {missing.length}</h2>
          {missing.length ? (
            numbers(missing)
          ) : (
            <p>Every question is answered.</p>
          )}
          <h2>Flagged for review: {run.flags.length}</h2>
          {run.flags.length > 0 &&
            numbers(list.filter((x) => run.flags.includes(x.id)))}
          <p>You cannot change your answers after submitting.</p>
          <div className="flex">
            <button onClick={() => setReview(false)}>Return to the exam</button>
            <button className="primary" onClick={() => finish(e, false, tell)}>
              Submit the exam
            </button>
          </div>
        </>
      ) : (
        <>
          <h1 ref={heading} tabIndex={-1}>
            {at + 1}. {q.title}
          </h1>
          <p>
            {q.group} / {q.marks} {q.marks === 1 ? "mark" : "marks"}
          </p>
          <Statement q={q} />
          <Field key={q.id} q={q} run={run} set={set} />
          <div className="flex">
            <button disabled={!at} onClick={() => go(at - 1)}>
              Previous
            </button>
            <button
              aria-pressed={flagged}
              onClick={() =>
                saveRun(e.id, {
                  ...run,
                  flags: flagged
                    ? run.flags.filter((f) => f !== q.id)
                    : [...run.flags, q.id],
                })
              }
            >
              {flagged ? "Remove flag" : "Flag for review"}
            </button>
            {at < list.length - 1 && (
              <button onClick={() => go(at + 1)}>Next</button>
            )}
            <button className="primary" onClick={() => setReview(true)}>
              Review and submit
            </button>
          </div>
        </>
      )}
    </div>
  );
}

import { useRef, useState, type ReactNode } from "react";
import { Link } from "react-router-dom";
import { Code, Source, Text } from "./Code";
import { bank, kindName, practice, type Question } from "./data";
import { describe, tidy, type Grade } from "./python";
import { get, put, useExam } from "./store";
import { useJob } from "./Tools";

export const categories = ["Syntax error", "Runtime error", "Logical error"];
/** Show expected and actual text line by line, marking the differences. */
export function Difference({
  expected,
  given,
}: {
  expected: string;
  given: string;
}) {
  const a = tidy(expected).split("\n"),
    b = given ? tidy(given).split("\n") : [];
  return (
    <div className="scroll" tabIndex={0} aria-label="Output comparison">
      <table>
        <thead>
          <tr>
            <th>Line</th>
            <th>Your answer</th>
            <th>Actual output</th>
            <th>Result</th>
          </tr>
        </thead>
        <tbody>
          {Array.from({ length: Math.max(a.length, b.length) }, (_, i) => (
            <tr key={i} className={a[i] === b[i] ? "" : "different"}>
              <td>{i + 1}</td>
              <td>
                <code>{b[i] ?? "missing"}</code>
              </td>
              <td>
                <code>{a[i] ?? "no such line"}</code>
              </td>
              <td>{a[i] === b[i] ? "Match" : "Different"}</td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}
export function Cases({ grade }: { grade: Grade }) {
  return (
    <div className="scroll" tabIndex={0} aria-label="Test results">
      <table>
        <thead>
          <tr>
            <th>Test</th>
            <th>Expected</th>
            <th>Your result</th>
            <th>Status</th>
          </tr>
        </thead>
        <tbody>
          {grade.cases.map((c, i) => (
            <tr key={i} className={c.ok ? "" : "different"}>
              <td>
                <code>{c.label}</code>
              </td>
              <td>
                <code>{c.expected}</code>
              </td>
              <td>
                <code>{c.error ? describe(c.error) : c.got}</code>
              </td>
              <td>{c.ok ? "Passed" : "Not yet"}</td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}
export function Solution({ q }: { q: Question }) {
  return (
    <div className="solution">
      <h3>Explained solution</h3>
      {q.kind === "mcq" ? (
        <p>
          <strong>Answer: </strong>
          <code>{q.answer}</code>
        </p>
      ) : q.kind === "predict" ? (
        <pre>{q.output}</pre>
      ) : (
        <>
          {q.line && (
            <p>
              <strong>
                Line {q.line}. {q.category}.
              </strong>{" "}
              {q.seen}
            </p>
          )}
          {q.kind === "complete" && (
            <p>
              Missing part: <code>{q.answer}</code>
            </p>
          )}
          <Source code={q.kind === "complete" ? q.full! : q.answer} />
          {q.kind !== "write" && <pre>{q.output}</pre>}
        </>
      )}
      <p>{q.why}</p>
      {q.steps.length > 0 && (
        <>
          <h4>Step by step</h4>
          <ol>
            {q.steps.map((s, i) => (
              <li key={i}>{s}</li>
            ))}
          </ol>
        </>
      )}
      {q.alternative && (
        <>
          <h4>Another approach</h4>
          <Source code={q.alternative} />
        </>
      )}
      <h4>Common mistake</h4>
      <p>{q.mistake}</p>
      <h4>Marking criteria</h4>
      <ul>
        {q.marking.map((m) => (
          <li key={m}>{m}</li>
        ))}
      </ul>
      <p>
        <Link to={q.lesson}>Review {q.subtopic.toLowerCase()}</Link>
        {q.id[0] !== "M" && (
          <>
            {" "}
            / <Link to={"/tracer?q=" + q.id}>Step through in the tracer</Link>
          </>
        )}
      </p>
    </div>
  );
}
export function Statement({ q }: { q: Question }) {
  return (
    <>
      <p className="prompt">
        <Text>{q.prompt}</Text>
      </p>
      {q.kind === "write" ? (
        <>
          <p>
            Signature: <code>{q.signature}</code>. {q.needs}
          </p>
          <table>
            <thead>
              <tr>
                <th>Sample call</th>
                <th>Returns</th>
              </tr>
            </thead>
            <tbody>
              {q.tests!.slice(0, q.samples).map((t) => (
                <tr key={t.call}>
                  <td>
                    <code>{t.call}</code>
                  </td>
                  <td>
                    <code>{t.expected}</code>
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
          {q.tests!.length > q.samples! && (
            <p>
              {q.tests!.length - q.samples!} further verification tests cover
              the other rules and boundary cases.
            </p>
          )}
        </>
      ) : (
        <>
          {q.code && <Source code={q.code} numbers />}
          {q.output && q.kind !== "predict" && (
            <p>
              Expected output: <code>{q.output}</code>
            </p>
          )}
        </>
      )}
    </>
  );
}
export const emptyAnswer = (q: Question) =>
  q.kind === "write"
    ? q.starter!
    : q.kind === "fix" || q.kind === "identify"
      ? q.code
      : "";
export const gradeJob = (q: Question, code: string) =>
  q.kind === "write"
    ? { source: code, tests: q.tests }
    : {
        source:
          q.kind === "complete" ? q.template!.split("@").join(code) : code,
        expected: q.output,
      };

/** One question in practice mode, with hints and an explanation after submission. */
export function Practice({
  q,
  list,
  base,
}: {
  q: Question;
  list: Question[];
  base: string;
}) {
  const { saved } = useExam(),
    begun = useRef(Date.now());
  const [answer, write] = useState(get().drafts[q.id] ?? emptyAnswer(q)),
    [line, setLine] = useState(""),
    [type, setType] = useState(""),
    [cause, explain] = useState(""),
    [hints, hint] = useState(0),
    [result, show] = useState<{ ok: number; body: ReactNode } | null>(null);
  const job = useJob(),
    i = list.indexOf(q);
  const change = (v: string) => {
    write(v);
    put({ drafts: { ...get().drafts, [q.id]: v } });
  };
  function finish(ok: number, body: ReactNode) {
    show({ ok, body });
    put({
      attempts: [
        ...get().attempts,
        {
          q: q.id,
          r: q.req,
          k: kindName(q),
          ok,
          s: Math.min(3600, Math.round((Date.now() - begun.current) / 1000)),
          t: Date.now(),
        },
      ],
    });
  }
  async function submit() {
    if (q.kind === "mcq") {
      const ok = +answer === q.right;
      finish(
        ok ? 1 : 0,
        <p>
          You chose <code>{q.options![+answer]}</code>.
        </p>,
      );
      return;
    }
    if (q.kind === "predict") {
      finish(
        tidy(answer) === tidy(q.output!) ? 1 : 0,
        <Difference expected={q.output!} given={answer} />,
      );
      return;
    }
    const got = await job.run("grade", { jobs: [gradeJob(q, answer)] });
    if (!got) return;
    const [g] = got;
    if (q.kind === "identify") {
      const right = [
        +line === q.line,
        type === q.category,
        g.passed === g.total,
      ];
      finish(
        right.filter(Boolean).length / 3,
        <>
          <ul>
            <li>Line: {right[0] ? "correct" : "it is line " + q.line}.</li>
            <li>
              Category:{" "}
              {right[1] ? "correct" : "it is a " + q.category!.toLowerCase()}.
            </li>
            <li>
              Repair: {right[2] ? "the output is correct" : "not correct yet"}.
            </li>
          </ul>
          <Cases grade={g} />
          {cause && (
            <p>
              Compare your cause with the explanation below. Written
              explanations are not marked automatically.
            </p>
          )}
        </>,
      );
      return;
    }
    finish(g.passed / g.total, <Cases grade={g} />);
  }
  const retry = () => {
    show(null);
    begun.current = Date.now();
  };
  const isSaved = saved.includes(q.id);
  return (
    <article className="question">
      <h1>{q.title}</h1>
      <p>
        {q.id} / {q.group} / {q.difficulty} / {q.marks} marks / about{" "}
        {q.minutes} minutes / <Link to={q.lesson}>{q.subtopic}</Link>
      </p>
      <p>
        <strong>Objective. </strong>
        {q.objective}
      </p>
      <Statement q={q} />
      {q.kind === "predict" && (
        <label>
          Your predicted output
          <textarea
            rows={5}
            className="mono"
            value={answer}
            disabled={!!result}
            onChange={(e) => change(e.target.value)}
          />
        </label>
      )}
      {q.kind === "mcq" && (
        <fieldset disabled={!!result}>
          <legend className="sr">Choose one answer</legend>
          {q.options!.map((o, n) => (
            <label key={o} className="option">
              <input
                type="radio"
                name={q.id}
                checked={answer === String(n)}
                onChange={() => change(String(n))}
              />{" "}
              {"ABCD"[n]}. {o}
            </label>
          ))}
        </fieldset>
      )}
      {q.kind === "identify" && (
        <div className="flex">
          <label>
            Faulty line{" "}
            <select value={line} onChange={(e) => setLine(e.target.value)}>
              <option value="">Choose</option>
              {q.code.split("\n").map((_, n) => (
                <option key={n}>{n + 1}</option>
              ))}
            </select>
          </label>
          <label>
            Kind of error{" "}
            <select value={type} onChange={(e) => setType(e.target.value)}>
              <option value="">Choose</option>
              {categories.map((c) => (
                <option key={c}>{c}</option>
              ))}
            </select>
          </label>
          <label className="wide">
            Cause, in your own words
            <textarea value={cause} onChange={(e) => explain(e.target.value)} />
          </label>
        </div>
      )}
      {q.kind === "complete" && (
        <>
          <label>
            Replacement for the blank
            <textarea
              className="mono"
              rows={2}
              spellCheck={false}
              value={answer}
              onChange={(e) => change(e.target.value)}
            />
          </label>
          <p>Any code that behaves correctly is accepted.</p>
        </>
      )}
      {["write", "fix", "identify"].includes(q.kind) && (
        <>
          <Code value={answer} onChange={change} label="Your answer" />
          <button onClick={() => change(emptyAnswer(q))}>
            Reset to the starting code
          </button>
        </>
      )}
      {!result && (
        <>
          {[
            ...(q.hints || [
              q.kind === "predict"
                ? "Write down the value of each variable after every line."
                : q.kind === "write"
                  ? "Work through the first sample by hand before you write code."
                  : "Read the program from the first line and stop at the first value that surprises you.",
              "Review the rule for " + q.subtopic.toLowerCase() + ".",
              ...(q.kind === "predict"
                ? []
                : [q.why.split(". ")[0].replace(/\.$/, "") + "."]),
            ]),
          ]
            .slice(0, hints)
            .map((h, n) => (
              <p key={n} className="hint">
                Hint {n + 1}. {h}
              </p>
            ))}
          <div className="flex">
            <button
              className="primary"
              disabled={
                !answer.trim() ||
                (q.kind === "identify" && (!line || !type)) ||
                job.busy
              }
              onClick={submit}
            >
              {job.busy
                ? "Checking…"
                : q.kind === "predict"
                  ? "Submit prediction"
                  : "Check answer"}
            </button>
            {job.busy && <button onClick={job.stop}>Stop</button>}
            <button
              disabled={hints >= (q.kind === "predict" ? 2 : 3)}
              onClick={() => hint(hints + 1)}
            >
              Show a hint
            </button>
            <button
              disabled={job.busy}
              onClick={() =>
                finish(0, <p>Recorded as not answered. Try it again later.</p>)
              }
            >
              Show solution
            </button>
          </div>
        </>
      )}
      {job.problem && <p role="alert">{job.problem}</p>}
      {result && (
        <div>
          <h2 role="status">
            {result.ok === 1
              ? "Correct"
              : result.ok
                ? "Partly correct"
                : "Not correct yet"}
          </h2>
          {result.body}
          <button onClick={retry}>Try again</button>
          <Solution q={q} />
        </div>
      )}
      <div className="flex">
        <button
          aria-pressed={isSaved}
          onClick={() =>
            put({
              saved: isSaved
                ? saved.filter((x) => x !== q.id)
                : [...saved, q.id],
            })
          }
        >
          {isSaved ? "Remove from saved" : "Save for later"}
        </button>
      </div>
      <div className="row">
        {i > 0 && <Link to={base + list[i - 1].id}>Previous question</Link>}
        <span>
          {i + 1} of {list.length}
        </span>
        {list[i + 1] && <Link to={base + list[i + 1].id}>Next question</Link>}
      </div>
    </article>
  );
}
/** Filterable list of questions with the student's latest result. */
export function QuestionList({
  list,
  base,
}: {
  list: Question[];
  base: string;
}) {
  const { attempts } = useExam(),
    [level, filter] = useState("");
  const latest = new Map(attempts.map((a) => [a.q, a.ok]));
  const shown = list.filter((q) => !level || q.difficulty === level);
  return (
    <>
      <label>
        Difficulty{" "}
        <select value={level} onChange={(e) => filter(e.target.value)}>
          <option value="">All</option>
          {["Foundational", "Intermediate", "Challenging"].map((d) => (
            <option key={d}>{d}</option>
          ))}
        </select>
      </label>
      <p>
        {shown.length} questions, {shown.filter((q) => latest.has(q.id)).length}{" "}
        attempted
      </p>
      {shown.map((q) => (
        <div className="row" key={q.id}>
          <Link to={base + q.id}>
            {q.id} / {q.title}
          </Link>
          <small>
            {q.subtopic} / {q.difficulty}
            {latest.has(q.id) &&
              (latest.get(q.id) === 1 ? " / Correct" : " / Try again")}
          </small>
        </div>
      ))}
    </>
  );
}
export { bank, practice };

import { useRef, useState } from "react";
import { Link } from "react-router-dom";
import { Code, Source, Text } from "./Code";
import { tidy, type Grade } from "./python";
import { Cases, Difference } from "./Question";
import { get, put, useExam } from "./store";
import raw from "./structured.json";
import { useJob } from "./Tools";

type Part = {
  kind: string;
  marks: number;
  level: string;
  prompt: string;
  why: string;
  output?: string;
  rubric?: { text: string; marks: number }[];
  starter?: string;
  solution?: string;
  before?: string;
  driver?: string;
  tests?: { call: string; expected: string }[];
};
type Question = Omit<(typeof raw)[number], "parts"> & { parts: Part[] };
const questions = raw as unknown as Question[];
const half = (n: number) => Math.round(n * 2) / 2;

function PartView({
  id,
  letter,
  p,
  scored,
}: {
  id: string;
  letter: string;
  p: Part;
  scored: (n: number | null) => void;
}) {
  const [answer, write] = useState(get().drafts[id] ?? p.starter ?? ""),
    [shown, show] = useState(false),
    [grade, setGrade] = useState<Grade | null>(null),
    [points, tick] = useState<number[]>([]);
  const job = useJob();
  const change = (v: string) => {
    write(v);
    put({ drafts: { ...get().drafts, [id]: v } });
  };
  async function check() {
    if (p.kind === "print")
      scored(tidy(answer) === tidy(p.output!) ? p.marks : 0);
    if (p.kind === "written") scored(0);
    if (p.kind === "code") {
      const got = await job.run("grade", {
        jobs: [
          {
            source: [p.before, answer, p.driver].filter(Boolean).join("\n\n"),
            tests: p.tests,
          },
        ],
      });
      if (!got) return;
      setGrade(got[0]);
      scored(half((p.marks * got[0].passed) / got[0].total));
    }
    show(true);
  }
  return (
    <section className="tight" aria-label={"Part " + letter}>
      <h2>
        ({letter}) {p.level}
      </h2>
      <p className="prompt">
        <Text>{p.prompt}</Text>{" "}
        <small>
          {p.marks} {p.marks === 1 ? "mark" : "marks"}
        </small>
      </p>
      {p.kind === "code" ? (
        <>
          <Code
            value={answer}
            onChange={change}
            label={"Answer to part " + letter}
          />
          {!shown && (
            <p>
              Example: <code>{p.tests![0].call}</code> gives{" "}
              <code>{p.tests![0].expected}</code>.
            </p>
          )}
        </>
      ) : (
        <label>
          Answer to part {letter}
          <textarea
            rows={5}
            className={p.kind === "print" ? "mono" : ""}
            value={answer}
            disabled={shown}
            onChange={(e) => change(e.target.value)}
          />
        </label>
      )}
      {!shown ? (
        <div className="flex">
          <button
            disabled={job.busy || !answer.trim() || answer === p.starter}
            onClick={check}
          >
            {job.busy
              ? "Checking…"
              : p.kind === "written"
                ? "Compare with the model answer"
                : "Check part " + letter}
          </button>
          {job.busy && <button onClick={job.stop}>Stop</button>}
          <button
            disabled={job.busy}
            onClick={() => {
              scored(0);
              show(true);
            }}
          >
            Show the answer
          </button>
        </div>
      ) : (
        <div className="solution">
          {p.kind === "print" && (
            <Difference expected={p.output!} given={answer} />
          )}
          {grade && <Cases grade={grade} />}
          {p.kind === "code" && (
            <>
              <h3>Model answer</h3>
              <Source code={p.solution!} />
            </>
          )}
          <p>{p.why}</p>
          {p.rubric && (
            <fieldset>
              <legend>
                Mark your own answer. Tick each point it clearly makes.
              </legend>
              {p.rubric.map((r, i) => (
                <label key={r.text} className="option">
                  <input
                    type="checkbox"
                    checked={points.includes(i)}
                    onChange={() => {
                      const next = points.includes(i)
                        ? points.filter((x) => x !== i)
                        : [...points, i];
                      tick(next);
                      scored(next.reduce((s, x) => s + p.rubric![x].marks, 0));
                    }}
                  />{" "}
                  <span>
                    <Text>{r.text}</Text> ({r.marks})
                  </span>
                </label>
              ))}
            </fieldset>
          )}
          <button
            onClick={() => {
              show(false);
              setGrade(null);
              tick([]);
              scored(null);
            }}
          >
            Try part {letter} again
          </button>
        </div>
      )}
      {job.problem && <p role="alert">{job.problem}</p>}
    </section>
  );
}
function Paper({ q }: { q: Question }) {
  const [marks, set] = useState<(number | null)[]>(q.parts.map(() => null)),
    [saved, save] = useState(false),
    begun = useRef(Date.now());
  const done = marks.every((m) => m !== null),
    total = marks.reduce<number>((s, m) => s + (m || 0), 0),
    i = questions.indexOf(q);
  return (
    <article className="question">
      <h1>{q.title}</h1>
      <p>
        {q.id} / {q.marks} marks / about {q.minutes} minutes /{" "}
        <Link to={q.lesson}>{q.subtopic}</Link>
      </p>
      {q.context && (
        <p>
          <Text>{q.context}</Text>
        </p>
      )}
      {q.code && <Source code={q.code} numbers />}
      {q.parts.map((p, n) => (
        <PartView
          key={n}
          id={q.id + "." + n}
          letter={"abcdef"[n]}
          p={p}
          scored={(m) => {
            save(false);
            set((old) => old.map((x, j) => (j === n ? m : x)));
          }}
        />
      ))}
      <h2 role="status">
        {done
          ? `Practice score: ${total} of ${q.marks}`
          : `${marks.filter((m) => m !== null).length} of ${q.parts.length} parts checked`}
      </h2>
      <p>
        Written parts use the marks you gave yourself, so be strict. Pass, Merit
        and Distinction show how demanding each part is in this course. They are
        not official grade boundaries.
      </p>
      <button
        className="primary"
        disabled={!done || saved}
        onClick={() => {
          save(true);
          put({
            attempts: [
              ...get().attempts,
              {
                q: q.id,
                r: q.req,
                k: "structured",
                ok: total / q.marks,
                s: Math.min(
                  7200,
                  Math.round((Date.now() - begun.current) / 1000),
                ),
                t: Date.now(),
              },
            ],
          });
        }}
      >
        {saved ? "Result saved" : "Save this result"}
      </button>
      <div className="row">
        {i > 0 && (
          <Link to={"/exam-preparation/structured/" + questions[i - 1].id}>
            Previous question
          </Link>
        )}
        <Link to="/exam-preparation/structured">All structured questions</Link>
        {questions[i + 1] && (
          <Link to={"/exam-preparation/structured/" + questions[i + 1].id}>
            Next question
          </Link>
        )}
      </div>
    </article>
  );
}
export default function Structured({ id }: { id?: string }) {
  const { attempts } = useExam(),
    latest = new Map(attempts.map((a) => [a.q, a.ok]));
  const q = questions.find((x) => x.id === id);
  if (q) return <Paper key={q.id} q={q} />;
  return (
    <>
      <h1>Structured questions</h1>
      <p>
        Each question has several parts about one program or situation, the way
        many university papers are written. You trace longer programs, explain
        decisions in words, plan tests and design classes.
      </p>
      {questions.map((x) => (
        <div className="row" key={x.id}>
          <Link to={"/exam-preparation/structured/" + x.id}>
            {x.id} / {x.title}
          </Link>
          <small>
            {x.subtopic} / {x.marks} marks
            {latest.has(x.id) &&
              ` / Last score ${Math.round(100 * latest.get(x.id)!)}%`}
          </small>
        </div>
      ))}
    </>
  );
}

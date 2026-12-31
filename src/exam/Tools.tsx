import { useEffect, useRef, useState } from "react";
import { Link, useLocation } from "react-router-dom";
import { Code, Source, Text } from "./Code";
import { bank, practice, runnable } from "./data";
import {
  describe,
  python,
  tidy,
  type Run,
  type Trace,
  type VirtualFiles,
} from "./python";
import { get, put, useExam } from "./store";
import lessons from "./lessons.json";

/** Run a job, keeping one worker at a time and stopping it when the view closes. */
export function useJob() {
  const active = useRef<(() => void) | null>(null);
  const [busy, set] = useState(false);
  const [problem, say] = useState("");
  useEffect(() => () => active.current?.(), []);
  async function run<K extends Parameters<typeof python>[0]>(
    kind: K,
    job: Record<string, unknown>,
  ) {
    active.current?.();
    set(true);
    say("");
    const task = python(kind, job);
    active.current = task.stop;
    try {
      return await task.done;
    } catch (e) {
      if (active.current === task.stop) say((e as Error).message);
      return null;
    } finally {
      if (active.current === task.stop) {
        active.current = null;
        set(false);
      }
    }
  }
  return {
    run,
    busy,
    problem,
    stop: () => active.current?.(),
  };
}

const events: Record<string, string> = {
  line: "About to run line",
  call: "Entering a function at line",
  return: "Leaving from line",
  exception: "An exception was raised on line",
};
export function TraceView({
  code,
  trace,
  start = false,
}: {
  code: string;
  trace: Trace;
  start?: boolean;
}) {
  const last = trace.steps.length - 1;
  const [at, go] = useState(0),
    [playing, play] = useState(start),
    [speed, setSpeed] = useState(900);
  useEffect(() => {
    if (!playing) return;
    if (at >= last) {
      play(false);
      return;
    }
    const timer = setTimeout(() => go(at + 1), speed);
    return () => clearTimeout(timer);
  }, [playing, at, speed, last]);
  if (last < 0)
    return (
      <p role="alert">
        {trace.error ? describe(trace.error) : "There are no steps to show."}
      </p>
    );
  const step = trace.steps[at],
    end = at === last,
    move = (n: number) => {
      play(false);
      go(Math.max(0, Math.min(last, n)));
    };
  const old = at
    ? Object.fromEntries(
        (
          trace.steps[at - 1].stack.find(
            (f, i) =>
              i === step.stack.length - 1 && f.name === step.stack.at(-1)!.name,
          )?.values || []
        ).map((v) => [v.name, v.value]),
      )
    : {};
  return (
    <div className="trace">
      <div className="flex" role="group" aria-label="Trace controls">
        <button
          className="primary"
          disabled={end}
          onClick={() => play(!playing)}
        >
          {playing ? "Pause" : at ? "Resume" : "Start"}
        </button>
        <button disabled={!at} onClick={() => move(at - 1)}>
          Previous step
        </button>
        <button disabled={end} onClick={() => move(at + 1)}>
          Next step
        </button>
        <button disabled={end} onClick={() => move(last)}>
          Run to completion
        </button>
        <button disabled={!at} onClick={() => move(0)}>
          Reset
        </button>
        <label>
          Speed{" "}
          <select value={speed} onChange={(e) => setSpeed(+e.target.value)}>
            <option value={1800}>Slow</option>
            <option value={900}>Normal</option>
            <option value={300}>Fast</option>
          </select>
        </label>
      </div>
      <p aria-live="polite">
        Step {at + 1} of {last + 1}. {events[step.event]} {step.line}.
        {at > 0 && <> Previous line: {trace.steps[at - 1].line}.</>}
      </p>
      <div className="trace-grid">
        <Source
          code={code}
          numbers
          current={step.line}
          previous={at ? trace.steps[at - 1].line : undefined}
        />
        <div>
          {step.stack.map((f, i) => (
            <div
              key={i}
              className={
                "frame" + (i === step.stack.length - 1 ? " active" : "")
              }
            >
              <strong>
                {f.name === "Global" ? "Global variables" : f.name}
              </strong>
              {i > 0 && <small> local variables, call level {i}</small>}
              {f.values.length ? (
                <table>
                  <thead>
                    <tr>
                      <th>Name</th>
                      <th>Value</th>
                      <th>Type</th>
                    </tr>
                  </thead>
                  <tbody>
                    {f.values.map((v) => (
                      <tr
                        key={v.name}
                        className={
                          at &&
                          i === step.stack.length - 1 &&
                          old[v.name] !== v.value
                            ? "changed"
                            : ""
                        }
                      >
                        <td>
                          <code>{v.name}</code>
                        </td>
                        <td>
                          <code>{v.value}</code>
                        </td>
                        <td>{v.type}</td>
                      </tr>
                    ))}
                  </tbody>
                </table>
              ) : (
                <p>No variables yet.</p>
              )}
            </div>
          ))}
        </div>
      </div>
      <dl className="facts">
        {step.loops.map((l) => (
          <div key={l.line}>
            <dt>Loop on line {l.line}</dt>
            <dd>Iteration {l.count}</dd>
          </div>
        ))}
        {step.conditions.map((c, i) => (
          <div key={i}>
            <dt>Condition on line {c.line}</dt>
            <dd>{c.value ? "True" : "False"}</dd>
          </div>
        ))}
        {step.returned !== undefined && step.stack.length > 1 && (
          <div>
            <dt>Returned value</dt>
            <dd>
              <code>{step.returned}</code>
            </dd>
          </div>
        )}
        {step.exception && (
          <div>
            <dt>Exception</dt>
            <dd>{step.exception}</dd>
          </div>
        )}
      </dl>
      <div className="output">
        <small>Printed output</small>
        <pre>
          {(end ? trace.output : step.output) || "Nothing printed yet."}
        </pre>
      </div>
      {end && trace.error && (
        <p role="alert">The program stopped. {describe(trace.error)}</p>
      )}
      {end && trace.limited && (
        <p role="alert">
          Tracing stopped at the limit of {trace.steps.length} steps. The
          program may contain an endless loop. Try a smaller example.
        </p>
      )}
    </div>
  );
}

const sample =
  "def total(items):\n    result = 0\n    for n in items:\n        if n > 0:\n            result += n\n    return result\n\nprint(total([4, -1, 5]))";
export function Tracer() {
  const { search } = useLocation(),
    params = new URLSearchParams(search);
  const q = [...bank, ...practice].find((x) => x.id === params.get("q"));
  const [code, change] = useState(
      q ? runnable(q) : params.get("code") || sample,
    ),
    [answers, queue] = useState(params.get("input") || ""),
    [shown, show] = useState<{ id: number; code: string; trace: Trace } | null>(
      null,
    );
  const job = useJob();
  async function begin() {
    show(null);
    const trace = await job.run("trace", { source: code, answers });
    if (trace) show({ id: Date.now(), code, trace });
  }
  return (
    <>
      <h1>Python Code Tracer</h1>
      <p>
        Follow a program one step at a time. Python runs your code and records
        what happened, so every value here comes from a real execution.
      </p>
      <Code value={code} onChange={change} />
      <label>
        Answers for input(), one on each line
        <textarea value={answers} onChange={(e) => queue(e.target.value)} />
      </label>
      <div className="flex">
        <button
          className="primary"
          onClick={() => (job.busy ? job.stop() : begin())}
        >
          {job.busy ? "Stop" : "Trace this program"}
        </button>
        <span role="status">
          {job.busy ? "Running Python. The first run takes a few seconds." : ""}
        </span>
      </div>
      {job.problem && <p role="alert">{job.problem}</p>}
      {shown && (
        <TraceView key={shown.id} code={shown.code} trace={shown.trace} />
      )}
      <details>
        <summary>What the tracer supports</summary>
        <ul>
          <li>
            It records up to 600 steps and stops after a 30 second time limit.
          </li>
          <li>
            A step shows the state just before the highlighted line runs. The
            result of that line appears in the next step.
          </li>
          <li>
            Conditions are shown for if, while and conditional expressions.
            Filters inside comprehensions are not listed separately.
          </li>
          <li>
            Code inside imported modules and built-in functions runs normally,
            but its lines are not shown.
          </li>
          <li>
            Threads, async functions, network access, installed packages and
            graphics are not supported. Code run through exec or eval is not
            traced.
          </li>
          <li>
            Long values are shortened. Sets are shown in sorted order. Only the
            first 20 members of a collection are displayed.
          </li>
          <li>
            If a program catches every exception with a bare except, it can hide
            the step limit. The time limit still applies.
          </li>
        </ul>
      </details>
    </>
  );
}

function LoopTable() {
  const { code, rows } = lessons.table,
    [at, go] = useState(1);
  return (
    <div className="widget">
      <h3>Execution table</h3>
      <Source code={code} numbers />
      <table>
        <thead>
          <tr>
            <th>Iteration</th>
            <th>count</th>
            <th>count &lt;= 5</th>
            <th>Printed</th>
            <th>Updated count</th>
          </tr>
        </thead>
        <tbody aria-live="polite">
          {rows.slice(0, at).map((r) => (
            <tr key={r.pass_} className={r.pass_ === at ? "changed" : ""}>
              <td>{r.condition ? r.pass_ : "Loop ends"}</td>
              <td>{r.value}</td>
              <td>{r.condition ? "True" : "False"}</td>
              <td>{r.printed || "—"}</td>
              <td>{r.updated || "—"}</td>
            </tr>
          ))}
        </tbody>
      </table>
      <div className="flex">
        <button disabled={at === 1} onClick={() => go(at - 1)}>
          Back
        </button>
        <button disabled={at === rows.length} onClick={() => go(at + 1)}>
          Forward
        </button>
        <span>
          Test {at} of {rows.length}
        </span>
      </div>
    </div>
  );
}
function Compare() {
  const [i, pick] = useState(0),
    c = lessons.compare[i];
  return (
    <div className="widget">
      <div className="flex" role="group" aria-label="Loop tools">
        {lessons.compare.map((x, j) => (
          <button key={x.name} aria-pressed={i === j} onClick={() => pick(j)}>
            {x.name}
          </button>
        ))}
      </div>
      <p>
        <strong>Use it when: </strong>
        {c.use}
      </p>
      <Source code={c.code} />
      <details key={c.name}>
        <summary>Check your prediction</summary>
        <pre>{c.output}</pre>
      </details>
      <Link to={"/tracer?code=" + encodeURIComponent(c.code)}>
        Step through this program
      </Link>
    </div>
  );
}
const scopeNames = {
  L: "Local",
  E: "Enclosing",
  G: "Global",
  B: "Built-in",
} as const;
type Letter = keyof typeof scopeNames;
function Legb() {
  const [i, choose] = useState(0),
    [name, look] = useState("size"),
    [at, go] = useState(0);
  const s = lessons.legb[i],
    scopes = s.scopes as unknown as Record<Letter, Record<string, string>>;
  const clean = name.trim();
  const has = (k: Letter) =>
    k === "B"
      ? lessons.builtins.includes(clean)
      : Object.hasOwn(scopes[k], clean);
  const order: Letter[] = ["L", "E", "G", "B"];
  const found = order.findIndex(has),
    stop = found < 0 ? 3 : found,
    done = at >= stop;
  const select = (n: string) => {
    look(n);
    go(0);
  };
  return (
    <div className="widget">
      <label>
        Program{" "}
        <select
          value={i}
          onChange={(e) => {
            choose(+e.target.value);
            select(lessons.legb[+e.target.value].names[0]);
          }}
        >
          {lessons.legb.map((x, j) => (
            <option key={x.title} value={j}>
              {x.title}
            </option>
          ))}
        </select>
      </label>
      <Source code={s.code.replace("NAME", clean || "NAME")} />
      <div className="flex">
        {s.names.map((n) => (
          <button key={n} aria-pressed={n === name} onClick={() => select(n)}>
            {n}
          </button>
        ))}
        <label>
          Any name{" "}
          <input
            value={name}
            onChange={(e) => select(e.target.value)}
            spellCheck={false}
          />
        </label>
      </div>
      <ol className="scopes">
        {order.map((k, j) => (
          <li
            key={k}
            className={
              j < at || (j === at && done && found < 0)
                ? "missed"
                : j === at
                  ? found === j
                    ? "found"
                    : "looking"
                  : ""
            }
          >
            <strong>
              {k}: {scopeNames[k]}
            </strong>
            <span>
              {k === "B"
                ? "print, len, sum, max and other names Python provides"
                : Object.entries(scopes[k])
                    .map(([n, v]) => n + " = " + v)
                    .join(", ") || "No names"}
            </span>
          </li>
        ))}
      </ol>
      <div className="flex">
        <button disabled={!at} onClick={() => go(at - 1)}>
          Back
        </button>
        <button disabled={done} onClick={() => go(at + 1)}>
          Search the next scope
        </button>
      </div>
      <p aria-live="polite">
        {!clean
          ? "Type a name to look up."
          : found === at
            ? `Found ${clean} in the ${scopeNames[order[at]].toLowerCase()} scope. The search stops here.`
            : done
              ? `No scope contains ${clean}. Python raises NameError.`
              : `${clean} is not in the ${scopeNames[order[at]].toLowerCase()} scope. Continue outwards.`}
      </p>
    </div>
  );
}

/** Convert a real trace into the boxes of the exception flowchart. */
export function route(t: Trace) {
  const path = ["Enter try"];
  const add = (s: string) => path.at(-1) !== s && path.push(s);
  for (const s of t.steps) {
    if (s.event === "line" && (s.line === 4 || s.line === 5))
      add("Run the operation");
    if (s.event === "exception" && s.line < 6) add("Exception detected");
    if (s.event === "line" && (s.line === 6 || s.line === 8))
      add("Look for a matching except");
    if (s.event === "line" && (s.line === 7 || s.line === 9)) add("Run except");
    if (s.event === "line" && s.line === 11) add("Run else");
    if (s.event === "line" && s.line === 13) add("Run finally");
    if (s.event === "line" && s.line === 14) add("Continue the program");
  }
  if (t.error) add("Exception leaves the program");
  return path;
}
const boxes = [
  "Enter try",
  "Run the operation",
  "Exception detected",
  "Look for a matching except",
  "Run except",
  "Run else",
  "Run finally",
  "Continue the program",
  "Exception leaves the program",
];
function Flow() {
  const [value, type] = useState("2"),
    [got, show] = useState<Trace | null>(null),
    [at, go] = useState(0);
  const job = useJob(),
    path = got ? route(got) : [];
  useEffect(() => {
    if (!got || at >= path.length - 1) return;
    const t = setTimeout(() => go(at + 1), 700);
    return () => clearTimeout(t);
  }, [got, at, path.length]);
  async function begin(v = value) {
    type(v);
    show(null);
    go(0);
    show(await job.run("trace", { source: lessons.flow, answers: v }));
  }
  const seen = path.slice(0, at + 1),
    done = !!got && at === path.length - 1;
  return (
    <div className="widget">
      <Source code={lessons.flow} numbers />
      <div className="flex">
        <label>
          Value for input(){" "}
          <input value={value} onChange={(e) => type(e.target.value)} />
        </label>
        <button className="primary" disabled={job.busy} onClick={() => begin()}>
          {job.busy ? "Running Python…" : "Run and show the path"}
        </button>
        {["2", "0", "two", "9"].map((v) => (
          <button key={v} disabled={job.busy} onClick={() => begin(v)}>
            {v}
          </button>
        ))}
      </div>
      {job.problem && <p role="alert">{job.problem}</p>}
      <ol className="flow">
        {boxes.map((b) => (
          <li
            key={b}
            className={
              seen.at(-1) === b ? "found" : seen.includes(b) ? "visited" : ""
            }
          >
            {b}
            {seen.includes(b) && <small> Step {path.indexOf(b) + 1}</small>}
          </li>
        ))}
      </ol>
      <p aria-live="polite">
        {done &&
          (got.error
            ? describe(got.error) +
              ". No handler matched, so the program stopped after finally."
            : "The program continued normally.")}
      </p>
      {done && <pre>{got.output}</pre>}
    </div>
  );
}
function Challenge({ r }: { r: (typeof lessons.reference)[number] }) {
  const [code, change] = useState(r.start),
    [got, show] = useState<Run | null>(null);
  const job = useJob();
  const ok = got && !got.error && tidy(got.output) === tidy(r.target);
  return (
    <>
      <h4>Practice challenge</h4>
      <p>
        {r.task} Expected output: <code>{r.target}</code>
      </p>
      <Code value={code} onChange={change} label={r.name + " practice code"} />
      <div className="flex">
        <button
          disabled={job.busy}
          onClick={async () => show(await job.run("run", { source: code }))}
        >
          {job.busy ? "Running…" : "Check"}
        </button>
        <button onClick={() => (change(r.start), show(null))}>Reset</button>
        <span role="status">
          {got &&
            (ok
              ? "Correct."
              : got.error
                ? describe(got.error)
                : "Printed " + JSON.stringify(got.output.trimEnd()))}
          {job.problem}
        </span>
      </div>
      <details>
        <summary>One solution</summary>
        <Source code={r.solution} />
      </details>
    </>
  );
}
export function Exceptions() {
  const [q, filter] = useState(""),
    [open, reveal] = useState("");
  const found = lessons.reference.filter((r) =>
    [r.name, r.meaning, r.cause, r.message, r.prevent]
      .join(" ")
      .toLowerCase()
      .includes(q.trim().toLowerCase()),
  );
  return (
    <div className="widget">
      <input
        type="search"
        aria-label="Search exceptions"
        placeholder="Try KeyError or missing"
        value={q}
        onChange={(e) => filter(e.target.value)}
      />
      <p role="status">
        {found.length} of {lessons.reference.length} exceptions
      </p>
      {found.map((r) => (
        <details
          key={r.name}
          onToggle={(e) =>
            e.currentTarget.open
              ? reveal(r.name)
              : open === r.name && reveal("")
          }
        >
          <summary>{r.name}</summary>
          <p>{r.meaning}</p>
          <p>
            <strong>Typical cause. </strong>
            {r.cause}
          </p>
          <h4>Broken code</h4>
          <Source code={r.broken} />
          <pre className="error">{r.message}</pre>
          <h4>Corrected code</h4>
          <Source code={r.fixed} />
          <pre>{r.output}</pre>
          <p>
            <strong>Prevention. </strong>
            {r.prevent}
          </p>
          {open === r.name && <Challenge r={r} />}
        </details>
      ))}
    </div>
  );
}
function Modes() {
  return (
    <div className="scroll" tabIndex={0} aria-label="File mode comparison">
      <table>
        <thead>
          <tr>
            {[
              "Mode",
              "Read",
              "Write",
              "Creates",
              "Existing content",
              "Use",
            ].map((h) => (
              <th key={h}>{h}</th>
            ))}
          </tr>
        </thead>
        <tbody>
          {lessons.modes.map((m) => (
            <tr key={m.mode}>
              <td>
                <code>{m.mode}</code>
              </td>
              <td>{m.read ? "Yes" : "No"}</td>
              <td>{m.write ? "Yes" : "No"}</td>
              <td>{m.creates ? "Yes" : "No"}</td>
              <td>{m.existing}</td>
              <td>{m.use}</td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}

function Types() {
  return (
    <div className="scroll" tabIndex={0} aria-label="Data type comparison">
      <table>
        <thead>
          <tr>
            {[
              "Type",
              "Example",
              "Used for",
              "Has positions",
              "Changeable",
              "False when",
            ].map((h) => (
              <th key={h}>{h}</th>
            ))}
          </tr>
        </thead>
        <tbody>
          {lessons.types.map((x) => (
            <tr key={x.name}>
              <td>{x.name}</td>
              <td>
                <code>{x.example}</code>
              </td>
              <td>{x.use}</td>
              <td>{x.ordered ? "Yes" : "No"}</td>
              <td>{x.changeable ? "Yes" : "No"}</td>
              <td>
                <code>{x.falsy}</code>
              </td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}
type Described = { type: string; truth: boolean; rows: [string, string][] };
/** Python itself describes the value, so the answers are always real. */
const describeValue = (text: string) =>
  `import json
value = eval(${JSON.stringify(text)})
def attempt(convert):
    try:
        return repr(convert(value))
    except Exception as error:
        return "Not possible: " + type(error).__name__
print(json.dumps(dict(type=type(value).__name__, truth=bool(value), rows=[[c.__name__ + "()", attempt(c)] for c in (int, float, str, bool, list)])))`;
function TypeTool() {
  const [text, type] = useState('"42"'),
    [shown, show] = useState<{
      text: string;
      d?: Described;
      bad?: string;
    } | null>(null);
  const job = useJob();
  async function look(v = text) {
    type(v);
    show(null);
    const r = await job.run("run", { source: describeValue(v) });
    if (r)
      show(
        r.error
          ? { text: v, bad: describe({ ...r.error, line: null }) }
          : { text: v, d: JSON.parse(r.output) },
      );
  }
  return (
    <div className="widget">
      <form
        className="flex"
        onSubmit={(e) => {
          e.preventDefault();
          look();
        }}
      >
        <label>
          Python value{" "}
          <input
            className="mono"
            value={text}
            spellCheck={false}
            onChange={(e) => type(e.target.value)}
          />
        </label>
        <button className="primary" disabled={job.busy || !text.trim()}>
          {job.busy ? "Asking Python…" : "Describe it"}
        </button>
      </form>
      <div className="flex">
        {['"42"', "3.9", "0", '""', "[1, 2]", "None"].map((v) => (
          <button key={v} disabled={job.busy} onClick={() => look(v)}>
            {v}
          </button>
        ))}
      </div>
      {job.problem && <p role="alert">{job.problem}</p>}
      <div aria-live="polite">
        {shown?.bad && (
          <p>
            Python cannot read <code>{shown.text}</code>. {shown.bad}. Text
            needs quotation marks.
          </p>
        )}
        {shown?.d && (
          <>
            <p>
              <code>{shown.text}</code> is of type{" "}
              <strong>{shown.d.type}</strong> and counts as{" "}
              <strong>{shown.d.truth ? "true" : "false"}</strong>.
            </p>
            <table>
              <thead>
                <tr>
                  <th>Convert with</th>
                  <th>Result</th>
                </tr>
              </thead>
              <tbody>
                {shown.d.rows.map(([a, b]) => (
                  <tr key={a}>
                    <td>
                      <code>{a}</code>
                    </td>
                    <td>
                      <code>{b}</code>
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          </>
        )}
      </div>
    </div>
  );
}
function Line({ queue }: { queue: boolean }) {
  const names = ["Mona", "Omar", "Lina", "Ali", "Sara", "Huda"];
  const [items, set] = useState<string[]>([]),
    [n, next] = useState(0),
    [said, say] = useState("It is empty. Add somebody.");
  const add = names[n % names.length] + (n >= names.length ? n : "");
  return (
    <div className="widget">
      <div className="flex">
        <button
          disabled={items.length >= 6}
          onClick={() => {
            set([...items, add]);
            next(n + 1);
            say(
              `${queue ? "line" : "stack"}.append("${add}"). ${add} is now ${queue ? "at the back" : "on top"}.`,
            );
          }}
        >
          Add {add}
        </button>
        <button
          disabled={!items.length}
          onClick={() => {
            const gone = queue ? items[0] : items.at(-1);
            set(queue ? items.slice(1) : items.slice(0, -1));
            say(
              `${queue ? "line.popleft()" : "stack.pop()"} gives "${gone}", ${queue ? "who arrived first" : "the newest item"}.`,
            );
          }}
        >
          {queue ? "Serve the first" : "Take from the top"}
        </button>
      </div>
      <ol className="chain" aria-label={queue ? "Queue" : "Stack"}>
        {items.map((x, i) => (
          <li
            key={x}
            className={i === (queue ? 0 : items.length - 1) ? "found" : ""}
          >
            {x}
            {queue && i === 0 && <small> front</small>}
            {!queue && i === items.length - 1 && <small> top</small>}
          </li>
        ))}
      </ol>
      <p aria-live="polite">{said}</p>
      <p>
        <small>The highlighted item leaves next.</small>
      </p>
    </div>
  );
}
const sorted = [2, 5, 8, 12, 16, 23, 38, 45, 56, 72, 91];
/** Every position the binary search in this lesson would check. */
export function halving(items: number[], target: number) {
  const steps: { low: number; high: number; mid: number }[] = [];
  let low = 0,
    high = items.length - 1;
  while (low <= high) {
    const mid = Math.floor((low + high) / 2);
    steps.push({ low, high, mid });
    if (items[mid] === target) break;
    if (items[mid] < target) low = mid + 1;
    else high = mid - 1;
  }
  return steps;
}
function Binary() {
  const [target, aim] = useState(45),
    [at, go] = useState(0);
  const steps = halving(sorted, target),
    s = steps[at],
    end = at === steps.length - 1,
    here = sorted[s.mid];
  return (
    <div className="widget">
      <label>
        Number to find{" "}
        <input
          type="number"
          value={target}
          onChange={(e) => {
            aim(+e.target.value);
            go(0);
          }}
        />
      </label>
      <ol className="chain">
        {sorted.map((n, i) => (
          <li
            key={n}
            className={
              i === s.mid ? "found" : i < s.low || i > s.high ? "gone" : ""
            }
          >
            {n}
            {i === s.mid && <small> middle</small>}
          </li>
        ))}
      </ol>
      <p aria-live="polite">
        Check {at + 1}. The middle is {here}.{" "}
        {here === target
          ? `Found it after ${at + 1} ${at ? "checks" : "check"}. Checking one by one would have taken ${s.mid + 1}.`
          : end
            ? `Nothing is left to check, so ${target} is not in the list.`
            : here < target
              ? `${target} is larger. Throw away the left part.`
              : `${target} is smaller. Throw away the right part.`}
      </p>
      <div className="flex">
        <button disabled={!at} onClick={() => go(at - 1)}>
          Back
        </button>
        <button disabled={end} onClick={() => go(at + 1)}>
          Next check
        </button>
      </div>
    </div>
  );
}
function Growth() {
  return (
    <div className="scroll" tabIndex={0} aria-label="Growth of work">
      <table>
        <thead>
          <tr>
            {["Items", "O(1)", "O(log n)", "O(n)", "O(n²)"].map((h) => (
              <th key={h}>{h}</th>
            ))}
          </tr>
        </thead>
        <tbody>
          {lessons.growth.map((g) => (
            <tr key={g.n}>
              {[g.n, g.one, g.log, g.linear, g.square].map((v, i) => (
                <td key={i}>{v.toLocaleString("en")}</td>
              ))}
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}

const samples: VirtualFiles = {
  "students.txt": { text: "Mona\nOmar\nLina\n" },
  "expenses.csv": {
    text: "date,category,amount\n2026-05-01,Travel,125.50\n2026-05-02,Food,74.50\n2026-05-03,Food,unknown\n2026-05-04,Books,40\n",
  },
  "settings.json": {
    text: '{\n  "theme": "light",\n  "limits": {"monthly": 500, "daily": 40}\n}\n',
  },
  "logs/events.log": { text: "opened\nsaved\n" },
};
const starter =
  'import csv\n\ntotal = 0\nwith open("expenses.csv", newline="", encoding="utf-8") as file:\n    for row in csv.DictReader(file):\n        try:\n            total += float(row["amount"])\n        except ValueError:\n            print("Skipped", row)\n\nwith open("report.txt", "w", encoding="utf-8") as file:\n    file.write(f"Total: {total:.2f}\\n")\nprint("Report saved")';
const size = (f: { text?: string; b64?: string }) =>
  f.b64 ? Math.floor((f.b64.length * 3) / 4) : new Blob([f.text || ""]).size;
const legal = (n: string) =>
  /^[\w. -]+(\/[\w. -]+)*$/.test(n) && !/(^|\/)\.+(\/|$)/.test(n);
export function FileLab() {
  const state = useExam(),
    files = state.files || samples;
  const [name, open] = useState("students.txt"),
    [code, change] = useState(get().drafts["file-lab"] ?? starter),
    [answers, queue] = useState(""),
    [got, show] = useState<(Run & { notes: string[] }) | null>(null),
    [fresh, setFresh] = useState(""),
    [message, say] = useState("");
  const job = useJob(),
    file = files[name];
  const store = (f: VirtualFiles) => {
    const total = Object.values(f).reduce((s, x) => s + size(x), 0);
    if (total > 1_000_000) {
      say("The virtual folder is limited to 1 MB. Nothing was changed.");
      return false;
    }
    put({ files: f });
    return true;
  };
  async function run() {
    show(null);
    const before = get().files || samples;
    const r = await job.run("files", { source: code, answers, files: before });
    if (!r) return;
    const notes = [
      ...Object.keys(r.files)
        .filter((n) => !before[n])
        .map((n) => "Created " + n),
      ...Object.keys(r.files)
        .filter(
          (n) =>
            before[n] &&
            (before[n].text !== r.files[n].text ||
              before[n].b64 !== r.files[n].b64),
        )
        .map((n) => "Changed " + n),
      ...Object.keys(before)
        .filter((n) => !r.files[n])
        .map((n) => "Deleted " + n),
    ];
    if (store(r.files)) show({ ...r, notes });
  }
  function download() {
    const a = document.createElement("a");
    a.href = URL.createObjectURL(
      new Blob([
        file.b64
          ? Uint8Array.from(atob(file.b64), (c) => c.charCodeAt(0))
          : file.text || "",
      ]),
    );
    a.download = name.split("/").pop()!;
    a.click();
    setTimeout(() => URL.revokeObjectURL(a.href), 1000);
  }
  return (
    <div className="widget file-lab">
      <div className="trace-grid">
        <div>
          <h3>Virtual files</h3>
          <ul className="files">
            {Object.keys(files)
              .sort()
              .map((n) => (
                <li key={n}>
                  <button aria-pressed={n === name} onClick={() => open(n)}>
                    {n}
                  </button>{" "}
                  <small>{size(files[n])} bytes</small>
                </li>
              ))}
          </ul>
          <form
            className="flex"
            onSubmit={(e) => {
              e.preventDefault();
              const n = fresh.trim();
              if (!legal(n) || files[n]) {
                say("Use a new name with letters, digits, dots or dashes.");
                return;
              }
              if (store({ ...files, [n]: { text: "" } })) {
                open(n);
                setFresh("");
                say("Created " + n + ".");
              }
            }}
          >
            <label>
              New file name{" "}
              <input value={fresh} onChange={(e) => setFresh(e.target.value)} />
            </label>
            <button>Create file</button>
          </form>
          <label>
            Upload a text, CSV or JSON practice file{" "}
            <input
              type="file"
              accept=".txt,.csv,.json,.md,.log"
              onChange={async (e) => {
                const f = e.target.files?.[0];
                e.target.value = "";
                if (!f) return;
                if (f.size > 200_000 || !legal(f.name)) {
                  say("Choose a file under 200 KB with a simple name.");
                  return;
                }
                try {
                  const text = new TextDecoder("utf-8", { fatal: true }).decode(
                    await f.arrayBuffer(),
                  );
                  if (store({ ...files, [f.name]: { text } })) {
                    open(f.name);
                    say("Uploaded " + f.name + " to this browser only.");
                  }
                } catch {
                  say("That file is not UTF-8 text.");
                }
              }}
            />
          </label>
          <button
            onClick={() => {
              if (confirm("Replace all virtual files with the samples?")) {
                put({ files: null });
                open("students.txt");
                show(null);
                say("Samples restored.");
              }
            }}
          >
            Reset sample files
          </button>
        </div>
        <div>
          <h3>{file ? name : "Choose a file"}</h3>
          {file &&
            (file.b64 ? (
              <p>This file holds bytes that are not UTF-8 text.</p>
            ) : (
              <textarea
                aria-label={"Contents of " + name}
                rows={9}
                value={file.text}
                spellCheck={false}
                onChange={(e) =>
                  store({ ...files, [name]: { text: e.target.value } })
                }
              />
            ))}
          {file && (
            <div className="flex">
              <button onClick={download}>Download file</button>
              <button
                onClick={() => {
                  const { [name]: _, ...rest } = files;
                  store(rest);
                  say("Deleted " + name + ".");
                }}
              >
                Delete file
              </button>
            </div>
          )}
          <p role="status">{message}</p>
        </div>
      </div>
      <h3>Python program</h3>
      <Code
        value={code}
        onChange={(v) => {
          change(v);
          put({ drafts: { ...get().drafts, "file-lab": v } });
        }}
        label="File laboratory code"
      />
      <label>
        Answers for input(), one on each line
        <textarea value={answers} onChange={(e) => queue(e.target.value)} />
      </label>
      <div className="flex">
        <button
          className="primary"
          onClick={() => (job.busy ? job.stop() : run())}
        >
          {job.busy ? "Stop" : "Run on these files"}
        </button>
        <button onClick={() => change(starter)}>Reset program</button>
      </div>
      {job.problem && <p role="alert">{job.problem}</p>}
      {got && (
        <div className="output" aria-live="polite">
          <small>Output</small>
          <pre>
            {got.output}
            {got.error && describe(got.error)}
          </pre>
          <p>{got.notes.join(". ") || "No files changed"}.</p>
        </div>
      )}
    </div>
  );
}
function ScopeDemo() {
  return (
    <div className="widget">
      <h3>Namespace diagram</h3>
      <TraceView
        code={lessons.scope.code}
        trace={lessons.scope.trace as unknown as Trace}
      />
    </div>
  );
}
const widgets: Record<string, () => React.JSX.Element> = {
  "loop-table": LoopTable,
  "scope-demo": ScopeDemo,
  "file-lab": FileLab,
  legb: Legb,
  compare: Compare,
  exceptions: Exceptions,
  flow: Flow,
  modes: Modes,
  types: Types,
  "type-tool": TypeTool,
  stack: () => <Line queue={false} />,
  queue: () => <Line queue />,
  binary: Binary,
  growth: Growth,
  "commands-pdf": () => (
    <p>
      <a
        download
        href={
          import.meta.env.BASE_URL +
          "downloads/Ahmed-Salama-terminal-commands.pdf"
        }
      >
        Download the printable command sheet (PDF)
      </a>
    </p>
  ),
};
export function Widget({ name }: { name: string }) {
  const Part = widgets[name];
  return Part ? <Part /> : <Text>{name}</Text>;
}

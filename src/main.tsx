import React, { useState, useEffect, useRef } from "react";
import { createRoot } from "react-dom/client";
import {
  HashRouter,
  Link,
  NavLink,
  Navigate,
  useLocation,
} from "react-router-dom";
import CodeMirror, { EditorView } from "@uiw/react-codemirror";
import { python } from "@codemirror/lang-python";
import { execute } from "./runner";
import "./style.css";
import { syntaxHighlighting } from "@codemirror/language";
import { classHighlighter } from "@lezer/highlight";
import { Book } from "./Book";
import bookChapters from "./reader.json";
import { Readiness } from "./exam/Readiness";
import * as exam from "./exam/store";
import outline from "./exam/outline.json";
const Exam = React.lazy(() => import("./exam/Exam"));
const examAreas = [
  "exam-preparation",
  "supplement",
  "practice",
  "tracer",
  "exceptions",
  "file-lab",
];
const base = import.meta.env.BASE_URL,
  site = "https://www.ahmedsalama.co/";
const sample = `budget = 500
lunch = 35
transport = 20

spent = lunch + transport
balance = budget - spent
print(f"Balance: AED {balance}")`;
const paths = {
  run: "M6 4L19 12 6 20Z",
  search: "M17 10a7 7 0 1 1-14 0 7 7 0 1 1 14 0M15 15l6 6",
  sun: "M17 12a5 5 0 1 1-10 0 5 5 0 1 1 10 0M12 1v3m0 16v3M1 12h3m16 0h3M4 4l2 2m12 12 2 2M4 20l2-2M18 6l2-2",
};
function Icon({ name }: { name: keyof typeof paths }) {
  return (
    <svg
      aria-hidden="true"
      viewBox="0 0 24 24"
      fill="none"
      stroke="currentColor"
      strokeWidth="1.8"
      strokeLinecap="round"
      strokeLinejoin="round"
    >
      <path d={paths[name]} />
    </svg>
  );
}
function save(name: string, s: string) {
  const a = document.createElement("a");
  a.href = URL.createObjectURL(new Blob([s]));
  a.download = "Ahmed-Salama-" + name;
  a.click();
  setTimeout(() => URL.revokeObjectURL(a.href), 1000);
}
const key = "ahmed-salama.python.v1";
const empty = {
  done: [] as string[],
  marks: [] as string[],
  drafts: {} as Record<string, string>,
  scores: {} as Record<string, number>,
  last: "",
  light: true,
};
type Data = typeof empty;
function parse(raw: string) {
  let p = JSON.parse(raw);
  if (
    !p ||
    typeof p.last !== "string" ||
    !/^($|\/sessions\/0[1-8]$)/.test(p.last) ||
    typeof p.light !== "boolean" ||
    ![p.done, p.marks].every(
      (a) =>
        Array.isArray(a) &&
        a.every(
          (x) =>
            typeof x === "string" &&
            /^\/[A-Za-z0-9/-]+$/.test(x) &&
            !x.includes("//"),
        ),
    ) ||
    ![p.drafts, p.scores].every(
      (a) => a && typeof a === "object" && !Array.isArray(a),
    ) ||
    !Object.values(p.drafts).every((x) => typeof x === "string") ||
    !Object.values(p.scores).every(
      (x) => typeof x === "number" && x >= 0 && x <= 100,
    )
  )
    throw Error("Invalid course backup");
  return {
    done: p.done,
    marks: p.marks,
    drafts: p.drafts,
    scores: p.scores,
    last: p.last,
    light: p.light,
  } as Data;
}
let data = empty,
  notify = () => {};
try {
  data = parse(localStorage.getItem(key) || "null");
} catch {}
function update(p: Partial<Data>) {
  data = { ...data, ...p };
  try {
    localStorage.setItem(key, JSON.stringify(data));
  } catch {
    alert("Storage unavailable. Export your progress before leaving.");
  }
  notify();
}
const extensions = [
  python(),
  EditorView.lineWrapping,
  syntaxHighlighting(classHighlighter),
];
function Editor({
  id,
  initial = sample,
  tests = "",
  answers = "",
}: {
  id: string;
  initial?: string;
  tests?: string;
  answers?: string;
}) {
  const [code, set] = useState(data.drafts[id] ?? initial),
    [input, queue] = useState(answers),
    [size, font] = useState(16),
    [output, show] = useState(""),
    [busy, start] = useState(false);
  const stop = useRef<() => void>(() => {}),
    panel = useRef<HTMLDivElement>(null);
  useEffect(() => () => stop.current(), []);
  function change(v: string) {
    set(v);
    update({ drafts: { ...data.drafts, [id]: v } });
  }
  function run(extra = "") {
    show("");
    start(true);
    stop.current = execute(
      code + extra,
      input,
      (s) => show((v) => v + s),
      () => {
        start(false);
        show((v) => v || "Finished without output.");
      },
    );
  }
  return (
    <div className="editor" ref={panel}>
      <div className="strip">
        <code>{id}.py</code>
        <div className="flex">
          {tests && (
            <button disabled={busy} onClick={() => run("\n" + tests)}>
              Test
            </button>
          )}
          <button
            className="primary"
            onClick={() => (busy ? (stop.current(), show("Stopped.")) : run())}
          >
            {busy ? (
              "Stop"
            ) : (
              <>
                <Icon name="run" />
                Run code
              </>
            )}
          </button>
        </div>
      </div>
      <CodeMirror
        aria-label="Python code"
        value={code}
        theme={data.light ? "light" : "dark"}
        extensions={extensions}
        style={{ fontSize: size }}
        onChange={change}
        basicSetup={{
          foldGutter: false,
          highlightActiveLine: false,
          autocompletion: false,
        }}
      />
      <div className="output">
        <small>
          {id === "budget" && !output && !busy && code === sample
            ? "Example output"
            : "Output"}
        </small>
        <pre aria-live="polite">
          {output ||
            (busy
              ? "Running Python…"
              : id === "budget" && code === sample
                ? "Balance: AED 445"
                : "Run to see output.")}
        </pre>
      </div>
      <details>
        <summary>Input and editor settings</summary>
        <label>
          One answer per line
          <textarea value={input} onChange={(e) => queue(e.target.value)} />
        </label>
        <div className="flex">
          <button
            onClick={() => {
              if (confirm("Replace this draft?")) {
                change(initial);
                show("");
                queue(answers);
              }
            }}
          >
            Reset
          </button>
          <button
            onClick={() =>
              navigator.clipboard.writeText(code).then(
                () => show("Copied."),
                () => show("Select code and copy manually."),
              )
            }
          >
            Copy
          </button>
          <button onClick={() => save(id + ".py", code)}>Download</button>
          <button
            onClick={() =>
              document.fullscreenElement
                ? document.exitFullscreen()
                : panel.current?.requestFullscreen()
            }
          >
            Fullscreen
          </button>
          <label>
            Font size
            <input
              type="range"
              min="14"
              max="24"
              value={size}
              onChange={(e) => font(+e.target.value)}
            />
          </label>
        </div>
        Files here disappear after each run. Download your code to keep it. Use
        fictional data.
      </details>
    </div>
  );
}
function Home() {
  return (
    <>
      <div className="hero">
        <div>
          <small>A hands-on course by Ahmed Salama</small>
          <h1>Python Fundamentals &amp; Applied Projects</h1>
          <p>
            Write your first Python script, then build a budget tracker and an
            inventory manager you can run on your laptop.
          </p>
          <div className="flex">
            <Link className="button primary" to={data.last || "/sessions/01"}>
              {data.last ? "Continue learning" : "Start Session 1"}
            </Link>
            <Link className="button" to="/curriculum">
              Explore the curriculum
            </Link>
          </div>
        </div>
        <Editor id="budget" />
      </div>
    </>
  );
}
function App() {
  const { pathname: p } = useLocation();
  const [, refresh] = useState(0);
  notify = () => refresh((x) => x + 1);
  document.documentElement.dataset.theme = data.light ? "light" : "dark";
  useEffect(() => {
    if (p === "/" || p.startsWith("/book/")) return;
    window.scrollTo(0, 0);
    if (/^\/sessions\/0[1-8]$/.test(p)) update({ last: p });
    document.title =
      (p === "/"
        ? "Python Fundamentals & Applied Projects"
        : p.slice(1).replaceAll("/", " / ")) + " | Ahmed Salama";
  }, [p]);
  if (p === "/" || p.startsWith("/book/"))
    return (
      <Book
        Editor={Editor}
        Notebook={Notebook}
        Track={Track}
        light={data.light}
        last={data.last}
        toggle={() => update({ light: !data.light })}
      />
    );
  return (
    <>
      <header>
        <nav className="wrap">
          <a className="brand" href={site}>
            Ahmed Salama
          </a>
          {[
            "Curriculum",
            "Playground",
            "Projects",
            "Exam Preparation",
            "Search",
            "Progress",
          ].map((n) => (
            <NavLink key={n} to={"/" + n.toLowerCase().replace(" ", "-")}>
              {n === "Search" && <Icon name="search" />} {n}
            </NavLink>
          ))}
          <button
            aria-label="Light theme"
            aria-pressed={data.light}
            onClick={() => update({ light: !data.light })}
          >
            <Icon name="sun" />
          </button>
        </nav>
      </header>
      <div className="wrap">
        <main key={p}>
          <Screen />
        </main>
        <footer>
          <Menu />
          <a href={site}>© Ahmed Salama</a>
          <Link to="/">Open the book</Link>
          <Link to="/dashboard">Dashboard</Link>
        </footer>
      </div>
    </>
  );
}
createRoot(document.getElementById("root")!).render(
  <HashRouter>
    <App />
  </HashRouter>,
);

import course from "./course.json";
import sources from "../sources.json";
import mapping from "./map.json";
import { useNavigate } from "react-router-dom";
export interface LessonMetadata {
  id: string;
  slug: string;
  minutes: number;
  prerequisites: string[];
  objective: string;
  difficulty: string;
  delivery: string;
  related: string[];
  exerciseIds: string[];
  assessmentIds: string[];
}
const { lessons, tasks, bugs, traces, optional } = course satisfies {
  lessons: LessonMetadata[];
} & typeof course;
const pad = (x: number) => String(x).padStart(2, "0");
const tools = [
  "Curriculum",
  "Exercises",
  "Homework",
  "Assessments",
  "Debugging",
  "Visuals",
  "Optional",
  "Glossary",
  "Reading",
  "Notebooks",
  "Downloads",
];
const projectNames = [
  "Personal Expense and Budget Tracker",
  "Inventory and Task Manager",
];
const download = (name: string) => base + "downloads/Ahmed-Salama-" + name;
function Notebook({ name }: { name: string }) {
  const file = "notebooks/" + name + ".ipynb";
  return (
    <div className="flex">
      <a download href={base + file}>
        Download {name}.ipynb
      </a>
      <a
        href={
          "https://colab.research.google.com/github/AhmedSAAhmed/PYTHON_FUNDAMENTALS_-_APPLIED_PROJECTS/blob/main/" +
          file
        }
      >
        Open in Colab
      </a>
    </div>
  );
}
function ColabInfo() {
  return (
    <p>
      Ahmed Salama labs use temporary Colab storage. Choose File → Save a copy
      in Drive. Until the repository is published, download the .ipynb and use
      File → Upload notebook in{" "}
      <a href="https://colab.research.google.com/">Colab</a>. Export files
      before closing.
    </p>
  );
}
function Track({ route }: { route?: string } = {}) {
  let p = useLocation().pathname;
  p = route || p;
  function toggle(k: "marks" | "done") {
    const a = data[k];
    update({ [k]: a.includes(p) ? a.filter((x) => x !== p) : [...a, p] });
  }
  return (
    <section className="flex">
      <button
        aria-pressed={data.done.includes(p)}
        onClick={() => toggle("done")}
      >
        {data.done.includes(p) ? "Completed" : "Mark complete"}
      </button>
      <button
        aria-pressed={data.marks.includes(p)}
        onClick={() => toggle("marks")}
      >
        {data.marks.includes(p) ? "Remove bookmark" : "Bookmark"}
      </button>
    </section>
  );
}
function Pager({ paths }: { paths: string[] }) {
  const p = useLocation().pathname,
    i = paths.indexOf(p);
  return (
    <div className="row">
      {i > 0 && <Link to={paths[i - 1]}>Previous</Link>}
      {paths[i + 1] && <Link to={paths[i + 1]}>Next</Link>}
    </div>
  );
}
function Timeline() {
  return (
    <>
      {lessons.map((l) => (
        <div className="row" key={l.id}>
          <Link to={"/sessions/" + l.id}>
            {l.id}　{l.name}
          </Link>
          <small>
            {data.done.includes("/sessions/" + l.id)
              ? "Completed"
              : l.exerciseIds.length + " exercises"}
          </small>
        </div>
      ))}
    </>
  );
}
function Projects() {
  const [cost, setCost] = useState(200),
    [qty, setQty] = useState(3);
  return (
    <div className="split">
      {projectNames.map((name, i) => (
        <div key={name}>
          <h3>{name}</h3>
          <label>
            {i ? "Units at AED 20" : "Expenses from AED 500"}{" "}
            <input
              type="number"
              min="0"
              step={i ? 1 : 0.01}
              value={i ? qty : cost}
              onChange={(e) =>
                (i ? setQty : setCost)(
                  Math.max(
                    0,
                    i ? Math.floor(+e.target.value) : +e.target.value,
                  ),
                )
              }
            />
          </label>
          <p aria-live="polite">
            {i
              ? "Stock value AED " +
                qty * 20 +
                (qty <= 2 ? " • Restock now" : "")
              : "Remaining AED " + (500 - cost).toFixed(2)}
          </p>
          <Link to={"/projects/" + (i + 1)}>Open project {i + 1}</Link>
        </div>
      ))}
    </div>
  );
}
function Dashboard() {
  return (
    <>
      <div className="stats">
        {[
          [lessons.length, "sessions"],
          [lessons.reduce((s, l) => s + l.minutes, 0) / 60, "guided hours"],
          [tasks.length, "exercises"],
          [projectNames.length, "projects"],
        ].map(([n, k]) => (
          <div key={k}>
            <strong>{n}</strong>
            {k}
          </div>
        ))}
      </div>
      <section>
        <h2>Session timeline</h2>
        <Timeline />
      </section>
      <section>
        <h2>Applied projects</h2>
        <Projects />
      </section>
      <Readiness />
      <Link to="/reading">Explore the reference library</Link>
    </>
  );
}
type Task = (typeof tasks)[number];
function Solution({ t }: { t: Task }) {
  return (
    <>
      <p>Inputs in order</p>
      <pre>{t.inputs}</pre>
      <p>Expected results</p>
      <pre>{t.outputs}</pre>
      <details>
        <summary>Hint 1</summary>
        {t.hint}
      </details>
      <details>
        <summary>Hint 2</summary>
        {t.why.split(". ")[0]}.
      </details>
      <details>
        <summary>Explained solution</summary>
        <pre>{t.solution}</pre>
        {t.why}
      </details>
    </>
  );
}
function Exercise({ t }: { t: Task }) {
  return (
    <>
      <h1>{t.title}</h1>
      <p>
        {t.id} / {t.difficulty} / {t.minutes} minutes
      </p>
      <p>
        Replace None with your calculation. Return the result for each x, then
        test it.
      </p>
      <Editor id={t.id} initial={t.starter} tests={t.tests} />
      <Solution t={t} />
      <Track />
      <Link to={"/sessions/" + t.session}>Session {t.session}</Link>
      <Pager paths={tasks.map((x) => "/exercises/" + x.id)} />
    </>
  );
}
function Debug({ b }: { b: (typeof bugs)[number] }) {
  return (
    <>
      <h2>
        {b.id} / {b.name}
      </h2>
      <p>
        Repair the code to print <code>{JSON.stringify(b.out)}</code>. Inspect
        the last line of any traceback first.
      </p>
      <Editor id={b.id} initial={b.bad} />
      <details>
        <summary>Hint</summary>
        {b.hint}
      </details>
      <details>
        <summary>Repair</summary>
        <pre>{b.good}</pre>
        {b.hint}
      </details>
    </>
  );
}
function Lesson({ l }: { l: (typeof lessons)[number] }) {
  const list = tasks.filter((t) => t.session === l.id);
  return (
    <div className="layout">
      <aside>
        <details open>
          <summary>Lesson outline</summary>
          <Timeline />
        </details>
        <p>
          <Link
            to={
              "/reading/" +
              [
                "01-00",
                "08-00",
                "07-00",
                "10-00",
                "03-00",
                "13-00",
                "14-00",
                "17-00",
              ][+l.id - 1]
            }
          >
            Related reading
          </Link>
        </p>
        <Link to="/visuals">Step through Python</Link>
      </aside>
      <article className="reading">
        <h1>{l.name}</h1>
        <p>{l.objective}</p>
        <small>
          120 minutes / Demo, coding and review in minutes —{" "}
          {l.timing.replaceAll(" ", " / ")}
        </small>
        {l.body.map((a) => (
          <p key={a}>{a}</p>
        ))}
        <h2>Worked examples</h2>
        {[list[0], list[8], list.at(-1)!].map((t) => (
          <div key={t.id}>
            <h3>{t.title}</h3>
            <pre>{t.solution}</pre>
            <p>{t.why}</p>
          </div>
        ))}
        <h2>Predict the output</h2>
        <p>Trace the code first. Change one value and run again.</p>
        {l.inputs && <pre>Sample input queue{"\n" + l.inputs}</pre>}
        <Editor id={"session" + l.id} initial={l.lab} answers={l.inputs} />
        <details>
          <summary>Expected output</summary>
          <pre>{l.output}</pre>
        </details>
        <h3>Common mistake</h3>
        <p>{l.mistake}</p>
        <h2>Guided practice</h2>
        <Link to={"/exercises/" + list[1].id}>{list[1].title}</Link>
        <Debug b={bugs[(+l.id - 1) * 4]} />
        <h2>Five knowledge checks</h2>
        {list.slice(2, 7).map((t) => (
          <details key={t.id}>
            <summary>
              What will this print?<pre>{t.solution}</pre>
            </summary>
            {t.why}
          </details>
        ))}
        <h3>Recap</h3>
        <p>{l.body.map((s) => s.split(". ")[0] + ".").join(" ")}</p>
        <h3>Independent challenge</h3>
        <Link to={"/exercises/" + list.at(-2)!.id}>{list.at(-2)!.title}</Link>
        <p>
          <Link to={"/exercises?session=" + l.id}>All session exercises</Link> /{" "}
          <Link to={"/assessments/quiz" + l.id}>Take the quiz</Link>
        </p>
        <h3>Homework / 60–90 minutes</h3>
        <p>{l.home}</p>
        {outline.some((x) => x.session === l.id) && (
          <details>
            <summary>University supplement for this session</summary>
            <p>
              The essential lessons support today’s demonstration. The others
              are for practice at home and do not extend the session.
            </p>
            {outline
              .filter((x) => x.session === l.id)
              .map((x) => (
                <p key={x.id}>
                  <Link to={"/supplement/" + x.id}>{x.title}</Link>
                  <br />
                  <small>{x.delivery}</small>
                </p>
              ))}
          </details>
        )}
        <Notebook name={"session" + l.id} />
        <Track />
        <Pager paths={lessons.map((x) => "/sessions/" + x.id)} />
      </article>
    </div>
  );
}
function Reading({ id }: { id: string }) {
  const m = mapping.find((x) => x.id === id) || mapping[0],
    page = sources[m.chapter];
  useEffect(() => {
    const selected = document.querySelector<HTMLElement>(
      "aside a[aria-current]",
    );
    if (selected?.parentElement?.parentElement) {
      const outline = selected.parentElement.parentElement;
      outline.scrollTop =
        selected.getBoundingClientRect().top -
        outline.getBoundingClientRect().top -
        80;
    }
  }, [id]);
  return (
    <div className="layout">
      <aside aria-label="Reading outline">
        <Link to="/search">Search all sections</Link>
        {sources.map((s, i) => (
          <details key={s.url} open={m.chapter === i}>
            <summary>{s.sec[0][1]}</summary>
            {mapping
              .filter((x) => x.chapter === i)
              .map((x) => (
                <NavLink key={x.id} to={"/reading/" + x.id}>
                  {x.heading}
                </NavLink>
              ))}
          </details>
        ))}
      </aside>
      <article className="reading">
        <h1>{m.heading}</h1>
        {m.chapter < 20 && (
          <p>
            <Link to={"/book/" + m.id}>Read the full chapter</Link>
          </p>
        )}
        <Link to={"/sessions/" + m.session}>Guided session {m.session}</Link>
        <p style={{ whiteSpace: "pre-line" }}>{m.text}</p>
        <Editor id={"reading-" + m.id} initial={m.code} />
        <Track />
        <Pager paths={mapping.map((x) => "/reading/" + x.id)} />
        <h3>Ahmed Salama lab</h3>
        <Notebook name={m.notebook} />
        {m.chapter > 0 && m.chapter < 20 && (
          <Notebook name={"blank/" + m.notebook} />
        )}
        <h3>Sources</h3>
        <p>
          Allen B. Downey, Think Python, 3rd edition. The original text is
          licensed CC BY-NC-SA 4.0.
        </p>
        <a href={m.source}>Read original</a>
        {page.links?.map(
          (url, i) =>
            url && (
              <p key={url}>
                <a href={url}>Author’s {i ? "blank" : "worked"} Colab</a>
              </p>
            ),
        )}
      </article>
    </div>
  );
}
function Visual({ i }: { i: number }) {
  let t = traces[i];
  const [step, set] = useState(0),
    s = t.steps[step];
  return (
    <>
      <h2>{t.name}</h2>
      <pre>
        {t.code.split("\n").map((l, j) => (
          <div
            key={j}
            style={
              s.line === j + 1
                ? { color: "var(--on-accent)", background: "var(--accent)" }
                : {}
            }
          >
            {j + 1}　{l}
          </div>
        ))}
      </pre>
      <div className="flex">
        <button disabled={!step} onClick={() => set(step - 1)}>
          Back
        </button>
        {step + 1} / {t.steps.length}
        <button
          disabled={step === t.steps.length - 1}
          onClick={() => set(step + 1)}
        >
          Step
        </button>
      </div>
      <p>
        Frame {s.frame} / {s.event === "line" ? "Before line" : s.event}{" "}
        {s.line}
      </p>
      <pre aria-live="polite">{JSON.stringify(s.values, null, 2)}</pre>
      <Link to="/visuals">All visuals</Link>
    </>
  );
}
const assessments = [
  ["diagnostic", "Diagnostic"],
  ...lessons.map((l) => ["quiz" + l.id, l.name]),
  ["midpoint", "Midpoint"],
  ["final", "Final"],
];
function Quiz({ id }: { id: string }) {
  const [attempt, set] = useState<Record<number, string>>({}),
    [result, score] = useState(false);
  let isQuiz = id.startsWith("quiz"),
    mid = id === "midpoint",
    final = id === "final";
  let pool = isQuiz
    ? tasks.filter((t) => t.session === id.slice(-2))
    : mid
      ? tasks.slice(0, 65)
      : tasks;
  const extra = [
    [
      "An item has quantity 2 and reorder level 2. Predict the alert.",
      "print(2 <= 2)",
      "True",
      "The equality case is included.",
    ],
    [
      "A task links to P. Does the record exist?",
      "print('P' in {'X': 4})",
      "False",
      "Membership checks dictionary keys.",
    ],
    [
      "A search normalizes both names.",
      "print('ink' in 'Blue Ink'.casefold())",
      "True",
      "Case folding normalizes Ink to ink.",
    ],
    [
      "How many open tasks remain?",
      "print(['done','open','done'].count('open'))",
      "1",
      "Only the second task remains open.",
    ],
    [
      "What type does JSON restore?",
      "import json\nprint(type(json.loads('[1]')).__name__)",
      "list",
      "A JSON array becomes a Python list.",
    ],
  ];
  const questions = Array.from(
    { length: mid ? 20 : final ? 30 : 15 },
    (_, i) =>
      isQuiz && i >= pool.length
        ? {
            ...pool[0],
            title: extra[i - pool.length][0],
            solution: extra[i - pool.length][1],
            expected: extra[i - pool.length][2],
            why: extra[i - pool.length][3],
          }
        : pool[(isQuiz ? i : i * 7 + (final ? 2 : mid ? 1 : 0)) % pool.length],
  );
  const right = (t: Task, _i: number) => t.expected;
  const percent = Math.round(
    (100 * questions.filter((t, i) => attempt[i] === right(t, i)).length) /
      questions.length,
  );
  return (
    <>
      <p>
        Self-assessment target 70%. Predict the printed result, including case
        and spaces. Practice answers are visible in this static app.
      </p>
      {questions.map((t, i) => (
        <div key={i}>
          <h3>
            {i + 1}. {t.title}
          </h3>
          <pre>{t.solution}</pre>
          <label>
            Output{" "}
            <input
              value={attempt[i] || ""}
              disabled={result}
              onChange={(e) => set({ ...attempt, [i]: e.target.value })}
            />
          </label>
          {result && (
            <p>
              {right(t, i) === attempt[i]
                ? "Correct"
                : "Review " + t.title + " — " + right(t, i)}
              . {t.why}
            </p>
          )}
        </div>
      ))}
      <section>
        {result ? (
          <>
            <h2>{percent}%</h2>
            <button
              onClick={() => {
                set({});
                score(false);

                window.scrollTo(0, 0);
              }}
            >
              Retake
            </button>
          </>
        ) : (
          <button
            className="primary"
            onClick={() => {
              score(true);
              update({ scores: { ...data.scores, [id]: percent } });
            }}
          >
            Check answers
          </button>
        )}
      </section>
      {(mid || final) && (
        <>
          <h2>Practical tasks</h2>
          <p>
            Give each task one point for the correct result and one for
            explaining why it works. Divide points earned by points possible and
            enter the percentage on Progress.
          </p>
          {[
            ...pool
              .slice(final ? 107 : 48, final ? 112 : 51)
              .map((t) => ["exercises", t.id, t.title]),
            ...bugs
              .slice(final ? 27 : 10, final ? 30 : 12)
              .map((b) => ["debugging", b.id, b.name]),
          ].map(([r, k, title]) => (
            <p key={k}>
              <Link to={"/" + r + "/" + k}>
                {k} / {title}
              </Link>
            </p>
          ))}
        </>
      )}
    </>
  );
}

function Progress() {
  const [msg, say] = useState("");
  const grades = assessments.slice(1).map(([k]) => data.scores[k] ?? 0);
  const knowledge = grades.reduce((s, v) => s + v, 0) / grades.length;
  return (
    <>
      <p>
        Progress stays on this device. Export before changing browsers or
        domains.
      </p>
      <h2>
        {lessons.filter((l) => data.done.includes("/sessions/" + l.id)).length}{" "}
        of 8 sessions
      </h2>
      <Timeline />
      <h3>Bookmarks</h3>
      {data.marks.length
        ? data.marks.map((p) => (
            <p key={p}>
              <Link to={p}>{p}</Link>
            </p>
          ))
        : "Use Bookmark in a lesson to save it here."}
      <h3>Self-assessment</h3>
      <p>
        Knowledge {knowledge.toFixed(1)}% (25% weight). The diagnostic is
        ungraded. Missing quizzes count as zero. Rate practical work and
        projects against the rubrics.
      </p>
      {["Practical work (25%)", "Tracker (20%)", "Manager (30%)"].map(
        (s, i) => (
          <p key={s}>
            <label>
              {s}{" "}
              <input
                type="number"
                min={0}
                max={100}
                value={data.scores[i] ?? 0}
                onChange={(e) =>
                  update({
                    scores: {
                      ...data.scores,
                      [i]: Math.max(0, Math.min(+e.target.value, 100)),
                    },
                  })
                }
              />
            </label>
          </p>
        ),
      )}
      <p>
        Weighted score{" "}
        {Math.round(
          knowledge * 0.25 +
            (data.scores[0] || 0) * 0.25 +
            (data.scores[1] || 0) * 0.2 +
            (data.scores[2] || 0) * 0.3,
        )}
        % / target 70%
      </p>
      <div className="flex">
        <button
          onClick={() =>
            save(
              "progress.json",
              JSON.stringify({
                ...data,
                exam: exam.get(),
                reading: mapping
                  .filter((m) => data.done.includes("/reading/" + m.id))
                  .map((m) => m.id),
              }),
            )
          }
        >
          Export progress
        </button>
        <label>
          Import progress{" "}
          <input
            type="file"
            accept=".json"
            onChange={async (e) => {
              try {
                const raw = await e.target.files![0].text();
                const next = parse(raw);
                // Backups made before the exam area existed have no exam data.
                const saved = JSON.parse(raw).exam;
                const results = saved ? exam.validate(saved) : null;
                if (confirm("Replace local progress?")) {
                  update(next);
                  if (results) exam.put(results);
                  say("Imported.");
                }
              } catch {
                say("Invalid backup. No changes made.");
              }
            }}
          />
        </label>
        <button
          onClick={() => {
            if (confirm("Erase all course progress and drafts?")) {
              update(empty);
              exam.put(exam.blank());
              say("Reset.");
            }
          }}
        >
          Reset progress
        </button>
      </div>
      <p role="status">{msg}</p>
      <Readiness />
    </>
  );
}
function Search() {
  let [q, set] = useState("");
  const [extra, add] = useState<string[][]>([]);
  useEffect(() => {
    let live = true;
    import("./exam/search").then((m) => live && add(m.rows));
    return () => {
      live = false;
    };
  }, []);
  let index = [
    ...bookChapters
      .flat()
      .map((s) => [
        "book/" + s.key,
        s.title,
        s.before + " " + s.after + " " + s.code,
      ]),
    ...lessons.map((l) => [
      "sessions/" + l.id,
      l.name,
      l.body.join(" ") + l.lab,
    ]),
    ...tasks.map((t) => ["exercises/" + t.id, t.title, t.solution]),
    ...bugs.map((b) => ["debugging/" + b.id, b.name, b.failure + b.bad]),
    ...mapping.map((m) => ["reading/" + m.id, m.heading, m.text + m.code]),
    ...optional.map((o, i) => ["optional/" + (i + 1), o.name, o.text + o.code]),
    ...extra,
  ];
  let results = index.filter((a) =>
    a.join(" ").toLowerCase().includes(q.toLowerCase()),
  );
  return (
    <>
      <input
        autoFocus
        type="search"
        aria-label="Search course"
        placeholder="Try ValueError or stock"
        value={q}
        onChange={(e) => set(e.target.value)}
      />
      <p>
        {results.length} results. Press Ctrl or Command + K to return to search.
      </p>
      {results.map(([path, title]) => (
        <div className="row" key={path + title}>
          <Link to={"/" + path}>{title}</Link>
          <small>{path}</small>
        </div>
      ))}
    </>
  );
}
function Downloads() {
  return (
    <>
      {[
        "workbook.pdf",
        "cheat-sheet.pdf",
        "shortcuts.pdf",
        "debugging-checklist.pdf",
        "revision.pdf",
        "homework.zip",
        "fixtures.zip",
        "debugging.zip",
        ...lessons.map((l) => "session" + l.id + ".zip"),
        ...["tracker", "manager"].flatMap((k) =>
          ["starter", "milestones", "broken", "solution"].map(
            (x) => k + "-" + x + ".zip",
          ),
        ),
      ].map((name) => (
        <div className="row" key={name}>
          <a download href={download(name)}>
            {name}
          </a>
        </div>
      ))}
      <Link to="/notebooks">Notebook downloads</Link>
    </>
  );
}
function Project({ i }: { i: number }) {
  let k = i ? "manager" : "tracker";
  return (
    <>
      <h2>{projectNames[i]}</h2>
      <p>
        {i
          ? "Enter three pens at AED 20, reduce to one and flag stock at two. Add a restock task, reload and complete it."
          : "Set a monthly limit of AED 500. Add 125.50 and 74.50. Reload to verify AED 300 remains. Add 301 and check the AED 1 warning."}
      </p>
      <p>
        Extract one archive into a new folder. Run <code>python main.py</code>{" "}
        locally. Read the rubric in README.md and run{" "}
        <code>python -m unittest</code> in the solution.
      </p>
      {["starter", "milestones", "broken", "solution"].map((x) => (
        <p key={x}>
          <a href={download(k + "-" + x + ".zip")}>Download {x} ZIP</a>
        </p>
      ))}
      <Notebook name={"project0" + (i + 1)} />
      <h3>Exam concepts in this project</h3>
      <p>
        Open <code>prompts.py</code> in the solution. <code>ask</code> is a{" "}
        <Link to="/supplement/A-7">validation loop</Link> with a retry limit and
        a cancel word. <code>counter</code> keeps a total in an{" "}
        <Link to="/supplement/B-5">enclosing scope</Link> instead of a global
        variable. <code>storage.py</code> shows{" "}
        <Link to="/supplement/D-9">safe saving</Link>, and{" "}
        <code>test_prompts.py</code> shows{" "}
        <Link to="/supplement/T-1">tests for bad input</Link>.
      </p>
      <h3>Practice the central rule</h3>
      <Editor id={k} initial={i ? lessons[7].lab : lessons[4].lab} />
      <Track />
    </>
  );
}
function Screen() {
  const { pathname, search } = useLocation(),
    go = useNavigate(),
    [, r, id] = pathname.split("/");
  useEffect(() => {
    function shortcut(e: KeyboardEvent) {
      if ((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === "k") {
        e.preventDefault();
        go("/search");
      }
    }
    window.addEventListener("keydown", shortcut);
    return () => window.removeEventListener("keydown", shortcut);
  }, [go]);
  const session = new URLSearchParams(search).get("session");
  let l = lessons.find((x) => x.id === id),
    t = tasks.find((x) => x.id === id),
    b = bugs.find((x) => x.id === id),
    o = optional[+id - 1];
  if (!r || r === "dashboard")
    return (
      <>
        <Home />
        <Dashboard />
      </>
    );
  if (r === "sessions" && l) return <Lesson l={l} />;
  if (pathname === "/reading") return <Navigate replace to="/reading/00-00" />;
  if (r === "reading") return <Reading id={id} />;
  if (r === "exercises" && t) return <Exercise t={t} />;
  if (examAreas.includes(r))
    return (
      <React.Suspense fallback={<p role="status">Loading…</p>}>
        <Exam path={pathname} done={data.done} Editor={Editor} Track={Track} />
      </React.Suspense>
    );
  function content() {
    switch (r) {
      case "curriculum":
        return (
          <>
            <Timeline />
            <h2>University supplement</h2>
            <p>
              Lessons on loop control, scope, exceptions, files and testing,
              with 90 more exercises.
            </p>
            <p className="flex">
              <Link to="/supplement">Supplementary lessons</Link>
              <Link to="/exam-preparation/syllabus">Syllabus checklist</Link>
              <Link to="/exam-preparation">Exam Preparation</Link>
              <Link to="/tracer">Python Code Tracer</Link>
            </p>
            <h2>Study tools</h2>
            <Menu />
          </>
        );
      case "playground":
        return (
          <>
            <p>
              Python runs in a temporary workspace. Files disappear after each
              run. Add answers in editor settings before running input().
            </p>
            <Editor id="playground" />
            <Track />
          </>
        );
      case "projects":
        return id === "1" || id === "2" ? (
          <Project i={+id - 1} />
        ) : (
          <Projects />
        );
      case "exercises":
        return (
          <>
            <label>
              Session{" "}
              <select
                value={session || ""}
                onChange={(e) => go("/exercises?session=" + e.target.value)}
              >
                <option value="">All</option>
                {lessons.map((l) => (
                  <option key={l.id} value={l.id}>
                    {l.name}
                  </option>
                ))}
              </select>
            </label>
            {tasks
              .filter((t) => !session || t.session === session)
              .map((t) => (
                <div className="row" key={t.id}>
                  <Link to={"/exercises/" + t.id}>
                    {t.id} / {t.title}
                  </Link>
                  <small>
                    {t.difficulty} / {t.minutes} min
                  </small>
                </div>
              ))}
          </>
        );
      case "debugging":
        return b ? (
          <>
            <Debug b={b} />
            <Track />
            <Pager paths={bugs.map((b) => "/debugging/" + b.id)} />
          </>
        ) : (
          <>
            {bugs.map((b) => (
              <p key={b.id}>
                <Link to={"/debugging/" + b.id}>
                  {b.id} / {b.name}
                </Link>
              </p>
            ))}
          </>
        );
      case "homework":
        return (
          <>
            {lessons.map((l) => (
              <div key={l.id}>
                <h3>{l.name}</h3>
                <p>{l.home}</p>
                <a href={download("session" + l.id + ".zip")}>Starter pack</a>
              </div>
            ))}
          </>
        );
      case "assessments":
        return assessments.some(([a]) => a === id) ? (
          <Quiz id={id} />
        ) : (
          <>
            {assessments.map(([a, name]) => (
              <div className="row" key={a}>
                <Link to={"/assessments/" + a}>{name}</Link>
                {data.scores[a] != null && data.scores[a] + "%"}
              </div>
            ))}
          </>
        );
      case "visuals":
        return traces[+id - 1] ? (
          <Visual i={+id - 1} />
        ) : (
          <>
            {traces.map((t, i) => (
              <p key={i}>
                <Link to={"/visuals/" + (i + 1)}>{t.name}</Link>
              </p>
            ))}
          </>
        );
      case "optional":
        return o ? (
          <>
            <h2>{o.name}</h2>
            <p>{o.text}</p>
            <p>{o.task}</p>
            <Editor initial={"# " + o.task + "\n"} id={"module" + id} />
            <details>
              <summary>Worked example</summary>
              <pre>{o.code + "\n\n" + o.out}</pre>
            </details>
            <Track />
          </>
        ) : (
          <>
            {optional.map((o, i) => (
              <p key={i}>
                <Link to={"/optional/" + (i + 1)}>{o.name}</Link>
              </p>
            ))}
          </>
        );
      case "glossary":
        return (
          <>
            {mapping
              .filter(
                (m) =>
                  m.chapter > 0 &&
                  m.chapter < 19 &&
                  !/(exercise|glossary|virtual assistant)/i.test(m.heading),
              )
              .sort((a, b) =>
                a.heading.localeCompare(b.heading, "en", { numeric: true }),
              )
              .map((m) => (
                <details key={m.id}>
                  <summary>{m.heading}</summary>
                  {m.text} <Link to={"/reading/" + m.id}>Practice</Link>
                </details>
              ))}
          </>
        );
      case "downloads":
        return <Downloads />;
      case "notebooks":
        return (
          <>
            <ColabInfo />
            <p>
              <Link to="/supplement/notebooks">
                Supplementary and exam preparation notebooks
              </Link>
            </p>
            {lessons.map((l) => (
              <Notebook key={l.id} name={"session" + l.id} />
            ))}
            <Notebook name="project01" />
            <Notebook name="project02" />
            {sources.slice(1, 20).map((s, i) => (
              <section key={i}>
                <h3>{s.sec[0][1]}</h3>
                <Notebook name={"chap" + pad(i + 1)} />
                <Notebook name={"blank/chap" + pad(i + 1)} />
                <Link to={"/reading/" + pad(i + 1) + "-00"}>
                  Allen B. Downey’s editions
                </Link>
              </section>
            ))}
          </>
        );
      case "search":
        return <Search />;
      case "progress":
        return <Progress />;
      default:
        return <Link to="/">Return to course home</Link>;
    }
  }
  return (
    <>
      <h1>{r[0].toUpperCase() + r.slice(1)}</h1>
      {content()}
    </>
  );
}
function Menu() {
  return (
    <div className="flex">
      {tools.map((x) => (
        <Link key={x} to={"/" + x.toLowerCase()}>
          {x}
        </Link>
      ))}
    </div>
  );
}

import React, { lazy, Suspense, useState, type ComponentType } from "react";
import { Link, Navigate } from "react-router-dom";
import { retry } from "../Recover";
import { Command, Source, Text } from "./Code";
import { bank, diagnostic, practice, sets, syllabus } from "./data";
import lessons from "./lessons.json";
import { Practice, QuestionList } from "./Question";
import { Readiness } from "./Readiness";
import { analyse, band, useExam } from "./store";
import { Exceptions, FileLab, Tracer, Widget } from "./Tools";
import "./exam.css";

const MockExam = lazy(() =>
  retry(() => import("./Mock")).then((m) => ({ default: m.MockExam })),
);
const Structured = lazy(() => retry(() => import("./Structured")));
export type Props = {
  path: string;
  done: string[];
  Editor: ComponentType<{ id: string; initial?: string; answers?: string }>;
  Track: ComponentType<{ route?: string }>;
};
const repo =
  "https://colab.research.google.com/github/AhmedSAAhmed/PYTHON_FUNDAMENTALS_-_APPLIED_PROJECTS/blob/main/notebooks/";
const file = (name: string) => import.meta.env.BASE_URL + "notebooks/" + name;
const solved = (name: string) => name.replace("/", "/solutions/");
export function Notebooks({ name }: { name: string }) {
  if (!name.includes("/"))
    return (
      <div className="flex">
        <a href={repo + name + ".ipynb"}>Open in Google Colab</a>
        <a download href={file(name + ".ipynb")}>
          Download notebook
        </a>
      </div>
    );
  return (
    <div className="flex">
      <a href={repo + name + ".ipynb"}>
        Open practice notebook in Google Colab
      </a>
      <a href={repo + solved(name) + ".ipynb"}>
        Open solution notebook in Google Colab
      </a>
      <a download href={file(name + ".ipynb")}>
        Download notebook
      </a>
      <a download href={file(solved(name) + ".ipynb")}>
        Download solution notebook
      </a>
      <a download href={file(name + ".py")}>
        Download Python file
      </a>
    </div>
  );
}
const modules = {
  K: "Your Python toolkit",
  E: "Python data types",
  G: "Data structures: the next step",
  A: "While loops and loop control",
  B: "Variable scope and functions",
  C: "Exceptions and error handling",
  D: "Practical file handling",
  T: "Testing and tracing",
  P: "Go further: from beginner to intermediate",
};
const groups: Record<string, string> = {
  K: "Python toolkit",
  E: "Data types",
  G: "Data structures",
  P: "Go further",
  A: "Loops",
  B: "Scope and functions",
  C: "Exceptions",
  D: "Files",
};
type Lesson = (typeof lessons.lessons)[number];
type Block = {
  t: string;
  text?: string;
  items?: string[];
  name?: string;
  kind?: string;
  code?: string;
  output?: string;
  answers?: string;
  win?: string[];
  mac?: string[];
  out?: string;
};
function Example({
  b,
  id,
  Editor,
}: {
  b: Block;
  id: string;
  Editor: Props["Editor"];
}) {
  const [edit, set] = useState(false);
  if (b.kind === "show") return <pre>{b.code}</pre>;
  // These need Colab or a computer with the packages installed.
  if (b.kind === "colab" || b.kind === "pkg")
    return (
      <div className="lesson-example">
        <small>
          {b.kind === "colab"
            ? "In a Google Colab cell"
            : "Python with this package installed"}
        </small>
        <pre>{b.code}</pre>
        {b.output && <pre className="result">{b.output}</pre>}
      </div>
    );
  return (
    <div className="lesson-example">
      {edit ? (
        <Editor id={id} initial={b.code} answers={b.answers || ""} />
      ) : (
        <>
          <Source code={b.code!} />
          {b.answers && (
            <p>
              <small>Sample answers: {b.answers.split("\n").join(", ")}</small>
            </p>
          )}
          <pre className={b.kind === "run" ? "result" : "result error"}>
            {b.output}
          </pre>
        </>
      )}
      <div className="flex">
        <button onClick={() => set(!edit)}>
          {edit ? "Close editor" : "Try it"}
        </button>
        <Link
          to={
            "/tracer?code=" +
            encodeURIComponent(b.code!) +
            (b.answers ? "&input=" + encodeURIComponent(b.answers) : "")
          }
        >
          Step through
        </Link>
      </div>
    </div>
  );
}
/** Readable names for the reading list. */
function sourceName(u: string) {
  if (u.startsWith("https://docs.python.org"))
    return "Python documentation: " + u.split("/").slice(-2).join(" / ");
  const known: [string, string][] = [
    [
      "fluentpython",
      "Fluent Python, 2nd edition, by Luciano Ramalho (recommended book)",
    ],
    ["learn.microsoft", "Microsoft: Windows Terminal"],
    ["developer.mozilla", "MDN: Command line crash course"],
    ["missing.csail", "MIT: The Missing Semester (free course)"],
    [
      "code.visualstudio.com/docs/python/debugging",
      "VS Code: Debugging Python",
    ],
    ["code.visualstudio", "VS Code: Python tutorial"],
    ["codelabs.developers", "Google: Getting started with Antigravity IDE"],
    ["antigravity.google", "Google Antigravity downloads"],
    ["packaging.python", "Python Packaging User Guide"],
    ["pip.pypa", "pip: Getting started"],
    ["pypi.org", "PyPI, the Python Package Index"],
    ["requests.", "requests documentation"],
    ["pandas.", "pandas: 10 minutes to pandas"],
    ["matplotlib.", "matplotlib: Quick start"],
    ["numpy.", "NumPy: Absolute beginners"],
    ["openpyxl", "openpyxl documentation"],
    ["pytest", "pytest: Get started"],
    ["git-scm", "Pro Git (free book)"],
    ["docs.github", "GitHub: Hello World"],
    ["peps.python", "PEP 8: Style guide for Python code"],
    ["ruff", "Ruff documentation"],
  ];
  return known.find(([part]) => u.includes(part))?.[1] || u;
}
function LessonPage({ l, Editor, Track }: { l: Lesson } & Props) {
  const list = lessons.lessons,
    i = list.indexOf(l),
    next = list[i + 1],
    before = list[i - 1];
  const letter = l.id[0] as keyof typeof modules;
  const pool = groups[letter]
    ? practice.filter((q) => q.group === groups[letter])
    : bank.filter((q) => q.req === l.req);
  // Newer modules tie each exercise to one lesson. Older ones share a topic.
  const same = pool.filter((q) =>
    "KEGP".includes(letter)
      ? q.lesson === "/supplement/" + l.id
      : q.req === l.req,
  );
  const related = (same.length ? same : pool).slice(0, 8);
  return (
    <div className="layout">
      <aside aria-label="Module lessons">
        <Link to="/supplement">All supplementary lessons</Link>
        <strong>{modules[letter]}</strong>
        {list
          .filter((x) => x.id[0] === letter)
          .map((x) => (
            <Link
              key={x.id}
              to={"/supplement/" + x.id}
              aria-current={x === l ? "page" : undefined}
            >
              {x.id.replace("-", ".")} {x.title}
            </Link>
          ))}
        <Link to={`/book/${String(l.chapter).padStart(2, "0")}-00`}>
          Chapter {l.chapter} in the book
        </Link>
      </aside>
      <article className="lesson">
        <h1>{l.title}</h1>
        <p>
          <small>
            Supplement {l.id.replace("-", ".")} / {l.delivery} / about{" "}
            {l.minutes} minutes of study
          </small>
        </p>
        {(l.blocks as Block[]).map((b, n) =>
          b.t === "h" ? (
            <h2 key={n}>
              <Text>{b.text!}</Text>
            </h2>
          ) : b.t === "ul" ? (
            <ul key={n}>
              {b.items!.map((x) => (
                <li key={x}>
                  <Text>{x}</Text>
                </li>
              ))}
            </ul>
          ) : b.t === "cmd" ? (
            <Command key={n} win={b.win!} mac={b.mac!} out={b.out!} />
          ) : b.t === "widget" ? (
            <Widget key={n} name={b.name!} />
          ) : b.t === "code" ? (
            <Example key={n} b={b} id={`sup-${l.id}-${n}`} Editor={Editor} />
          ) : (
            <p key={n}>
              <Text>{b.text!}</Text>
            </p>
          ),
        )}
        <h2>Common mistake</h2>
        <p>
          <Text>{l.mistake}</Text>
        </p>
        <h2>Check yourself</h2>
        <p>
          <Text>{l.check[0]}</Text>
        </p>
        <details>
          <summary>Show the answer</summary>
          <p>
            <Text>{l.check[1]}</Text>
          </p>
        </details>
        <h2>Practice</h2>
        {related.map((q) => (
          <div className="row" key={q.id}>
            <Link
              to={
                (groups[letter] ? "/practice/" : "/exam-preparation/q/") + q.id
              }
            >
              {q.id} / {q.title}
            </Link>
            <small>{q.difficulty}</small>
          </div>
        ))}
        <p>
          <Link to={groups[letter] ? "/practice" : "/exam-preparation"}>
            All practice exercises
          </Link>
        </p>
        <h2>Notebooks</h2>
        <Notebooks name={l.notebook} />
        <Published />
        <h2>Further reading</h2>
        <ul>
          {l.reading.map((u) => (
            <li key={u}>
              <a href={u}>{sourceName(u)}</a>
            </li>
          ))}
        </ul>
        <Track />
        <div className="row">
          {before && (
            <Link to={"/supplement/" + before.id}>
              Previous: {before.title}
            </Link>
          )}
          {next && (
            <Link to={"/supplement/" + next.id}>Next: {next.title}</Link>
          )}
        </div>
      </article>
    </div>
  );
}
function Published() {
  return (
    <p>
      <small>
        In Colab, choose File → Save a copy in Drive to keep your work. A Google
        account is needed.
      </small>
    </p>
  );
}
/** Suggested order. Each step names the modules that belong to it. */
const guide = [
  {
    when: "Start here",
    advice:
      "Before Session 1. Install Python, learn eight commands and set up your editor. Lessons 1 to 3 are enough to begin.",
    parts: ["K"],
  },
  {
    when: "With the course",
    advice:
      "After the matching session. Each group turns a short introduction into full practice.",
    parts: ["A", "B", "C", "D"],
  },
  {
    when: "Before an exam",
    advice:
      "When you revise. Bring the types together and practise tracing, then open Exam Preparation.",
    parts: ["E", "T"],
  },
  {
    when: "After the course",
    advice:
      "When the basics feel easy. These lessons take you from beginner to intermediate.",
    parts: ["G", "P"],
  },
] as const;
const follows: Record<string, string> = {
  A: "after Session 3",
  B: "after Session 5",
  C: "after Session 6",
  D: "after Session 6",
};
function Supplement({ done }: { done: string[] }) {
  const inModule = (k: string) => lessons.lessons.filter((l) => l.id[0] === k);
  const finished = (k: string) =>
    inModule(k).filter((l) => done.includes("/supplement/" + l.id)).length;
  const next = guide
    .flatMap((g) => g.parts.flatMap((k) => inModule(k)))
    .find((l) => !done.includes("/supplement/" + l.id));
  return (
    <>
      <h1>Supplementary lessons</h1>
      <p>
        The book and the eight sessions are the main course. These lessons add
        to it. You do not need all of them, and you do not need them all now.
      </p>
      <section className="tight" aria-label="Where do I start?">
        <h2>Where do I start?</h2>
        <ol className="guide">
          {guide.map((g) => (
            <li key={g.when}>
              <strong>{g.when}</strong>
              <p>{g.advice}</p>
              <div className="flex">
                {g.parts.map((k) => (
                  <button
                    key={k}
                    onClick={() => {
                      const target = document.getElementById("module-" + k);
                      target?.scrollIntoView();
                      target?.focus({ preventScroll: true });
                    }}
                  >
                    {modules[k]}
                    {follows[k] && <small> {follows[k]}</small>}
                  </button>
                ))}
              </div>
            </li>
          ))}
        </ol>
        {next && (
          <p>
            <Link className="button primary" to={"/supplement/" + next.id}>
              {done.some((d) => d.startsWith("/supplement/"))
                ? "Continue: "
                : "Start: "}
              {next.title}
            </Link>
          </p>
        )}
      </section>
      {guide.flatMap((g) =>
        g.parts.map((k) => (
          <section key={k}>
            <h2 id={"module-" + k} tabIndex={-1}>
              {modules[k]}
            </h2>
            <p>
              <strong>{g.when}</strong>
              {follows[k] && ", " + follows[k]}. {finished(k)} of{" "}
              {inModule(k).length} lessons completed.
            </p>
            {inModule(k).map((l) => (
              <div className="row" key={l.id}>
                <Link to={"/supplement/" + l.id}>
                  {l.id.replace("-", ".")} {l.title}
                </Link>
                <small>
                  {l.delivery}
                  {done.includes("/supplement/" + l.id) && " / Completed"}
                </small>
              </div>
            ))}
          </section>
        )),
      )}
      <p className="flex">
        <Link to="/exam-preparation">Exam Preparation</Link>
        <Link to="/practice">{practice.length} practice exercises</Link>
        <Link to="/tracer">Python Code Tracer</Link>
        <Link to="/exceptions">Exception reference</Link>
        <Link to="/file-lab">File laboratory</Link>
        <Link to="/supplement/notebooks">Notebooks</Link>
      </p>
    </>
  );
}
const examBooks = [
  ["01_predict_the_output", "Predict the output"],
  ["02_identify_errors", "Identify errors"],
  ["03_fix_the_code", "Fix the code"],
  ["04_complete_the_code", "Complete the code"],
  ["05_write_functions", "Write functions"],
  ["06_programming_problems", "Programming problems"],
  ["07_oop_practice", "Object-oriented practice"],
  ["08_files_and_exceptions", "Files and exceptions"],
  ["09_mock_exam_1", "Mock exam 1"],
  ["10_mock_exam_2", "Mock exam 2"],
  ["11_mock_exam_3", "Mock exam 3"],
  ["12_structured_questions", "Structured questions"],
];
function NotebookIndex() {
  const mine = [...new Set(lessons.lessons.map((l) => l.notebook))].sort();
  const label = (n: string) =>
    n
      .split("/")[1]
      .slice(3)
      .replaceAll("_", " ")
      .replace("csv", "CSV")
      .replace("json", "JSON")
      .replace("legb", "LEGB");
  return (
    <>
      <h1>Supplementary notebooks</h1>
      <Published />
      {[
        ["toolkit/", "Your Python toolkit"],
        ["supplementary/", "Supplementary modules"],
        ["go-further/", "Go further: from beginner to intermediate"],
      ].map(([folder, heading]) => (
        <React.Fragment key={folder}>
          <h2>{heading}</h2>
          {mine
            .filter((n) => n.startsWith(folder))
            .map((n) => (
              <section key={n} className="tight">
                <h3>{label(n)[0].toUpperCase() + label(n).slice(1)}</h3>
                <Notebooks name={n} />
              </section>
            ))}
        </React.Fragment>
      ))}
      <h2>Exam preparation</h2>
      {examBooks.map(([n, title]) => (
        <section key={n} className="tight">
          <h3>{title}</h3>
          <Notebooks name={"exam-preparation/" + n} />
        </section>
      ))}
    </>
  );
}
function Overview() {
  return (
    <>
      <h1>Exam Preparation</h1>
      <p>
        Prepare for an introductory university Python examination. Start with
        the diagnostic, practise the question types you find hard, and then sit
        a timed paper. Scores here are practice scores and stay in this browser.
      </p>
      <div className="cards">
        {[
          [
            "diagnostic",
            "Diagnostic assessment",
            "12 short questions across six areas.",
          ],
          [
            "topics",
            "Topic-based practice",
            "Choose any item of the syllabus.",
          ],
          ...sets.map(([path, name, id]) => [
            path,
            name,
            bank.filter((q) => q.id[0] === id).length +
              " questions with explained answers.",
          ]),
          [
            "structured",
            "Structured questions",
            "16 longer questions with parts at Pass, Merit and Distinction level.",
          ],
          [
            "mocks",
            "Timed mock examinations",
            "Three papers of 60, 90 and 120 minutes.",
          ],
          [
            "readiness",
            "Performance and revision",
            "Your accuracy, repeated mistakes and what to study next.",
          ],
          [
            "syllabus",
            "Syllabus checklist",
            "40 requirements with lessons, practice and your progress.",
          ],
        ].map(([path, name, text]) => (
          <Link key={path} to={"/exam-preparation/" + path} className="card">
            <strong>{name}</strong>
            <span>{text}</span>
          </Link>
        ))}
      </div>
      <p className="flex">
        <Link to="/tracer">Python Code Tracer</Link>
        <Link to="/supplement">Supplementary lessons</Link>
        <Link to="/practice">Practice exercises</Link>
        <Link to="/supplement/notebooks">Notebooks</Link>
      </p>
      <Readiness />
      <h2>Further reading</h2>
      <p>
        <a href="https://docs.python.org/3/tutorial/">The Python tutorial</a> /{" "}
        <a href="https://cs50.harvard.edu/python/">CS50 Python</a> /{" "}
        <a href="https://ocw.mit.edu/">MIT OpenCourseWare</a>. These are
        independent resources. No university has reviewed or endorsed this
        course.
      </p>
    </>
  );
}
function Diagnostic() {
  const { attempts } = useExam(),
    latest = new Map(attempts.map((a) => [a.q, a.ok]));
  const answered = diagnostic.filter((q) => latest.has(q.id));
  const areas = [...new Set(diagnostic.map((q) => q.topic))];
  return (
    <>
      <h1>Diagnostic assessment</h1>
      <p>
        Answer each question before you study. Two come from each teaching area.
        Do not run the code first.
      </p>
      {diagnostic.map((q, i) => (
        <div className="row" key={q.id}>
          <Link to={"/exam-preparation/diagnostic/" + q.id}>
            {i + 1}. {q.title}
          </Link>
          <small>
            {q.topic}
            {latest.has(q.id) &&
              (latest.get(q.id) === 1 ? " / Correct" : " / Try again")}
          </small>
        </div>
      ))}
      <h2>Your starting point</h2>
      {answered.length < diagnostic.length ? (
        <p>
          {answered.length} of {diagnostic.length} answered. Suggestions appear
          when all are complete.
        </p>
      ) : (
        areas.map((a) => {
          const mine = diagnostic.filter((q) => q.topic === a),
            right = mine.filter((q) => latest.get(q.id) === 1).length,
            weak = mine.find((q) => latest.get(q.id) !== 1);
          return (
            <div className="row" key={a}>
              <span>
                {a}: {right} of {mine.length}
              </span>
              {weak ? (
                <Link to={weak.lesson}>
                  Start with {weak.subtopic.toLowerCase()}
                </Link>
              ) : (
                <span>Move on to exam questions</span>
              )}
            </div>
          );
        })
      )}
    </>
  );
}
function Syllabus({ done }: { done: string[] }) {
  const { attempts } = useExam(),
    a = analyse(attempts, syllabus);
  const lessonDone = (route: string) => {
    const [, area, id] = route.split("/");
    return (
      done.includes(route) ||
      (area === "book" && done.includes("/book/" + id.slice(0, 2) + "-00"))
    );
  };
  const exam: Record<number, string[]> = {
    35: ["P"],
    36: ["I", "K"],
    37: ["C"],
    38: ["W"],
    39: ["R"],
    40: ["mock"],
  };
  const performance = (id: number) => {
    if (id < 35) return a.topic.get(id);
    const kinds = exam[id].filter((k) => a.kindCounts[k]),
      count = kinds.reduce((s, k) => s + a.kindCounts[k], 0);
    return count
      ? {
          count,
          score: Math.round(
            kinds.reduce((s, k) => s + a.kinds[k] * a.kindCounts[k], 0) / count,
          ),
        }
      : undefined;
  };
  const rows = syllabus.map((s) => {
    const p = performance(s.id),
      read = lessonDone(s.lesson);
    return {
      s,
      p,
      read,
      mastered: read && !!p && p.count >= 2 && p.score >= 70,
    };
  });
  const read = rows.filter((r) => r.read).length,
    mastered = rows.filter((r) => r.mastered).length;
  const share = (n: number) => Math.round((100 * n) / rows.length);
  return (
    <>
      <h1>University syllabus checklist</h1>
      <dl className="facts">
        <div>
          <dt>Content available</dt>
          <dd>{rows.length} of 40</dd>
        </div>
        <div>
          <dt>Lessons you completed</dt>
          <dd>
            {read} of {rows.length} ({share(read)}%)
          </dd>
        </div>
        <div>
          <dt>Topics you mastered</dt>
          <dd>
            {mastered} of {rows.length} ({share(mastered)}%)
          </dd>
        </div>
      </dl>
      <p>
        Content available means that the lesson and practice exist. Mastered
        means that you marked the lesson complete and scored at least 70% on two
        or more questions. Mark lessons complete at the end of each lesson or
        chapter.
      </p>
      {[...new Set(syllabus.map((s) => s.category))].map((c) => (
        <section key={c} className="tight">
          <h2>{c}</h2>
          {rows
            .filter((r) => r.s.category === c)
            .map(({ s, p, read, mastered }) => (
              <details key={s.id}>
                <summary>
                  {s.id}. {s.name}{" "}
                  <small>
                    {mastered
                      ? "Mastered"
                      : read
                        ? "Lesson completed"
                        : p
                          ? "In progress"
                          : "Not started"}
                  </small>
                </summary>
                <ul>
                  <li>
                    <Link to={s.lesson}>Lesson</Link>
                  </li>
                  <li>
                    <a href={s.reading}>Recommended reading</a>
                  </li>
                  <li>
                    <Link to={s.interactive}>Interactive example</Link>
                  </li>
                  <li>
                    <Link to={s.exercise}>Practice exercise</Link>
                  </li>
                  <li>
                    <Link to={s.question}>Assessment question</Link>
                    {s.id < 35 && (
                      <>
                        {" "}
                        (
                        <Link to={"/exam-preparation/topics/" + s.id}>
                          all {s.questions}
                        </Link>
                        )
                      </>
                    )}
                  </li>
                </ul>
                <Notebooks name={s.notebook} />
                <p>
                  Performance:{" "}
                  {p
                    ? `${p.score}% on ${p.count} ${p.count === 1 ? "question" : "questions"}`
                    : "no answers yet"}
                  .{" "}
                  {!p
                    ? "Read the lesson, then answer two questions."
                    : p.count < 2
                      ? "Answer one more question for a recommendation."
                      : band(p.score)}
                </p>
              </details>
            ))}
        </section>
      ))}
    </>
  );
}
export default function Exam(props: Props) {
  const [, area, view, id, extra] = props.path.split("/");
  const q = (list: typeof bank, key: string) => list.find((x) => x.id === key);
  let page = <Navigate replace to="/exam-preparation" />;
  if (area === "tracer") page = <Tracer />;
  else if (area === "file-lab")
    page = (
      <>
        <h1>File laboratory</h1>
        <p>
          These virtual files stay in this browser. Python works on a temporary
          copy and cannot see the files on your computer.{" "}
          <Link to="/supplement/D-10">Read the full lesson</Link>
        </p>
        <FileLab />
      </>
    );
  else if (area === "exceptions")
    page = (
      <>
        <h1>Common Python exceptions</h1>
        <Exceptions />
        <Link to="/supplement/C-4">Read the lesson</Link>
      </>
    );
  else if (area === "practice") {
    const found = q(practice, view);
    page = found ? (
      <Practice
        q={found}
        list={practice.filter((x) => x.group === found.group)}
        base="/practice/"
      />
    ) : (
      <>
        <h1>Practice exercises</h1>
        {[
          "Python toolkit",
          "Data types",
          "Loops",
          "Data structures",
          "Scope and functions",
          "Exceptions",
          "Files",
          "Go further",
        ].map((g) => (
          <section key={g} className="tight">
            <h2>{g}</h2>
            <QuestionList
              list={practice.filter((x) => x.group === g)}
              base="/practice/"
            />
          </section>
        ))}
      </>
    );
  } else if (area === "supplement") {
    const l = lessons.lessons.find((x) => x.id === view);
    page =
      view === "notebooks" ? (
        <NotebookIndex />
      ) : l ? (
        <LessonPage l={l} {...props} />
      ) : (
        <Supplement done={props.done} />
      );
  } else {
    const set = sets.find(([p]) => p === view);
    const one = q(bank, id);
    if (!view) page = <Overview />;
    else if (view === "q" && one)
      page = (
        <Practice
          q={one}
          list={bank.filter((x) => x.id[0] === one.id[0])}
          base="/exam-preparation/q/"
        />
      );
    else if (view === "diagnostic")
      page =
        one && diagnostic.includes(one) ? (
          <Practice
            q={one}
            list={diagnostic}
            base="/exam-preparation/diagnostic/"
          />
        ) : (
          <Diagnostic />
        );
    else if (set)
      page = (
        <>
          <h1>{set[1]}</h1>
          <QuestionList
            list={bank.filter((x) => x.id[0] === set[2])}
            base="/exam-preparation/q/"
          />
        </>
      );
    else if (view === "topics") {
      const topic = syllabus.find((s) => String(s.id) === id && s.id < 35);
      page = topic ? (
        <>
          <h1>{topic.name}</h1>
          <p>
            <Link to={topic.lesson}>Read the lesson</Link> /{" "}
            <Link to="/exam-preparation/topics">All topics</Link>
          </p>
          <QuestionList
            list={bank.filter((x) => x.req === topic.id)}
            base="/exam-preparation/q/"
          />
        </>
      ) : (
        <>
          <h1>Practise by topic</h1>
          {syllabus
            .filter((s) => s.id < 35)
            .map((s) => (
              <div className="row" key={s.id}>
                <Link to={"/exam-preparation/topics/" + s.id}>
                  {s.id}. {s.name}
                </Link>
                <small>
                  {s.category} / {s.questions} questions
                </small>
              </div>
            ))}
        </>
      );
    } else if (view === "structured")
      page = (
        <Suspense fallback={<p>Loading the questions…</p>}>
          <Structured id={id} />
        </Suspense>
      );
    else if (view === "mocks")
      page = (
        <>
          <h1>Timed mock examinations</h1>
          <p>
            Three original papers with different questions. They are not
            official university papers.
          </p>
          {[
            [
              "1",
              "Python Fundamentals and Control Flow",
              "60 minutes / 50 marks",
            ],
            [
              "2",
              "Data Structures, Functions and Problem Solving",
              "90 minutes / 75 marks",
            ],
            [
              "3",
              "Comprehensive Python Final Examination",
              "120 minutes / 100 marks",
            ],
          ].map(([n, title, info]) => (
            <div className="row" key={n}>
              <Link to={"/exam-preparation/mock/" + n}>
                Mock {n}: {title}
              </Link>
              <small>{info}</small>
            </div>
          ))}
        </>
      );
    else if (view === "mock")
      page = (
        <Suspense fallback={<p>Loading the paper…</p>}>
          <MockExam id={id} view={extra} />
        </Suspense>
      );
    else if (view === "readiness")
      page = (
        <>
          <h1>Performance and revision</h1>
          <Readiness full />
        </>
      );
    else if (view === "syllabus") page = <Syllabus done={props.done} />;
  }
  return (
    <div className="exam-area">
      {area === "exam-preparation" && view && (
        <p className="no-print">
          <Link to="/exam-preparation">Exam Preparation</Link>
        </p>
      )}
      {page}
    </div>
  );
}

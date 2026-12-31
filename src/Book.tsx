import React, { useState, useEffect, useRef } from "react";
import { Link, useLocation, useNavigate } from "react-router-dom";
import chapters from "./reader.json";
import meanings from "./function-notes.json";
import mapping from "./map.json";
import sources from "../sources.json";
import { Logo } from "./Logo";
import { Original } from "./Original";
import supplement from "./exam/outline.json";
import "./book.css";
import { pythonLanguage } from "@codemirror/lang-python";
import { classHighlighter, highlightTree } from "@lezer/highlight";
function PythonSource({ src }: { src: string }) {
  const pieces: React.ReactNode[] = [];
  let at = 0;
  highlightTree(
    pythonLanguage.parser.parse(src),
    classHighlighter,
    (from, to, tag) => {
      pieces.push(
        src.slice(at, from),
        <span key={from} className={tag}>
          {src.slice(from, to)}
        </span>,
      );
      at = to;
    },
  );
  return (
    <code>
      {pieces}
      {src.slice(at)}
    </code>
  );
}

type Part = (typeof chapters)[number][number];
type Tools = {
  Editor: React.ComponentType<{ id: string; initial?: string }>;
  Notebook: React.ComponentType<{ name: string }>;
  Track: React.ComponentType<{ route?: string }>;
  light: boolean;
  toggle: () => void;
  last: string;
};
const bookPath = (key: string) => "/book/" + key;
const all = chapters.flat();
const entries = Array.from(new Set(all.flatMap((s) => s.calls))).sort((a, b) =>
  a.localeCompare(b),
);
const icons = {
  menu: "M3 5h18M3 12h18M3 19h18",
  contents: "M9 5h12M9 12h12M9 19h12M4 5h.2M4 12h.2M4 19h.2",
  search: "M17 10a7 7 0 1 1-14 0 7 7 0 1 1 14 0M15 15l6 6",
  copy: "M9 8h11v13H9zM15 5V3H4v13h2",
  back: "M15 5l-7 7 7 7",
  next: "M9 5l7 7-7 7",
  theme:
    "M21 12a9 9 0 1 1-18 0 9 9 0 0 1 18 0M12 3v18M12 7h5M12 10h8M12 13h8M12 16h7M12 19h5",
  expand: "M3 9V3h6M15 3h6v6M21 15v6h-6M9 21H3v-6",
  close: "M5 5l14 14M19 5L5 19",
};
function Glyph({ icon }: { icon: keyof typeof icons }) {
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
      <path d={icons[icon]} />
    </svg>
  );
}
const textTitle = "Python Fundamentals & Applied Projects";
function Example({
  section,
  Editor,
}: {
  section: Part;
  Editor: Tools["Editor"];
}) {
  const [edit, set] = useState(false),
    [status, change] = useState("Copy");
  const copy = async () => {
    try {
      await navigator.clipboard.writeText(section.code);
      change("Copied");
    } catch {
      change("Select text to copy");
    }
    setTimeout(() => change("Copy"), 1900);
  };
  return (
    <div className="book-example">
      <div className="book-code">
        <pre>
          <PythonSource src={section.code} />
        </pre>
        <div className="book-actions">
          <button onClick={copy}>
            <Glyph icon="copy" />
            {status}
          </button>
          <button onClick={() => set(!edit)} aria-expanded={edit}>
            {edit ? "Close editor" : "Try it"}
          </button>
        </div>
      </div>
      {!edit && section.output && (
        <pre className="book-result" aria-label="Example output">
          {section.output}
        </pre>
      )}
      {edit && <Editor id={"book-" + section.key} initial={section.code} />}
    </div>
  );
}
function FunctionIndex() {
  const [q, filter] = useState("");
  const found = entries.filter((f) =>
    f.toLowerCase().includes(q.trim().toLowerCase()),
  );
  return (
    <>
      <p>
        Look up a built-in function, method, constructor or function defined in
        a lesson. Each link opens the example where it is called.
      </p>
      <input
        className="filter-functions"
        type="search"
        aria-label="Filter function names"
        placeholder="Find a name, for example divmod"
        value={q}
        onChange={(e) => filter(e.target.value)}
      />
      {!found.length && <p>No matching calls. Try a shorter name.</p>}
      {found.map((f) => {
        const where = all.filter((x) => x.calls.includes(f));
        return (
          <details key={f} open={q.length > 1 && found.length < 6}>
            <summary>
              <code>{f}</code>{" "}
              <small>
                {where.length} {where.length === 1 ? "example" : "examples"}
              </small>
            </summary>
            <p>{meanings[f.slice(0, -2) as keyof typeof meanings]}</p>
            {where.map((x) => (
              <p key={x.key}>
                <Link to={bookPath(x.key)}>{x.title}</Link>
                <br />
                <code>
                  {x.code
                    .split("\n")
                    .find(
                      (line) =>
                        line.includes(f.slice(0, -1)) &&
                        !/^\s*(def|class) /.test(line),
                    )}
                </code>
              </p>
            ))}
          </details>
        );
      })}
    </>
  );
}
const intro = [
  ["start", "About this book"],
  ["first", "A first calculation"],
  ["study", "How to use this book"],
  ["projects", "Applied projects"],
];
const projects = chapters.slice(20);
function Introduction({ Editor, last }: Pick<Tools, "Editor" | "last">) {
  return (
    <>
      <p>
        Suppose you start the week with 500 dirhams. You spend 35 on lunch and
        20 on transport. How much money do you have left?
      </p>
      <p>
        You probably worked out the answer before you reached the end of the
        question. Now imagine answering it for every day of the year, keeping
        track of each purchase and finding out which month cost you the most.
        That’s a good reason to write a program.
      </p>
      <p>
        This book introduces Python one idea at a time. You can start with{" "}
        <Link to="/book/01-00">Chapter 1</Link> or follow the guided course with{" "}
        <Link to={last || "/sessions/01"}>
          {last ? "Continue learning" : "Start Session 1"}
        </Link>
        .
      </p>
      <h2 id="first">A first calculation</h2>
      <p>
        Here is one way to describe the problem in Python. Read the lines in
        order. Each name on the left stands for a value we’ll need again.
      </p>
      <Editor id="budget" />
      <p>
        Change <code>lunch</code> from 35 to 45 and run the program again. Which
        of the other values changed? Follow the name <code>lunch</code> down the
        page until you can explain the new balance.
      </p>
      <h2 id="study">How to use this book</h2>
      <p>
        Read the <Link to="/book/00-00">preface</Link> for a suggested route.
        When you meet a new function, predict the result of the call before
        reading the output. Choose <strong>Try it</strong> to change the example
        in your browser. The <Link to="/book/functions">function index</Link>{" "}
        will help you find it again.
      </p>
      <p>
        The <Link to="/dashboard">course dashboard</Link> groups the material
        into eight guided sessions. Each session includes a lab, independent
        practice and homework. You can also{" "}
        <Link to="/notebooks">download the notebooks</Link> to work on your own
        computer.
      </p>
      <h2 id="projects">Applied projects</h2>
      <p>
        In the first project we turn the calculation above into a program that
        remembers receipts between visits. In the second, we separate the number
        of items on a shelf from the work needed to replenish them.
      </p>
      {projects.map((c) => (
        <p key={c[0].key}>
          <Link to={bookPath(c[0].key)}>{c[0].title}</Link>
        </p>
      ))}
    </>
  );
}
function ChapterPart({
  s,
  chapter,
  Editor,
}: {
  s: Part;
  chapter: Part[];
  Editor: Tools["Editor"];
}) {
  const top = s === chapter[0],
    glossary = s.title.includes("Glossary"),
    activity = /\bExercise$|Debugging$/.test(s.title);
  const firstBreak = s.before.indexOf("\n");
  const details = <Example section={s} Editor={Editor} />;
  return (
    <div id={top ? undefined : s.key} className="book-part">
      {!top &&
        (/^\d+\.\d+\.\d+\./.test(s.title) ? (
          <h3>{s.title}</h3>
        ) : (
          <h2>{s.title}</h2>
        ))}
      <p>{firstBreak < 0 ? s.before : s.before.slice(0, firstBreak)}</p>
      {firstBreak >= 0 && <pre>{s.before.slice(firstBreak + 1)}</pre>}
      {glossary && (
        <dl>
          {chapter
            .slice(1)
            .filter((x) => x.after && !/Debugging/.test(x.title))
            .map((x) => (
              <React.Fragment key={x.key}>
                <dt>
                  <Link to={bookPath(x.key)}>
                    {x.title.replace(/^[0-9. ]+/, "")}
                  </Link>
                </dt>
                <dd>{x.after.split(". ")[0]}.</dd>
              </React.Fragment>
            ))}
        </dl>
      )}
      {s.code &&
        (activity ? (
          <details>
            <summary>Show worked solution</summary>
            {details}
          </details>
        ) : (
          details
        ))}
      {s.after && <p>{s.after}</p>}
      {s.key === "13-01" && (
        <p>Your working directory will depend on where you run the program.</p>
      )}
      {s.key === "19-00" && (
        <p>
          Choose a project to continue. Follow{" "}
          <Link to="/book/p1-00">the budget tracker</Link> if you want to work
          with files and numbers, or{" "}
          <Link to="/book/p2-00">the inventory manager</Link> to practice
          classes and relationships.
        </p>
      )}
    </div>
  );
}
export function Book({ Editor, Notebook, Track, light, toggle, last }: Tools) {
  const { pathname } = useLocation(),
    navigate = useNavigate();
  const key = pathname.split("/")[2] || "start";
  const idx = chapters.findIndex((c) => c.some((x) => x.key === key));
  const chapter = chapters[idx],
    home = pathname === "/",
    lookup = key === "functions",
    refs = key === "sources";
  const title = home
    ? textTitle
    : lookup
      ? "Function index"
      : refs
        ? "Sources and notebooks"
        : chapter?.[0].title || "Page unavailable";
  const [active, mark] = useState(key),
    [drawer, setDrawer] = useState(""),
    [wide, expand] = useState(false),
    [collapsed, collapse] = useState(false);
  const outline = home ? intro : chapter?.map((s) => [s.key, s.title]) || [];
  const extra = supplement.filter((l) => l.chapter === idx),
    more = extra.filter((l) => l.id[0] !== "P"),
    further = extra.filter((l) => l.id[0] === "P");
  const panel = useRef<HTMLDivElement>(null);
  useEffect(() => {
    document.title = title + " | Ahmed Salama";
    mark(key);
    setDrawer("");
    const frame = requestAnimationFrame(() => {
      const target = document.getElementById(key);
      if (target) target.scrollIntoView({ block: "start" });
      else window.scrollTo(0, 0);
      document
        .querySelector<HTMLElement>(".book-nav a[aria-current]")
        ?.scrollIntoView({ block: "nearest" });
    });
    const scroll = () => {
      let current = outline[0]?.[0] || key;
      for (const [id] of outline) {
        const el = document.getElementById(id);
        if (el && el.getBoundingClientRect().top < 110) current = id;
      }
      mark(current);
    };
    const shortcuts = (e: KeyboardEvent) => {
      if (e.key === "Escape") setDrawer("");
      if ((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === "k") {
        e.preventDefault();
        navigate("/search");
      }
    };
    window.addEventListener("scroll", scroll);
    window.addEventListener("keydown", shortcuts);
    return () => {
      cancelAnimationFrame(frame);
      window.removeEventListener("scroll", scroll);
      window.removeEventListener("keydown", shortcuts);
    };
  }, [pathname]);
  useEffect(() => {
    if (drawer)
      panel.current?.querySelector<HTMLElement>(".shown button")?.focus();
  }, [drawer]);
  useEffect(() => {
    const list = document.querySelector<HTMLElement>(".book-toc"),
      el = list?.querySelector<HTMLElement>("[aria-current]");
    if (el && list) {
      const y =
        el.getBoundingClientRect().top - list.getBoundingClientRect().top;
      if (y < 0 || y > list.clientHeight - 44) list.scrollTop += y - 56;
    }
  }, [active]);
  const to = (i: number) => bookPath(chapters[i][0].key);
  function chapterLink(c: Part[]) {
    return (
      <Link
        key={c[0].key}
        to={bookPath(c[0].key)}
        aria-current={chapter === c ? "page" : undefined}
      >
        {c[0].title}
      </Link>
    );
  }
  const flip = (side: string) => setDrawer(drawer === side ? "" : side);
  return (
    <div
      ref={panel}
      className={
        "book-shell" +
        (wide ? " book-wide" : "") +
        (collapsed ? " hide-nav" : "") +
        (drawer ? " open-" + drawer : "")
      }
    >
      {drawer && (
        <button
          aria-label="Close panel"
          className="book-shade"
          onClick={() => setDrawer("")}
        />
      )}
      <div
        className={"book-nav" + (drawer === "nav" ? " shown" : "")}
        onClick={(e) => {
          if ((e.target as Element).closest("a")) setDrawer("");
        }}
      >
        <button
          className="book-dismiss"
          onClick={() => flip("nav")}
          aria-label="Close chapters"
        >
          <Glyph icon="close" />
        </button>
        <Link
          className="book-byline"
          to="/"
          aria-label="Ahmed Salama, course home"
        >
          <Logo />
          Ahmed Salama
        </Link>
        <Link className="book-search" to="/search">
          <Glyph icon="search" />
          Search this book<kbd>Ctrl K</kbd>
        </Link>
        <Link
          className="book-index"
          to="/"
          aria-current={home ? "page" : undefined}
        >
          {textTitle}
        </Link>
        <strong>Front matter</strong>
        {chapterLink(chapters[0])}
        <strong>Chapters</strong>
        {chapters.slice(1, 20).map(chapterLink)}
        <strong>Supplement</strong>
        {[
          ["supplement/K-1", "Python toolkit"],
          ["supplement/E-1", "Data types"],
          ["supplement/G-1", "Data structures"],
          ["supplement/P-1", "Go further"],
          ["supplement", "All supplementary lessons"],
        ].map(([to, label]) => (
          <Link key={to} to={"/" + to}>
            {label}
          </Link>
        ))}
        <strong>Applied projects</strong>
        {projects.map(chapterLink)}
        <strong>End matter</strong>
        <Link aria-current={lookup ? "page" : undefined} to="/book/functions">
          Function index
        </Link>
        <Link to="/reading/20-00">{sources[20].sec[0][1]}</Link>
        <Link to="/reading/21-00">{sources[21].sec[0][1]}</Link>
        <Link aria-current={refs ? "page" : undefined} to="/book/sources">
          Sources and notebooks
        </Link>
        <strong>Exam preparation</strong>
        {[
          ["exam-preparation", "Exam Preparation"],
          ["exam-preparation/syllabus", "Syllabus checklist"],
          ["tracer", "Python Code Tracer"],
        ].map(([to, label]) => (
          <Link key={to} to={"/" + to}>
            {label}
          </Link>
        ))}
        <strong>Course tools</strong>
        {[
          "Dashboard",
          "Playground",
          "Exercises",
          "Notebooks",
          "Downloads",
          "Progress",
        ].map((t) => (
          <Link key={t} to={"/" + t.toLowerCase()}>
            {t}
          </Link>
        ))}
      </div>
      <div className="book-page">
        <div className="book-toolbar">
          <button
            aria-label="Toggle chapters"
            onClick={() =>
              matchMedia("(max-width: 950px)").matches
                ? flip("nav")
                : collapse(!collapsed)
            }
          >
            <Glyph icon="menu" />
          </button>
          <Link to="/dashboard">Dashboard</Link>
          <Link to="/playground">Playground</Link>
          <Link to="/supplement">Supplement</Link>
          <Link to="/exam-preparation">Exams</Link>
          <button
            aria-label="Reading width"
            aria-pressed={wide}
            onClick={() => expand(!wide)}
          >
            <Glyph icon="expand" />
          </button>
          <button
            aria-label="Light theme"
            aria-pressed={light}
            onClick={toggle}
          >
            <Glyph icon="theme" />
          </button>
          {outline.length > 0 && (
            <button
              className="book-outline-toggle"
              aria-label="Chapter contents"
              onClick={() => flip("toc")}
            >
              <Glyph icon="contents" />
            </button>
          )}
        </div>
        <main className="book-main" key={idx + "-" + title}>
          <h1 id={home ? "start" : chapter?.[0].key}>{title}</h1>
          {home ? (
            <Introduction Editor={Editor} last={last} />
          ) : lookup ? (
            <FunctionIndex />
          ) : refs ? (
            <>
              <p>
                The chapter sequence and source links follow{" "}
                <a href="https://allendowney.github.io/ThinkPython/index.html">
                  Allen B. Downey, Think Python, 3rd edition
                </a>
                . The author’s text is licensed CC BY-NC-SA 4.0. The
                explanations, projects and practice notebooks here belong to the
                Ahmed Salama course.
              </p>
              <p>
                <Link to="/notebooks">
                  Course notebooks and download instructions
                </Link>
              </p>
              {sources.map((p, i) => (
                <div key={p.url}>
                  <h3>{p.sec[0][1]}</h3>
                  <div className="flex">
                    <a href={p.url}>Original page</a>
                    {p.links?.map(
                      (l, j) =>
                        l && (
                          <a key={l} href={l}>
                            Author’s {j ? "blank" : "worked"} notebook
                          </a>
                        ),
                    )}
                  </div>
                </div>
              ))}
            </>
          ) : chapter ? (
            <>
              {chapter.map((s) => (
                <ChapterPart
                  key={s.key}
                  s={s}
                  chapter={chapter}
                  Editor={Editor}
                />
              ))}
              {idx > 0 && idx < 20 && (
                <>
                  {more.length > 0 && (
                    <>
                      <h2>More on this chapter</h2>
                      {more.map((l) => (
                        <p key={l.id}>
                          <Link to={"/supplement/" + l.id}>{l.title}</Link>
                        </p>
                      ))}
                    </>
                  )}
                  <h2>Practice for this chapter</h2>
                  <p>
                    <Link
                      to={
                        "/sessions/" +
                        mapping.find((m) => m.chapter === idx)!.session
                      }
                    >
                      Related guided session
                    </Link>{" "}
                    /{" "}
                    <Link
                      to={
                        "/reading/" +
                        (active === "02-comments" ? "02-00" : active)
                      }
                    >
                      Section workspace
                    </Link>
                  </p>
                  <Notebook name={"chap" + key.slice(0, 2)} />
                  <Notebook name={"blank/chap" + key.slice(0, 2)} />
                  {further.length > 0 && (
                    <>
                      <h2>Go further</h2>
                      {further.map((l) => (
                        <p key={l.id}>
                          <Link to={"/supplement/" + l.id}>{l.title}</Link>
                          <br />
                          <small>
                            {l.delivery.replace("Go further: ", "")}
                          </small>
                        </p>
                      ))}
                    </>
                  )}
                  <Original chapter={idx} />
                </>
              )}
              {idx >= 20 && (
                <>
                  <h2>Run the full project</h2>
                  <p>
                    <Link to={"/projects/" + (idx - 19)}>
                      Download the starter, milestones and solution
                    </Link>
                  </p>
                  <Notebook name={"project0" + (idx - 19)} />
                </>
              )}
              <Track route={bookPath(chapter[0].key)} />
            </>
          ) : (
            <Link to="/">Back to the book</Link>
          )}
          <div className="book-pager">
            {!home && (
              <Link to={idx > 0 ? to(idx - 1) : "/"}>
                <Glyph icon="back" />
                <span>
                  <small>Previous</small>
                  {idx > 0 ? chapters[idx - 1][0].title : textTitle}
                </span>
              </Link>
            )}
            {(home || chapter) && (
              <Link to={idx === 21 ? "/book/functions" : to(idx + 1)}>
                <span>
                  <small>Next</small>
                  {idx === 21 ? "Function index" : chapters[idx + 1][0].title}
                </span>
                <Glyph icon="next" />
              </Link>
            )}
          </div>
          <div className="book-end">
            <a href="https://www.ahmedsalama.co/">
              © Ahmed Salama / ahmedsalama.co
            </a>{" "}
            <Link to="/book/sources">Sources and notebooks</Link>
          </div>
        </main>
      </div>
      {outline.length > 0 && (
        <div className={"book-toc" + (drawer === "toc" ? " shown" : "")}>
          <button
            className="book-dismiss"
            onClick={() => flip("toc")}
            aria-label="Close contents"
          >
            <Glyph icon="close" />
          </button>
          <strong>
            <Glyph icon="contents" />
            Contents
          </strong>
          {outline.map(([id, label]) => (
            <Link
              key={id}
              className={/^\d+\.\d+\.\d+\./.test(label) ? "sub" : ""}
              to={home ? "/" : bookPath(id)}
              aria-current={active === id ? "location" : undefined}
              onClick={(e) => {
                setDrawer("");
                if (home || key === id) {
                  e.preventDefault();
                  document.getElementById(id)?.scrollIntoView();
                }
              }}
            >
              {label}
            </Link>
          ))}
          {extra.length > 0 && (
            <>
              <strong className="toc-more">More lessons</strong>
              {extra.map((l) => (
                <Link key={l.id} to={"/supplement/" + l.id}>
                  {l.title}
                </Link>
              ))}
            </>
          )}
        </div>
      )}
    </div>
  );
}

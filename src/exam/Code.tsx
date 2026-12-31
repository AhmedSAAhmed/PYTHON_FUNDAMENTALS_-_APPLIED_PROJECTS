import CodeMirror, { EditorView } from "@uiw/react-codemirror";
import { python, pythonLanguage } from "@codemirror/lang-python";
import { syntaxHighlighting } from "@codemirror/language";
import { classHighlighter, highlightTree } from "@lezer/highlight";
import { useState, useSyncExternalStore, type ReactNode } from "react";

const highlighting = [
  python(),
  EditorView.lineWrapping,
  syntaxHighlighting(classHighlighter),
];
export function Code({
  value,
  onChange,
  label = "Python code",
}: {
  value: string;
  onChange: (v: string) => void;
  label?: string;
}) {
  return (
    <div className="exam-editor">
      <CodeMirror
        value={value}
        onChange={onChange}
        theme={
          document.documentElement.dataset.theme === "light" ? "light" : "dark"
        }
        extensions={[
          ...highlighting,
          EditorView.contentAttributes.of({ "aria-label": label }),
        ]}
        basicSetup={{
          foldGutter: false,
          highlightActiveLine: false,
          autocompletion: false,
        }}
      />
    </div>
  );
}
function coloured(src: string) {
  const out: ReactNode[] = [];
  let at = 0;
  highlightTree(
    pythonLanguage.parser.parse(src),
    classHighlighter,
    (from, to, tag) => {
      out.push(
        src.slice(at, from),
        <span key={from} className={tag}>
          {src.slice(from, to)}
        </span>,
      );
      at = to;
    },
  );
  out.push(src.slice(at));
  return out;
}
/** Read-only program. Numbered lines can carry the current and previous markers. */
export function Source({
  code,
  numbers = false,
  current,
  previous,
}: {
  code: string;
  numbers?: boolean;
  current?: number;
  previous?: number;
}) {
  if (!numbers)
    return (
      <pre>
        <code>{coloured(code)}</code>
      </pre>
    );
  return (
    <pre className="numbered">
      {code.split("\n").map((l, i) => (
        <div
          key={i}
          className={
            i + 1 === current ? "now" : i + 1 === previous ? "before" : ""
          }
        >
          <span className="number" aria-hidden="true">
            {i + 1}
          </span>
          <code>{l || " "}</code>
          {i + 1 === current && <span className="sr">Current line</span>}
        </div>
      ))}
    </pre>
  );
}
/** Render the small amount of inline markup used in lessons. */
export function Text({ children }: { children: string }) {
  return (
    <>
      {children
        .split(/(`[^`]+`|\*\*[^*]+\*\*|\[[^\]]+\]\(https:[^)]+\))/)
        .map((s, i) => {
          const link = /^\[([^\]]+)\]\((https:[^)]+)\)$/.exec(s);
          if (link)
            return (
              <a key={i} href={link[2]}>
                {link[1]}
              </a>
            );
          if (s.length > 4 && s.startsWith("**") && s.endsWith("**"))
            return <strong key={i}>{s.slice(2, -2)}</strong>;
          return s.length > 2 && s[0] === "`" ? (
            <code key={i}>{s.slice(1, -1)}</code>
          ) : (
            s
          );
        })}
    </>
  );
}
const systemKey = "ahmed-salama.python.system";
let system = "win";
try {
  system = localStorage.getItem(systemKey) === "mac" ? "mac" : "win";
} catch {}
const watchers = new Set<() => void>();
function choose(next: string) {
  system = next;
  try {
    localStorage.setItem(systemKey, next);
  } catch {}
  watchers.forEach((f) => f());
}
/** Terminal commands. The Windows or Mac choice applies to every box. */
export function Command({
  win,
  mac,
  out,
}: {
  win: string[];
  mac: string[];
  out: string;
}) {
  const chosen = useSyncExternalStore(
    (f) => {
      watchers.add(f);
      return () => watchers.delete(f);
    },
    () => system,
  );
  const [said, say] = useState("Copy");
  const same = win.join() === mac.join(),
    lines = chosen === "mac" && mac.length ? mac : win;
  return (
    <div className="command">
      <div className="strip">
        {same ? (
          <span>Terminal</span>
        ) : (
          <div className="flex" role="group" aria-label="Your computer">
            <button aria-pressed={lines === win} onClick={() => choose("win")}>
              Windows
            </button>
            {mac.length > 0 && (
              <button
                aria-pressed={lines === mac}
                onClick={() => choose("mac")}
              >
                Mac
              </button>
            )}
          </div>
        )}
        <button
          onClick={() => {
            const done = (s: string) => {
              say(s);
              setTimeout(() => say("Copy"), 1800);
            };
            navigator.clipboard
              ? navigator.clipboard.writeText(lines.join("\n")).then(
                  () => done("Copied"),
                  () => done("Select the text"),
                )
              : done("Select the text");
          }}
        >
          {said}
        </button>
      </div>
      <pre>
        {lines.map((l) => (
          <div key={l}>
            <span className="number" aria-hidden="true">
              {same || lines === mac ? "$ " : "PS> "}
            </span>
            {l}
          </div>
        ))}
      </pre>
      {out && (
        <pre className="result" aria-label="What you should see">
          {out}
        </pre>
      )}
    </div>
  );
}

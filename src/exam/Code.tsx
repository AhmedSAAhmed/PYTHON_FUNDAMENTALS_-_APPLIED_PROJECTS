import CodeMirror, { EditorView } from "@uiw/react-codemirror";
import { python, pythonLanguage } from "@codemirror/lang-python";
import { syntaxHighlighting } from "@codemirror/language";
import { classHighlighter, highlightTree } from "@lezer/highlight";
import type { ReactNode } from "react";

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
/** Render short inline code marked with backticks. */
export function Text({ children }: { children: string }) {
  return (
    <>
      {children
        .split(/(`[^`]+`)/)
        .map((s, i) =>
          s.length > 2 && s[0] === "`" ? (
            <code key={i}>{s.slice(1, -1)}</code>
          ) : (
            s
          ),
        )}
    </>
  );
}

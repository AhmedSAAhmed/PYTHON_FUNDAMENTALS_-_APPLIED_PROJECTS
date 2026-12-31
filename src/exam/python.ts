import { execute } from "../runner";
import harness from "./harness.py?raw";

export type Failure = { type: string; message: string; line: number | null };
export type Case = {
  label: string;
  ok: boolean;
  expected: string;
  got: string;
  error: Failure | null;
};
export type Grade = { passed: number; total: number; cases: Case[] };
export type Variable = { name: string; value: string; type: string };
export type Frame = { name: string; line: number; values: Variable[] };
export type Step = {
  line: number;
  event: string;
  stack: Frame[];
  output: string;
  conditions: { line: number; value: boolean }[];
  loops: { line: number; count: number }[];
  returned?: string;
  exception?: string;
};
export type Trace = {
  steps: Step[];
  error: Failure | null;
  limited: boolean;
  output: string;
};
export type VirtualFiles = Record<string, { text?: string; b64?: string }>;
export type Run = { output: string; error: Failure | null };
type Results = {
  trace: Trace;
  grade: Grade[];
  files: Run & { files: VirtualFiles };
  run: Run;
};

/** Run one harness job in a new isolated worker. */
export function python<K extends keyof Results>(
  kind: K,
  job: Record<string, unknown>,
) {
  let stop = () => {};
  const done = new Promise<Results[K]>((resolve, reject) => {
    let notes = "";
    let value: Results[K] | undefined;
    // JSON string escapes are also valid in a Python string literal.
    const payload = JSON.stringify(JSON.stringify({ kind, ...job }));
    stop = execute(
      harness + "\nserve(" + payload + ")",
      "",
      (text) => (notes += text),
      () =>
        value
          ? resolve(value)
          : reject(Error(notes || "Python stopped before finishing.")),
      (text) => (value = JSON.parse(text)),
    );
  });
  return { done, stop: () => stop() };
}
export const describe = (e: Failure) =>
  e.type === "Limit"
    ? e.message
    : e.type + ": " + e.message + (e.line ? " (line " + e.line + ")" : "");
/** Ignore only trailing spaces and blank lines at the ends of the output. */
export const tidy = (text: string) =>
  text
    .replaceAll("\r\n", "\n")
    .replace(/^\n+|\n+$/g, "")
    .split("\n")
    .map((l) => l.trimEnd())
    .join("\n");

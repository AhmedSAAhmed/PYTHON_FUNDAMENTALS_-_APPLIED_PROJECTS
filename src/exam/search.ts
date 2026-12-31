import { bank, practice } from "./data";
import lessons from "./lessons.json";
import structured from "./structured.json";
/** Search rows for the supplementary material, loaded when Search opens. */
export const rows: string[][] = [
  ...lessons.lessons.map((l) => [
    "supplement/" + l.id,
    l.title,
    JSON.stringify(l.blocks) + l.mistake,
  ]),
  ...lessons.reference.map((r) => [
    "exceptions",
    r.name,
    r.meaning + r.cause + r.message,
  ]),
  ...bank.map((q) => [
    "exam-preparation/q/" + q.id,
    q.title,
    q.subtopic + q.prompt + q.code,
  ]),
  ...structured.map((q) => [
    "exam-preparation/structured/" + q.id,
    q.title,
    q.subtopic + q.context + q.parts.map((p) => p.prompt).join(" "),
  ]),
  ...practice.map((q) => ["practice/" + q.id, q.title, q.subtopic + q.prompt]),
];

import { Link } from "react-router-dom";
import syllabus from "./syllabus.json";
import { analyse, AREAS, band, ENOUGH, useExam } from "./store";

const clock = (s: number) =>
  s < 60 ? s + " s" : Math.floor(s / 60) + " min " + (s % 60) + " s";
/** Summary used on the dashboard, the progress page and the examination area. */
export function Readiness({ full = false }: { full?: boolean }) {
  const { attempts, saved, results } = useExam(),
    a = analyse(attempts, syllabus);
  const weak = syllabus
    .filter((s) => a.topic.has(s.id) && a.topic.get(s.id)!.score < 70)
    .sort((x, y) => a.topic.get(x.id)!.score - a.topic.get(y.id)!.score);
  const best = [1, 2, 3].map((n) => {
    const mine = results.filter((r) => r.exam === n);
    return {
      n,
      last: mine.at(-1),
      best: mine.length
        ? Math.max(...mine.map((r) => Math.round((100 * r.score) / r.total)))
        : null,
      tries: mine.length,
    };
  });
  return (
    <section>
      <h2>Exam readiness</h2>
      {a.ready ? (
        <p>
          <strong>
            {a.accuracy}% on your latest answers. {band(a.accuracy)}
          </strong>
        </p>
      ) : (
        <p>
          A readiness level appears after {ENOUGH} different questions from at
          least {AREAS} syllabus areas. You have answered {a.attempted} from{" "}
          {a.areas}.
        </p>
      )}
      <dl className="facts">
        {[
          ["Questions attempted", a.attempted],
          ["Correct answers", a.correct],
          ["Incorrect answers", a.incorrect],
          ["Average time", attempts.length ? clock(a.seconds) : "—"],
          [
            "Improvement on repeats",
            a.improvement === null
              ? "—"
              : (a.improvement > 0 ? "+" : "") + a.improvement + " points",
          ],
          ["Saved for later", saved.length],
        ].map(([k, v]) => (
          <div key={k}>
            <dt>{k}</dt>
            <dd>{v}</dd>
          </div>
        ))}
      </dl>
      {!full ? (
        <p>
          <Link to="/exam-preparation/readiness">
            See topics, mistakes and recommendations
          </Link>{" "}
          / <Link to="/exam-preparation">Open exam preparation</Link>
        </p>
      ) : (
        <>
          <h3>Accuracy by topic</h3>
          {a.topic.size ? (
            <table>
              <thead>
                <tr>
                  <th>Topic</th>
                  <th>Questions</th>
                  <th>Accuracy</th>
                  <th>Next step</th>
                </tr>
              </thead>
              <tbody>
                {syllabus
                  .filter((s) => a.topic.has(s.id))
                  .map((s) => {
                    const t = a.topic.get(s.id)!;
                    return (
                      <tr key={s.id}>
                        <td>
                          <Link to={"/exam-preparation/topics/" + s.id}>
                            {s.name}
                          </Link>
                        </td>
                        <td>{t.count}</td>
                        <td>{t.score}%</td>
                        <td>
                          {t.count < 2
                            ? "Answer one more question."
                            : band(t.score)}
                        </td>
                      </tr>
                    );
                  })}
              </tbody>
            </table>
          ) : (
            <p>
              Start with the{" "}
              <Link to="/exam-preparation/diagnostic">
                diagnostic assessment
              </Link>
              .
            </p>
          )}
          <h3>Topics to revise</h3>
          {weak.length ? (
            <ol>
              {weak.slice(0, 5).map((s) => (
                <li key={s.id}>
                  <Link to={s.lesson}>Read {s.name}</Link>, then{" "}
                  <Link to={s.exercise}>practise</Link> and{" "}
                  <Link to={"/exam-preparation/topics/" + s.id}>
                    answer exam questions
                  </Link>
                  .
                </li>
              ))}
            </ol>
          ) : (
            <p>
              {a.attempted
                ? "No topic is below 70% at the moment."
                : "Recommendations appear after your first answers."}
            </p>
          )}
          <h3>Mock examinations</h3>
          {best.map((b) => (
            <div className="row" key={b.n}>
              <Link to={"/exam-preparation/mock/" + b.n}>Mock {b.n}</Link>
              <span>
                {b.last
                  ? `Latest practice score ${b.last.score} of ${b.last.total}. Best ${b.best}%. Attempts ${b.tries}.`
                  : "Not taken"}
              </span>
            </div>
          ))}
          <h3>Repeated mistakes</h3>
          {a.mistakes.length
            ? a.mistakes.map((m) => (
                <div className="row" key={m.q}>
                  <QuestionLink id={m.q} />
                  <span>
                    Missed {m.times} times{m.solved ? ", now correct" : ""}
                  </span>
                </div>
              ))
            : "No question has been missed twice."}
          <h3>Answered incorrectly</h3>
          <p className="flex">
            {a.wrong.length
              ? a.wrong.map((q) => <QuestionLink key={q} id={q} />)
              : "None at the moment."}
          </p>
          <h3>Saved for later</h3>
          <p className="flex">
            {saved.length
              ? saved.map((q) => <QuestionLink key={q} id={q} />)
              : "Use Save for later on any question."}
          </p>
          <p>
            <small>
              Topic accuracy uses your latest answer to each question. These
              levels are learning indicators for this course. They do not
              predict an official university grade.
            </small>
          </p>
        </>
      )}
    </section>
  );
}
export function QuestionLink({ id }: { id: string }) {
  return (
    <Link
      to={
        id[0] === "M"
          ? "/exam-preparation/mock/" + id[1]
          : id[0] === "U"
            ? "/exam-preparation/structured/" + id
            : /^[LSXFDQGT]/.test(id)
              ? "/practice/" + id
              : "/exam-preparation/q/" + id
      }
    >
      {id}
    </Link>
  );
}

"""Ahmed Salama | Build the exam centre, supplementary lessons and their notebooks.

Every example, solution and deliberately broken program is executed here. A claimed
result that does not match real Python output stops the build.
"""
import ast
import builtins
import contextlib
import json
import os
import re
import sys
import tempfile
from pathlib import Path

import nbformat as nb
from nbformat.v4 import new_code_cell, new_markdown_cell, new_notebook

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "src/exam"))
import harness  # noqa: E402

BRAND = "Ahmed Salama | Python Fundamentals & Applied Projects"
DOCS = "https://docs.python.org/3/"
LEVELS = ["Foundational", "Intermediate", "Challenging"]
CATEGORIES = [(7, "Python fundamentals"), (13, "Control flow"), (20, "Data structures"), (25, "Functions"),
              (30, "Files and error handling"), (34, "Object-oriented programming"), (40, "Exam preparation")]


def read(name):
    return (ROOT / "supplement" / name).read_text(encoding="utf8").strip()


def write(name, value):
    text = json.dumps(value, ensure_ascii=False)
    assert "AppData" not in text and tempfile.gettempdir() not in text, name + " contains a local path"
    (ROOT / name).write_text(json.dumps(value, ensure_ascii=False, separators=(",", ":")) + "\n", encoding="utf8", newline="\n")


def lines(text):
    return [[f.replace("~", "\n") for f in line.split("|")] for line in text.splitlines() if line]


@contextlib.contextmanager
def workspace():
    home = os.getcwd()
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as tmp:
        os.chdir(tmp)
        try:
            yield
        finally:
            os.chdir(home)


def execute(src, answers=""):
    with workspace():
        return harness.run(src, answers)


def record(src, answers="", limit=harness.MAX_STEPS):
    with workspace():
        return harness.trace(src, answers, limit)


def good(src, answers=""):
    got = execute(src, answers)
    assert got["error"] is None, (src, got)
    return got["output"].rstrip("\n")


syllabus = []
for n, name, lesson, interactive, exercise, notebook, doc in lines(read("syllabus.txt")):
    n = int(n)
    syllabus.append(dict(id=n, name=name, category=next(c for top, c in CATEGORIES if n <= top), lesson=lesson,
                         interactive=interactive, exercise=exercise, notebook=notebook, reading=DOCS + doc + ".html"))
assert [s["id"] for s in syllabus] == list(range(1, 41))
item = {s["id"]: s for s in syllabus}


TEMP = re.compile(r"[\\\\/]+".join(map(re.escape, re.split(r"[\\\\/]+", tempfile.gettempdir().rstrip("\\\\/")))) + r"[\\\\/]+tmp\w+", re.I)


def neutral(text):
    """Replace this computer's temporary folder with a neutral name."""
    text = TEMP.sub("/workspace", text).replace(" WindowsPath(", " Path(").replace(" PosixPath(", " Path(")
    return re.sub(r"(?<=/workspace)[\\\\]+", "/", text)


def narrate(src, answers="", most=14):
    """Turn a real execution record into short numbered steps."""
    got, said = record(src, answers), []
    steps = got["steps"]
    for i, step in enumerate(steps):
        top = step["stack"][-1]
        for c in step["conditions"]:
            said.append(f"Line {c['line']}: the condition is {c['value']}.")
        if step["event"] == "call" and top["name"] not in ("Global", "<lambda>()", "<genexpr>()", "<listcomp>()"):
            args = ", ".join(v["name"] + " = " + v["value"] for v in top["values"])
            if not top["name"].startswith("class "):
                said.append(f"Call {top['name']}" + (f" with {args}." if args else "."))
        if step["event"] == "return" and top["name"] != "Global" and not top["name"].startswith(("<", "class ")) and "returned" in step:
            if step["returned"] != "None" or top["name"] != "__init__()":
                said.append(f"{top['name']} returns {step['returned']}.")
        if step["event"] == "exception" and top["name"] != "Global" or step["event"] == "exception":
            said.append(f"Line {step['line']} raises {step['exception']}.")
        if i + 1 == len(steps):
            break
        after = steps[i + 1]
        if step["event"] == "line":
            same = len(after["stack"]) == len(step["stack"])
            if same:
                old = {v["name"]: v["value"] for v in top["values"]}
                for v in after["stack"][-1]["values"]:
                    if old.get(v["name"]) != v["value"] and not v["value"].startswith(("function ", "class ")):
                        said.append(f"Line {step['line']}: {v['name']} becomes {v['value']}.")
            printed = after["output"][len(step["output"]):]
            if printed.strip():
                said.append(f"Line {step['line']} prints {printed.rstrip(chr(10))!r}.")
    said = [neutral(s) for s in said]
    said = [s for i, s in enumerate(said) if not i or s != said[i - 1]]
    if len(said) > most:
        said = said[:most - 2] + [f"The same pattern continues for {len(said) - most + 1} more steps.", said[-1]]
    return said


def split_cases(text):
    """Split 'a;b' into argument tuples, respecting quotes and brackets."""
    parts, depth, quote, part = [], 0, "", ""
    i = 0
    while i < len(text):
        c = text[i]
        if quote:
            if c == "\\":
                part += c
                i += 1
                c = text[i]
            elif c == quote:
                quote = ""
        elif c in "'\"":
            quote = c
        elif c in "([{":
            depth += 1
        elif c in ")]}":
            depth -= 1
        elif c == ";" and not depth:
            parts.append(part)
            part = ""
            i += 1
            continue
        part += c
        i += 1
    return [ast.literal_eval("(" + p + ",)") for p in parts + [part]]


def tidy(src):
    """Give compact seed programs one statement per line and standard spacing."""
    if any(q in src for q in ("#", "f'", 'f"')) and "; " not in src:
        return src
    return ast.unparse(ast.parse(src))


OBJECTIVES = dict(
    mcq="Recall and apply the rule for {}.", predict="Predict the exact output of a program that uses {}.",
    identify="Locate, classify and correct a fault involving {}.", fix="Correct a program whose fault involves {}.",
    complete="Supply the missing part of a program that uses {}.", write="Write a tested solution without a template, applying {}.")
MARKING = dict(
    mcq=["Full marks for the correct option.", "No marks for more than one choice."],
    predict=["Full marks for the exact output, including line breaks.", "When marking by hand, allow half the marks if one line or one value is wrong and the working is correct."],
    identify=["One third for the correct line number.", "One third for the correct error category.", "One third for a corrected program that prints the expected output."],
    fix=["Half the marks for removing the cause of the fault.", "Half the marks for a program that prints exactly the expected output.", "Award no marks for printing the answer as a fixed value."],
    complete=["Full marks for any code that makes the program behave as described.", "When marking by hand, allow half the marks for the right idea with one syntax slip."],
    write=["Marks are shared equally between the test cases.", "When marking by hand, allow up to a third for a correct plan that does not run.", "Deduct one mark for printing the result instead of returning it."])


def question(qid, kind, fields, mistake=None, marks=None):
    """Expand one seed row into a complete, executed question."""
    if mistake is None:
        *fields, mistake = fields
    q = dict(id=qid, kind=kind, req=int(fields[0]))
    topic = item[q["req"]]
    q.update(topic=topic["category"], subtopic=topic["name"], lesson=topic["lesson"], title=fields[1], mistake=mistake,
             objective=OBJECTIVES[kind].format(topic["name"][0].lower() + topic["name"][1:] if topic["name"][1:2].islower() else topic["name"]),
             marking=MARKING[kind], needs="No input is required.")
    if kind == "mcq":
        _, prompt, code, options, right, why = fields
        q.update(title=prompt, prompt="Choose one answer.", code=code, options=options.split(";;"), right=int(right), why=why, steps=[])
        q["answer"] = q["options"][q["right"]]
        assert len(set(q["options"])) == 4, qid
        if code:
            assert good(code) == q["answer"], (qid, good(code))
            q["steps"] = narrate(code)
        else:
            q["steps"] = ["Read each option and test it against the rule.", why]
        q["weight"] = 1
        return q
    if kind == "predict":
        _, _, code, why = fields
        code = tidy(code)
        output = good(code)
        q.update(prompt="Write exactly what this program prints.", code=code, output=output, answer=output, why=why,
                 steps=narrate(code), weight=len(list(ast.walk(ast.parse(code)))) * 1.1)
        assert output
        return q
    if kind in ("identify", "fix"):
        _, _, code, bad, fixed, why = fields
        assert code.count("@") == 1, qid
        broken, answer = code.replace("@", bad), code.replace("@", fixed)
        line = code[:code.index("@")].count("\n") + 1
        output, got = good(answer), execute(broken)
        assert got["error"] or harness.tidy(got["output"]) != harness.tidy(output), (qid, got)
        kindof = got["error"]["type"] if got["error"] else ""
        syntax = kindof in ("SyntaxError", "IndentationError", "TabError")
        category = "Syntax error" if syntax else "Logical error" if kindof in ("", "Limit") else "Runtime error"
        seen = ("The program never finishes." if kindof == "Limit" else f"Python reports {kindof}: {got['error']['message']}" if kindof
                else "The program prints " + repr(got["output"].rstrip("\n")) + " and no error appears.")
        q.update(prompt=("Name the faulty line and the kind of error, then correct the program." if kind == "identify" else "Correct the program.")
                 + " Goal: " + fields[1][0].lower() + fields[1][1:] + ".", code=broken, output=output, answer=answer, why=why, line=line,
                 category=category, seen=seen, weight=len(list(ast.walk(ast.parse(answer)))) + 6 * (category == "Logical error"),
                 steps=[seen, f"The cause is on line {line}: " + repr(broken.split("\n")[line - 1].strip()) + ".",
                        f"Change it to {answer.split(chr(10))[line - 1].strip()!r}.", "Run the corrected program and compare it with the expected output " + repr(output) + "."])
        q["mistake"] = mistake or {
            "Syntax error": "Editing the line after the fault. Python often reports the point where it became confused, which can be later than the cause.",
            "Runtime error": f"Hiding the {kindof} with a broad try block instead of removing its cause.",
            "Logical error": "Changing the printed result instead of the instruction that produced the wrong value."}[category]
        return q
    if kind == "complete":
        _, _, code, answer, why = fields
        assert code.count("@") == 1, qid
        full = code.replace("@", answer)
        output = good(full)
        blank = code.replace("@", "____")
        q.update(prompt="Replace the blank so that the program does this: " + fields[1][0].lower() + fields[1][1:] + ".", code=blank,
                 template=code, output=output, answer=answer, full=full, why=why, steps=narrate(full), weight=len(list(ast.walk(ast.parse(full)))),
                 hints=[f"The program should print {output!r}. Work out what value or action is missing.",
                        f"The missing part has {len(answer)} characters and begins with {answer[0]!r}. Other correct answers are accepted.", why.split(". ")[0].rstrip(".") + "."])
        return q
    # Functions and classes, checked by calling them.
    _, task, sig, cases, body, why = fields
    body = "\n".join("    " + x for x in body.split("\n"))
    name = sig[:sig.index("(")]
    is_class = name[0].isupper()
    source = (f"class {name}:\n" if is_class else f"def {sig}:\n") + body
    source = ast.unparse(ast.parse(source))
    tests = []
    for args in split_cases(cases):
        if is_class:
            left = list(args)

            def fill(match):
                n = len([a for a in match[1].split(",") if a.strip()])
                taken = [repr(left.pop(0)) for _ in range(n)]
                return "(" + ", ".join(taken) + ")"
            call = re.sub(r"\(([^()]*)\)", fill, sig)
            assert not left, qid
        else:
            call = name + "(" + ", ".join(map(repr, args)) + ")"
        got = execute(source + f"\nprint(repr({call}))")
        assert got["error"] is None, (qid, call, got)
        expected = got["output"].rstrip("\n")
        ast.literal_eval(expected)
        tests.append(dict(call=call, expected=expected))
    with workspace():
        graded = harness.grade(dict(source=source, tests=tests))
    assert graded["passed"] == len(tests), (qid, graded)
    kinds = sorted({", ".join(type(a).__name__ for a in args) for args in split_cases(cases)})
    task = task if task.endswith(".") else task + "."
    if any(t["expected"] == "None" for t in tests) and "None" not in task:
        task += " Return None when the input is refused or there is no result."
    q.update(title=task.split(". ")[0].rstrip(".") if len(task.split(". ")[0]) < 130 else name + sig[len(name):], prompt=task, signature=sig,
             needs="Argument types in the tests: " + " or ".join(kinds) + ". Return the result and do not print it.",
             code="", answer=source, tests=tests, samples=min(2, len(tests)), why=why,
             starter=(f"class {name}:\n    pass" if is_class else f"def {sig}:\n    pass"),
             steps=[why, f"Check the first case: {tests[0]['call']}."] + narrate(source + "\n" + tests[0]["call"], most=11),
             weight=len(list(ast.walk(ast.parse(source)))) + (12 if q["req"] == 25 else 0))
    q["output"] = tests[0]["expected"]
    return q


notes = iter(read("mistakes.txt").splitlines())
bank = []
error_rows = lines(read("errors.txt"))
for prefix, kind, rows in [("P", "predict", lines(read("predict.txt"))), ("C", "complete", lines(read("gaps.txt"))), ("I", "identify", error_rows[:30]),
                           ("K", "fix", error_rows[30:]), ("W", "write", lines(read("functions.txt"))), ("R", "write", lines(read("problems.txt"))),
                           ("O", "write", lines(read("objects.txt"))), ("H", "write", lines(read("io.txt")))]:
    for i, row in enumerate(rows, 1):
        bank.append(question(f"{prefix}{i:02}", kind, row, "" if kind in ("identify", "fix") else next(notes)))
assert next(notes, None) is None
GROUPS = dict(P="Predict the output", I="Find the error", K="Fix the code", C="Complete the code", W="Write a function",
              R="Programming problem", O="Object-oriented programming", H="Files and exceptions")
assert {k: sum(q["id"][0] == k for q in bank) for k in GROUPS} == dict(P=40, I=30, K=30, C=30, W=25, R=25, O=10, H=10)
assert len({(q["code"] or q["answer"]) for q in bank}) == 200

# Rank by the size and structure of the program, then cut at 30%, 45% and 25%.
extra = dict(predict=0, complete=-8, fix=0, identify=2, write=14)
ranked = sorted(bank, key=lambda q: (q["weight"] + extra[q["kind"]] + (8 if q["req"] in (11, 20, 24, 25, 28) else 0), q["id"]))
for i, q in enumerate(ranked):
    level = 0 if i < 60 else 1 if i < 150 else 2
    q["difficulty"] = LEVELS[level]
    q["marks"] = dict(predict=[2, 3, 4], complete=[2, 3, 4], fix=[2, 3, 4], identify=[3, 3, 6], write=[4, 5, 8])[q["kind"]][level]
    q["minutes"] = round(q["marks"] * (1.5 if q["kind"] != "write" else 2))
for q in bank:
    q["group"] = GROUPS[q["id"][0]]
    del q["weight"]
for text in filter(None, read("alternatives.txt").splitlines()):
    qid, src = text.split("|", 1)
    q = next(q for q in bank if q["id"] == qid)
    src = src.replace("~", "\n")
    with workspace():
        got = harness.grade(dict(source=src, tests=q["tests"]))
    assert got["passed"] == got["total"], (qid, got)
    q["alternative"] = src

practice = []
for prefix, name, rows in [("L", "Loops", lines(read("practice.txt"))[:25]), ("S", "Scope and functions", lines(read("practice.txt"))[25:]),
                           ("X", "Exceptions", lines(read("recovery.txt"))[:25]), ("F", "Files", lines(read("recovery.txt"))[25:])]:
    for i, row in enumerate(rows, 1):
        q = question(f"{prefix}{i:02}", "write", row, "")
        level = min(2, max(0, (q.pop("weight") - 25) // 22))
        q.update(group=name, difficulty=LEVELS[level], minutes=[6, 10, 15][level], marks=[4, 5, 8][level])
        q["mistake"] = "Testing only the first example. Run the boundary cases before you call the task finished."
        practice.append(q)
assert [sum(q["group"] == g for q in practice) for g in ("Loops", "Scope and functions", "Exceptions", "Files")] == [25, 20, 25, 20]
assert not {q["answer"] for q in practice} & {q["answer"] for q in bank}

# Exercises for the data types, data structures and "Go further" lessons.
extra = []
AREAS = dict(K=("T", "Python toolkit"), E=("D", "Data types"), G=("Q", "Data structures"), P=("G", "Go further"))
for row in lines(read("extra.txt")):
    lesson, kind, *fields = row
    prefix, name = AREAS[lesson[0]]
    q = question(f"{prefix}{sum(x['group'] == name for x in extra) + 1:02}", kind, fields)
    level = min(2, max(0, int(q.pop("weight") - 25) // 22))
    q.update(group=name, lesson="/supplement/" + lesson, difficulty=LEVELS[level], minutes=[5, 8, 12][level], marks=[3, 4, 6][level])
    if kind == "mcq":
        # The right answer is written first in the source. Rotate it by question number.
        turn = [2, 0, 3, 1, 1, 3, 0, 2][len(extra) % 8]
        q["options"] = q["options"][-turn:] + q["options"][:-turn] if turn else q["options"]
        q["right"] = q["options"].index(q["answer"])
    extra.append(q)
assert [sum(q["group"] == g for q in extra) for _, g in AREAS.values()] == [30, 12, 16, 30]
seen_code = {q["code"] or q["answer"] for q in bank + practice}
assert not seen_code & {q["code"] or q["answer"] for q in extra}

mocks, exam, section = [], None, None
for line in read("mocks.txt").splitlines():
    if line.startswith("== "):
        number, title, minutes, total = line[3:].split("|")
        exam = dict(id=int(number), title=title, minutes=int(minutes), marks=int(total), sections=[])
        mocks.append(exam)
    elif line.startswith("# "):
        title, kind, marks = line[2:].split("|")
        section = dict(title=title, kind=kind, marks=int(marks), questions=[])
        exam["sections"].append(section)
    else:
        n = sum(len(s["questions"]) for s in exam["sections"]) + 1
        q = question(f"M{exam['id']}-{n:02}", section["kind"], lines(line)[0])
        del q["weight"]
        q.pop("hints", None)
        q.update(marks=section["marks"], group=section["title"], difficulty=LEVELS[min(2, exam["id"] - 1)], minutes=max(1, round(section["marks"] * exam["minutes"] / exam["marks"])))
        section["questions"].append(q)
for exam in mocks:
    assert sum(q["marks"] for s in exam["sections"] for q in s["questions"]) == exam["marks"], exam["title"]
exam_questions = [q for e in mocks for s in e["sections"] for q in s["questions"]]
keys = [(q["title"], q["code"], q["answer"]) for q in exam_questions]
assert len(set(keys)) == len(keys)
assert not {q["code"] or q["answer"] for q in exam_questions} & {q["code"] or q["answer"] for q in bank}
assert [[sum(q["marks"] for q in s["questions"]) for s in e["sections"]] for e in mocks] == [[10, 10, 10, 10, 10], [10, 15, 15, 15, 10, 10], [10, 15, 15, 10, 15, 10, 15, 10]]

def parse_body(lid, body):
    """Turn lesson text into blocks. Every example is executed here."""
    blocks, mistake, check = [], "", ["", ""]
    for part in re.split(r"(^```.*?^```$)", body.strip(), flags=re.M | re.S):
        fence = re.match(r"```(\w+)(?: in=([^\n]*))?\n(.*)\n```$", part, re.S)
        if fence:
            kind, answers, src = fence[1], (fence[2] or "").replace(";", "\n"), fence[3]
            if kind == "cmd":
                said = [line.split("> ", 1) for line in src.split("\n")]
                assert all(len(x) == 2 and x[0] in ("win", "mac", "all", "out") for x in said), (lid, src)
                blocks.append(dict(t="cmd", win=[t for k, t in said if k in ("win", "all")], mac=[t for k, t in said if k in ("mac", "all")], out="\n".join(t for k, t in said if k == "out")))
                continue
            if kind == "pkg":
                src, shown = src.split("\n--\n")
                # tests/packages.py runs these with the packages installed.
                blocks.append(dict(t="code", kind=kind, code=src, output=shown))
                continue
            block = dict(t="code", kind=kind, code=src)
            if answers:
                block["answers"] = answers
            if kind == "run":
                block["output"] = good(src, answers)
            elif kind == "error":
                got = execute(src, answers)
                assert got["error"] and got["error"]["type"] != "Limit", (lid, src, got)
                block["output"] = (got["output"] + got["error"]["type"] + ": " + got["error"]["message"]).strip()
            elif kind == "endless":
                assert execute(src)["error"]["type"] == "Limit", (lid, src)
                block["output"] = "This program never ends. Press Stop, or wait for the time limit."
            else:
                assert kind in ("show", "colab"), kind
            blocks.append(block)
            continue
        for para in filter(None, (p.strip() for p in part.split("\n\n"))):
            for row in re.split(r"\n(?=[!?=] )", para):
                if row.startswith("## "):
                    first, _, rest = row.partition("\n")
                    blocks.append(dict(t="h", text=first[3:]))
                    row = rest
                    if not row:
                        continue
                if row.startswith(":::"):
                    blocks.append(dict(t="widget", name=row[3:].strip()))
                elif row.startswith("- "):
                    blocks.append(dict(t="ul", items=[x[2:] for x in row.split("\n")]))
                elif row.startswith("! "):
                    mistake = row[2:]
                elif row.startswith("? "):
                    check[0] = row[2:]
                elif row.startswith("= "):
                    check[1] = row[2:]
                else:
                    blocks.append(dict(t="p", text=row.replace("\n", " ")))
    assert mistake and all(check), lid
    return blocks, mistake, check


lessons = []
for file in "kegpabcdt":
    for chunk in re.split(r"^=== ", read(f"lessons-{file}.md"), flags=re.M)[1:]:
        head, body = chunk.split("\n", 1)
        lid, title, chapter, delivery, minutes, req, docs, notebook = [x.strip() for x in head.split("|")]
        blocks, mistake, check = parse_body(lid, body)
        lessons.append(dict(id=lid, title=title, chapter=int(chapter), delivery=delivery, minutes=int(minutes), req=int(req),
                            reading=[d.strip() if d.strip().startswith("http") else DOCS + d.strip() + ".html" for d in docs.split(",")],
                            notebook=notebook if "/" in notebook else "supplementary/" + notebook,
                            blocks=blocks, mistake=mistake, check=check))
assert [sum(l["id"][0] == k for l in lessons) for k in "ABCDT"] == [8, 9, 11, 10, 2]

# Structured questions: several parts on one situation, as in published university papers.
structured = []
for chunk in re.split(r"^=== ", read("structured.md"), flags=re.M)[1:]:
    head, body = chunk.split("\n", 1)
    uid, title, req, minutes = [x.strip() for x in head.split("|")]
    intro_text, *raw_parts = re.split(r"^-- ", body, flags=re.M)

    def fences(text):
        return dict(re.findall(r"^```(\w+)\n(.*?)\n```$", text, re.M | re.S)), re.sub(r"^```.*?^```\n?", "", text, flags=re.M | re.S).strip()
    shown, context = fences(intro_text)
    parts = []
    for raw in raw_parts:
        first, _, rest = raw.partition("\n")
        kind, marks, level, prompt = [x.strip() for x in first.split("|", 3)]
        blocks, text = fences(rest)
        assert level in ("Pass", "Merit", "Distinction") and kind in ("print", "written", "code"), uid
        part = dict(kind=kind, marks=int(marks), level=level, prompt=prompt)
        rows = text.split("\n")
        part["why"] = " ".join(r[2:] for r in rows if r.startswith(("? ", "= ")))
        if kind == "print":
            part["output"] = good(blocks["answer"])
        elif kind == "written":
            part["rubric"] = [dict(text=re.sub(r" \(\d marks?\)$", "", r[2:]), marks=int(re.search(r"\((\d) marks?\)$", r)[1])) for r in rows if r.startswith("- ")]
            assert sum(r["marks"] for r in part["rubric"]) == part["marks"], (uid, prompt)
        else:
            before, driver = blocks.get("before", ""), blocks.get("driver", "")
            tests = [dict(zip(("call", "expected"), t.split(" => "))) for t in blocks["tests"].split("\n")]
            full = "\n\n".join(filter(None, [before, blocks["solution"], driver]))
            # Expected values were written by hand, so this is an independent check of the solution.
            for source, ok in ((full, True), ("\n\n".join(filter(None, [before, blocks["starter"].replace("____", "1"), driver])), False)):
                with workspace():
                    got = harness.grade(dict(source=source, tests=tests))
                assert (got["passed"] == got["total"]) == ok, (uid, prompt, got)
            part.update(starter=blocks["starter"], solution=blocks["solution"], before=before, driver=driver, tests=tests)
        assert part["why"], (uid, prompt)
        parts.append(part)
    topic = item[int(req)]
    structured.append(dict(id=uid, title=title, req=int(req), minutes=int(minutes), marks=sum(p["marks"] for p in parts), topic=topic["category"],
                           subtopic=topic["name"], lesson=topic["lesson"], context=context, code=shown.get("show", ""), parts=parts))
assert [q["id"] for q in structured] == [f"U{i:02}" for i in range(1, 17)]

reference = []
for name, meaning, cause, prevent, broken, fixed, task, start, target, solution in lines(read("exceptions.txt")):
    got = execute(broken)
    assert got["error"] and got["error"]["type"] == name, (name, got)
    assert issubclass(getattr(builtins, name), BaseException)
    assert good(solution) == target, name
    first = execute(start)
    assert first["error"] or first["output"].rstrip("\n") != target, name
    reference.append(dict(name=name, meaning=meaning, cause=cause, prevent=prevent, broken=broken, message=name + ": " + got["error"]["message"],
                          fixed=fixed, output=good(fixed), task=task, start=start, target=target, solution=solution))
assert len(reference) == 15

# Describe each mode by trying it, instead of trusting a table.
modes = []
use = dict(r="Read an existing text file.", w="Start a text file again from nothing.", a="Add to the end of a text file.", x="Create a new text file and refuse to overwrite.",
           rb="Read bytes such as an image.", wb="Write bytes such as an image.")
use.update({"r+": "Read and change an existing file, starting at the beginning.", "w+": "Empty the file, then write and read it back.", "a+": "Read the file and add to its end."})
for mode in ["r", "w", "a", "x", "r+", "w+", "a+", "rb", "wb"]:
    with workspace():
        Path("old").write_text("abc")
        try:
            open("new", mode).close()
            creates = True
        except FileNotFoundError:
            creates = False
        try:
            with open("old", mode) as f:
                can = [f.readable(), f.writable()]
            keeps = "Kept" if Path("old").read_text() == "abc" else "Erased on opening"
        except FileExistsError:
            with open("another", mode) as f:
                can = [f.readable(), f.writable()]
            keeps = "Refuses to open"
        modes.append(dict(mode=mode, read=can[0], write=can[1], creates=creates, existing=keeps, use=use[mode]))
assert [m["existing"] for m in modes] == ["Kept", "Erased on opening", "Kept", "Refuses to open", "Kept", "Erased on opening", "Kept", "Kept", "Erased on opening"]

compare = [
    ["for", "You have the items or know the count.", "for n in [3, 8, 5]:\n    print(n)"],
    ["while", "You know when to stop but not how many passes it takes.", "n = 20\nwhile n > 3:\n    print(n)\n    n //= 2"],
    ["nested", "You need rows and columns, or every pair.", "for row in \"AB\":\n    for seat in (1, 2):\n        print(row, seat)"],
    ["break", "The remaining items cannot change the answer.", "for n in [3, 8, 5]:\n    if n > 6:\n        break\n    print(n)\nprint(\"after the loop\")"],
    ["continue", "This item is not needed, but later ones may be.", "for n in [3, 8, 5]:\n    if n > 6:\n        continue\n    print(n)\nprint(\"after the loop\")"],
    ["return", "A function has found its answer.", "def first_big(items):\n    for n in items:\n        if n > 6:\n            return n\n    return None\n\nprint(first_big([3, 8, 5]))"]]
compare = [dict(name=a, use=b, code=c, output=good(c)) for a, b, c in compare]

table_code = "count = 1\n\nwhile count <= 5:\n    print(count)\n    count += 1"
table, seen = [], ""
got = record(table_code)
for i, s in enumerate(got["steps"]):
    value = next((v["value"] for v in s["stack"][0]["values"] if v["name"] == "count"), None)
    if s["conditions"]:
        table.append(dict(pass_=len(table) + 1, value=value, condition=s["conditions"][0]["value"], printed="", updated=""))
    if s["event"] == "line" and s["line"] == 5:
        after = next(v["value"] for v in got["steps"][i + 1]["stack"][0]["values"] if v["name"] == "count")
        table[-1].update(printed=s["output"][len(seen):].strip(), updated=after)
        seen = s["output"]
assert len(table) == 6 and table[-1]["condition"] is False and [t["printed"] for t in table] == ["1", "2", "3", "4", "5", ""]

# Describe each data type by trying it.
types = []
for example, empty, purpose in [("7", "0", "Whole numbers"), ("7.5", "0.0", "Decimal numbers"), ("True", "False", "Yes or no"), ("'pen'", "''", "Text"), ("[1, 2]", "[]", "A list you can change"),
                                ("(1, 2)", "()", "A fixed group"), ("{1, 2}", "set()", "Unique values"), ("{'a': 1}", "{}", "Look up by name"), ("None", None, "No value"), ("b'ab'", "b''", "Raw bytes")]:
    value = ast.literal_eval(example)
    try:
        hash(value)
        changeable = False
    except TypeError:
        changeable = True
    if empty:
        assert not eval(empty) and type(eval(empty)) is type(value)
    types.append(dict(name=type(value).__name__, example=example, use=purpose, ordered=hasattr(value, "__getitem__") and type(value) is not dict, changeable=changeable, falsy=empty or "None"))
assert [t["name"] for t in types if t["changeable"]] == ["list", "set", "dict"] and [t["name"] for t in types if t["ordered"]] == ["str", "list", "tuple", "bytes"]

growth = []
for n in (8, 16, 1000):
    halvings, left = 0, n
    while left > 1:
        left //= 2
        halvings += 1
    growth.append(dict(n=n, one=1, log=halvings, linear=n, square=n * n))

legb = []
for title, code, scopes, probes in [
    ("Four different places", "place = \"global\"\n\ndef outer():\n    color = \"enclosing\"\n\n    def inner():\n        size = \"local\"\n        LOOK\n\n    inner()\n\nouter()",
     dict(L={"size": "'local'"}, E={"color": "'enclosing'"}, G={"place": "'global'", "outer": "function outer()"}), ["size", "color", "place", "len", "price"]),
    ("The same name three times", "x = 1\n\ndef outer():\n    x = 2\n\n    def inner():\n        x = 3\n        LOOK\n\n    inner()\n\nouter()",
     dict(L={"x": "3"}, E={"x": "2"}, G={"x": "1", "outer": "function outer()"}), ["x", "outer", "print"]),
    ("A hidden built-in", "sum = 10\n\ndef outer():\n    x = 2\n\n    def inner():\n        LOOK\n\n    inner()\n\nouter()",
     dict(L={}, E={"x": "2"}, G={"sum": "10", "outer": "function outer()"}), ["sum", "max", "x"])]:
    for name in probes:
        where = next((k for k in "LEG" if name in scopes[k]), "B" if hasattr(builtins, name) else None)
        # Referring to an enclosing name makes it visible to inner, so test real execution.
        got = execute(code.replace("LOOK", f"print(repr({name}))"))
        if where is None:
            assert got["error"]["type"] == "NameError"
        else:
            shown = got["output"].strip()
            assert shown.startswith("<") if where == "B" or name == "outer" else shown == scopes[where][name], (title, name, got)
    # inner must be visible as an enclosing name too.
    scopes["E"]["inner"] = "function inner()"
    legb.append(dict(title=title, code=code.replace("LOOK", "print(NAME)"), scopes=scopes, names=probes))

scope_code = "x = 10\n\ndef example():\n    x = 5\n    print(x)\n\nexample()\nprint(x)"
flow_code = "values = [100, 50, 25]\ntext = input()\ntry:\n    n = int(text)\n    result = values[n] / n\nexcept ValueError:\n    print(\"Type a whole number.\")\nexcept ZeroDivisionError:\n    print(\"Zero is not allowed.\")\nelse:\n    print(\"Result:\", result)\nfinally:\n    print(\"Cleanup finished.\")\nprint(\"The program continues.\")"
for value, kind in [("2", None), ("0", None), ("two", None), ("9", "IndexError")]:
    error = execute(flow_code, value)["error"]
    assert (error and error["type"]) == kind, (value, error)

for s in syllabus:
    n, kinds = s["id"], {35: "predict", 36: "identify fix", 37: "complete", 38: "write", 39: "write"}
    if n < 35:
        pool = [q for q in bank if q["req"] == n]
    elif n == 38:
        pool = [q for q in bank if q["id"][0] == "W"]
    elif n == 39:
        pool = [q for q in bank if q["id"][0] == "R"]
    elif n == 40:
        pool = bank
    else:
        pool = [q for q in bank if q["kind"] in kinds[n].split()]
    s["questions"] = len(pool)
    assert len(pool) >= 2, (n, len(pool))
    s["question"] = "/exam-preparation/q/" + pool[0]["id"]

# Two questions from each teaching category, chosen to be quick to answer.
diagnostic = []
for low, high in [(1, 7), (8, 13), (14, 20), (21, 25), (26, 30), (31, 34)]:
    pool = sorted((q for q in bank if q["kind"] == "predict" and low <= q["req"] <= high), key=lambda q: (LEVELS.index(q["difficulty"]), len(q["code"])))
    diagnostic += [pool[0]["id"], pool[len(pool) // 2]["id"]]
assert len(set(diagnostic)) == 12

write("src/exam/bank.json", dict(questions=bank, practice=practice + extra, diagnostic=diagnostic))
write("src/exam/mocks.json", mocks)
write("src/exam/structured.json", structured)
write("src/exam/lessons.json", dict(lessons=lessons, reference=reference, modes=modes, types=types, growth=growth, compare=compare, table=dict(code=table_code, rows=table),
                                    legb=legb, builtins=[n for n in dir(builtins) if not n.startswith("_")], scope=dict(code=scope_code, trace=record(scope_code)), flow=flow_code))
write("src/exam/syllabus.json", syllabus)
write("src/exam/outline.json", [dict(id=l["id"], title=l["title"], chapter=l["chapter"], session=dict(A="03", B="05", C="06", D="06", T="08", E="01", G="04", P="", K="01")[l["id"][0]], delivery=l["delivery"]) for l in lessons])


# ---------------------------------------------------------------- notebooks
def md(text):
    return new_markdown_cell(text)


def code(text, expected=None):
    cell = new_code_cell(text)
    if expected is not None:
        cell.metadata["expected"] = expected
    return cell


def save(path, cells, script=True):
    for i, c in enumerate(cells):
        # Chapter sections keep the ids that the reading map points to.
        if not c.id.startswith("lab-"):
            c.id = f"cell-{i}"
    book = new_notebook(cells=cells, metadata=dict(kernelspec=dict(name="python3", language="python", display_name="Python 3"), language_info=dict(name="python")))
    nb.validate(book)
    target = ROOT / "notebooks" / (path + ".ipynb")
    target.parent.mkdir(parents=True, exist_ok=True)
    nb.write(book, target)
    if not script:
        return
    text = []
    for c in cells:
        notes = c.cell_type == "markdown" or "colab" in c.metadata.get("tags", [])
        text.append("\n".join("# " + x if x else "#" for x in c.source.split("\n")) if notes else "# %%\n" + c.source)
    script = "\n\n".join(text) + "\n"
    compile(script, path, "exec")
    target.with_suffix(".py").write_text(script, encoding="utf8", newline="\n")


CHECK = '''def check(calls):
    """Compare each call with its expected result. Unfinished work is reported, not raised."""
    passed = 0
    for text, expected in calls:
        try:
            got = eval(text)
        except Exception as error:
            got = type(error).__name__ + ": " + str(error)
        ok = got == expected and type(got) is type(expected)
        passed += ok
        print("PASS" if ok else "TRY AGAIN", text, "| expected", repr(expected), "| got", repr(got))
    print(passed, "of", len(calls), "passed")'''


def fence(src, lang="python"):
    return f"```{lang}\n{src}\n```"


def opening(title, goals, solution):
    return [md(f"# {title}\n**{BRAND}**\n\n" + ("Solution notebook. Try the student notebook first." if solution else "Student notebook. Save a copy in Drive before you start.")
               + "\n\nFiles created here are temporary. Download anything you want to keep. Use invented data only."),
            md("## Learning objectives\n" + "\n".join("- " + g for g in goals))]


def lesson_cells(l):
    out = [md(f"## {l['title']}")]
    for b in l["blocks"]:
        if b["t"] == "p":
            out.append(md(b["text"]))
        elif b["t"] == "h":
            out.append(md("### " + b["text"]))
        elif b["t"] == "ul":
            out.append(md("\n".join("- " + i for i in b["items"])))
        elif b["t"] == "cmd":
            same = b["win"] == b["mac"]
            out.append(md("In the terminal:\n\n" + fence("\n".join(b["win"]), "text") if same else "\n\n".join(
                f"{name}:\n\n" + fence("\n".join(b[k]), "text") for k, name in (("win", "Windows"), ("mac", "Mac")) if b[k])))
            if b["out"]:
                out.append(md("You should see something like this:\n\n" + fence(b["out"], "text")))
        elif b["t"] == "widget":
            extra = {"commands-pdf": "A printable list of these commands is on the course website, under Downloads.",
                "modes": "| Mode | Read | Write | Creates | Existing content | Use |\n|---|---|---|---|---|---|\n" + "\n".join(
                f"| `{m['mode']}` | {'yes' if m['read'] else 'no'} | {'yes' if m['write'] else 'no'} | {'yes' if m['creates'] else 'no'} | {m['existing']} | {m['use']} |" for m in modes),
                "loop-table": "| Test | count | Condition | Printed | Updated count |\n|---|---|---|---|---|\n" + "\n".join(
                f"| {t['pass_']} | {t['value']} | {t['condition']} | {t['printed'] or '-'} | {t['updated'] or '-'} |" for t in table),
                "compare": "\n\n".join(f"**{c['name']}** - {c['use']}\n\n{fence(c['code'])}\nOutput:\n\n{fence(c['output'], 'text')}" for c in compare),
                "types": "| Type | Example | Used for | Has positions | Changeable | Counts as false |\n|---|---|---|---|---|---|\n" + "\n".join(
                f"| {t['name']} | `{t['example']}` | {t['use']} | {'yes' if t['ordered'] else 'no'} | {'yes' if t['changeable'] else 'no'} | `{t['falsy']}` |" for t in types),
                "growth": "| Items | O(1) | O(log n) | O(n) | O(n²) |\n|---|---|---|---|---|\n" + "\n".join(f"| {g['n']:,} | {g['one']} | {g['log']} | {g['linear']:,} | {g['square']:,} |" for g in growth),
                "exceptions": "\n\n".join(f"**{r['name']}** - {r['meaning']} {r['cause']}\n\n{fence(r['broken'])}\n`{r['message']}`\n\nCorrected:\n\n{fence(r['fixed'])}\n{r['prevent']}" for r in reference)}
            out.append(md(extra.get(b["name"], "The course website has an interactive version of this step.")))
        elif b["kind"] in ("colab", "pkg"):
            src = b["code"].replace('import matplotlib\nmatplotlib.use("Agg")\n', "").replace('print("chart saved")', "plt.show()")
            cell = new_code_cell(src)
            cell.metadata["tags"] = [b["kind"]]
            out.append(cell)
        elif b["kind"] == "run":
            src = b["code"]
            if "answers" in b:
                src = "# Sample answers. Change ask( to input( to type your own.\nanswers = iter(" + repr(b["answers"].split("\n")) + ")\ndef ask(prompt=''):\n    answer = next(answers)\n    print(prompt + answer)\n    return answer\n\n" + src.replace("input(", "ask(")
            out.append(code(src, b["output"]))
        else:
            label = {"error": "This program stops with an error:", "endless": "This program never ends. Do not run it without a stop button:", "show": "Example:"}[b["kind"]]
            out.append(md(label + "\n\n" + fence(b["code"], "text" if b["kind"] == "show" else "python") + ("\n\n`" + b["output"].split("\n")[-1] + "`" if b["kind"] == "error" else "")))
    out.append(md("**Common mistake.** " + l["mistake"]))
    return out


def merge(cells):
    """Join neighbouring markdown cells so the notebook reads as prose."""
    out = []
    for c in cells:
        if out and c.cell_type == "markdown" and out[-1].cell_type == "markdown" and not c.source.startswith(("## ", "# ")):
            out[-1].source += "\n\n" + c.source
        else:
            out.append(c)
    return out


def task_cells(q, solution, number=None):
    head = f"### {q['id']}. {q['title']}\n" + f"{q['difficulty']} / {q['marks']} marks / about {q['minutes']} minutes / {q['subtopic']}\n\n{q['prompt']}"
    kind, out = q["kind"], []
    if kind == "write":
        shown = "\n".join(f"- `{t['call']}` returns `{t['expected']}`" for t in q["tests"][:q["samples"]])
        out.append(md(head + f"\n\nSignature: `{q['signature']}`\n\n{q['needs']}\n\nSample results:\n{shown}"))
        tests = "[\n" + "".join(f"    ({t['call']!r}, {t['expected']}),\n" for t in q["tests"]) + "]"
        if solution:
            out += [code(q["answer"]), md("**Why it works.** " + q["why"] + "\n\n**Steps for the first case**\n" + "\n".join("- " + s for s in q["steps"][1:]) + "\n\n**Watch out.** " + q["mistake"]),
                    code("\n".join(f"assert {t['call']} == {t['expected']}" for t in q["tests"]) + "\nprint('All " + str(len(q["tests"])) + " tests passed')", f"All {len(q['tests'])} tests passed")]
            if "alternative" in q:
                out += [md("**Another approach.** It passes the same tests."), code(q["alternative"] + "\n\n" + "\n".join(f"assert {t['call']} == {t['expected']}" for t in q["tests"]))]
        else:
            out += [code(q["starter"]), code("check(" + tests + ")")]
        return out
    if kind == "mcq":
        text = head.replace(q["prompt"], (fence(q["code"]) + "\n\n" if q["code"] else "") + "\n".join(f"{'ABCD'[i]}. `{o}`  " for i, o in enumerate(q["options"])))
        out.append(md(text))
        out.append(md(f"**Answer: {'ABCD'[q['right']]}.** {q['why']}\n\n**Watch out.** {q['mistake']}") if solution else code("answer = ''  # A, B, C or D"))
        return out
    out.append(md(head + "\n\n" + fence(q["code"]) + ("" if kind == "predict" else "\n\nExpected output:\n\n" + fence(q["output"], "text"))))
    if not solution:
        blank = {"predict": "# Write your prediction as comments first.\n# Then paste the program below and compare.\n", "identify": "# Line number:\n# Kind of error (syntax, runtime or logical):\n# Cause:\n\n# Corrected program:\n",
                 "fix": "# Corrected program:\n", "complete": "# Completed program:\n"}[kind]
        return out + [code(blank)]
    text = {"predict": "**Expected output**\n\n" + fence(q["output"], "text"), "identify": f"**Line {q.get('line')}. {q.get('category')}.** {q.get('seen')}", "fix": f"**Line {q.get('line')}.** {q.get('seen')}",
            "complete": f"**Missing part:** `{q['answer']}`" if "\n" not in q["answer"] else "**Missing part:**\n\n" + fence(q["answer"])}[kind]
    out.append(md(text + "\n\n**Why.** " + q["why"] + "\n\n**Step by step**\n" + "\n".join("- " + s for s in q["steps"]) + "\n\n**Watch out.** " + q["mistake"]))
    return out + [code({"predict": q["code"], "complete": q.get("full")}.get(kind, q["answer"]), q["output"])]


ASSESS = "## Self-assessment\n- Which task took the longest, and which rule would have helped?\n- Repeat every task you could not finish without looking at the solution, on a different day.\n- Move on when you can solve four out of five tasks unaided."


def both(folder, name, title, goals, teaching, tasks):
    for solution in (False, True):
        cells = opening(title, goals, solution) + [c for l in teaching for c in lesson_cells(l)]
        cells += [md("## Practice"), code(CHECK)]
        for q in tasks:
            cells += task_cells(q, solution)
        if teaching:
            cells.append(md("## Quick checks\n" + "\n".join(f"- {l['check'][0]}" + (f" **{l['check'][1]}**" if solution else "") for l in teaching)))
        cells.append(md(ASSESS))
        save(f"{folder}/" + ("solutions/" if solution else "") + name, merge(cells))


L = {l["id"]: l for l in lessons}
by = {q["id"]: q for q in practice + bank}
loops = [q for q in practice if q["group"] == "Loops"]
nested = [q for q in loops if q["req"] == 11]
exits = [q for q in loops if q["req"] == 12]
whiles = [q for q in loops if q["req"] == 10]
scope = [q for q in practice if q["group"] == "Scope and functions"]
closures = [q for q in scope if "nonlocal" in q["answer"] or q["id"] in ("S03", "S05", "S06", "S07", "S19")]
file_tasks = [q for q in practice if q["group"] == "Files"]
tables = [q for q in file_tasks if "csv" in q["answer"] or "json" in q["answer"]]
rest = lambda pool, used: [q for q in pool if q not in used]  # noqa: E731
sup = [
    ("01_while_loops", "While loops", ["Write a loop with a start, a condition and an update.", "Validate input and end a menu safely.", "Find the cause of an endless loop."], ["A-1", "A-2", "A-6", "A-7"], whiles),
    ("02_break_and_continue", "Break and continue", ["Leave a loop as soon as the answer is known.", "Skip one item without ending the loop.", "Choose between for, while, break, continue and return."], ["A-3", "A-4", "A-8"], exits),
    ("03_nested_loops", "Nested loops", ["Count the passes of nested loops.", "Print patterns and tables.", "Visit every cell of a two-dimensional list."], ["A-5"], nested),
    ("04_variable_scope", "Variable scope", ["Tell local names from global names.", "Replace global state with arguments and return values.", "Explain shared lists and mutable defaults."], ["B-1", "B-2", "B-3", "B-4", "B-8", "B-9"], rest(scope, closures)),
    ("05_legb_rule", "Enclosing scope and the LEGB rule", ["Follow a name through four scopes.", "Write a closure and rebind with nonlocal.", "Recognise shadowed names."], ["B-5", "B-6", "B-7"], closures),
    ("06_exception_handling", "Exception handling", ["Read a traceback.", "Handle expected failures with try, except, else and finally.", "Raise clear exceptions."], [f"C-{i}" for i in range(1, 12)], [q for q in practice if q["group"] == "Exceptions"]),
    ("07_file_handling", "File handling", ["Choose the correct file mode.", "Read, write and append text safely.", "Recover from missing and damaged files."], ["D-1", "D-2", "D-3", "D-4", "D-5", "D-6", "D-9", "D-10"], rest(file_tasks, tables)),
    ("08_csv_and_json", "CSV and JSON", ["Read and write CSV records.", "Save and load nested data as JSON.", "Report malformed records."], ["D-7", "D-8"], tables),
    ("09_testing_and_assertions", "Testing and assertions", ["Write assertions for ordinary and boundary cases.", "Test that bad input is refused.", "Use doctest and unittest."], ["T-1"], [q for q in bank if q["req"] == 30] + [by["K05"], by["W07"], by["O07"]]),
    ("10_code_tracing", "Code tracing", ["Build a trace table.", "Find the first wrong value.", "Follow function calls and returns."], ["T-2"], [q for q in bank if q["kind"] == "predict" and q["req"] in (9, 10, 11, 12, 24, 25)])]
assert sorted(q["id"] for s in sup[:8] for q in s[4]) == sorted(q["id"] for q in practice)
for name, title, goals, ids, tasks in sup:
    assert tasks, name
    both("supplementary", name, title, goals, [L[i] for i in ids], tasks)
of = lambda *ids: [q for q in extra if q["lesson"].split("/")[-1] in ids]  # noqa: E731
for name, title, goals, ids in [
        ("11_data_types", "Python data types", ["Name the type of any value.", "Convert safely between types.", "Handle decimals, None and dates correctly."], ["E-1", "E-2", "E-3"]),
        ("12_stacks_and_queues", "Stacks and queues", ["Choose between last in, first out and first in, first out.", "Use a list as a stack and a deque as a queue."], ["G-1", "G-2"]),
        ("13_searching_and_speed", "Searching, sorting and speed", ["Search a sorted list by halving.", "Explain Big-O with an everyday example."], ["G-3", "G-4"])]:
    both("supplementary", name, title, goals, [L[i] for i in ids], of(*ids))
for l in lessons:
    if l["id"][0] == "P":
        assert len(of(l["id"])) == 3, l["id"]
        both("go-further", l["notebook"].split("/")[1], l["title"], ["Explain the idea in one sentence.", "Use it in a small program.", "Know when a simpler tool is enough."], [l], of(l["id"]))
for name, title, goals, ids in [
        ("01_command_line", "Install Python and use the command line", ["Check your Python installation.", "Move between folders and run a program.", "Choose and set up an IDE."], ["K-1", "K-2", "K-3"]),
        ("02_packages_and_environments", "Packages and virtual environments", ["Use the standard library.", "Install a package safely.", "Keep each project in its own environment.", "Solve common setup problems."], ["K-4", "K-5", "K-6", "K-8"]),
        ("03_useful_packages", "Six useful packages", ["Get data from the web.", "Work with a table and a chart.", "Read and write Excel files."], ["K-7"]),
        ("04_git_and_clean_code", "Git and clean code", ["Save versions of a project.", "Write code that others can read."], ["K-9", "K-10"])]:
    both("toolkit", name, title, goals, [L[i] for i in ids], of(*ids))
assert sorted({l["notebook"] for l in lessons if l["id"][0] in "EGP"}) == sorted(["supplementary/11_data_types", "supplementary/12_stacks_and_queues", "supplementary/13_searching_and_speed"] + [l["notebook"] for l in lessons if l["id"][0] == "P"])
exams = [("01_predict_the_output", "Predict the output", "P"), ("02_identify_errors", "Identify errors", "I"), ("03_fix_the_code", "Fix the code", "K"), ("04_complete_the_code", "Complete the code", "C"),
         ("05_write_functions", "Write functions independently", "W"), ("06_programming_problems", "Programming problems", "R"), ("07_oop_practice", "Object-oriented practice", "O"), ("08_files_and_exceptions", "Files and exceptions", "H")]
for name, title, prefix in exams:
    both("exam-preparation", name, title, ["Work without running code until your answer is written.", "Compare every step with the explanation.", "Record the topics you need to revise."], [], [q for q in bank if q["id"][0] == prefix])
for e in mocks:
    for solution in (False, True):
        cells = opening(f"Mock examination {e['id']}: {e['title']}", [f"Complete the paper in {e['minutes']} minutes.", f"Total: {e['marks']} marks.", "This is an original practice paper. It is not an official university paper."], solution)
        cells.append(code(CHECK))
        for s in e["sections"]:
            cells.append(md(f"## {s['title']} ({sum(q['marks'] for q in s['questions'])} marks)"))
            for q in s["questions"]:
                cells += task_cells(q, solution)
                if solution:
                    cells.append(md("**Marking**\n" + "\n".join("- " + m for m in q["marking"])))
        cells.append(md(ASSESS))
        save("exam-preparation/" + ("solutions/" if solution else "") + f"{8 + e['id']:02}_mock_exam_{e['id']}", merge(cells))

for solution in (False, True):
    cells = opening("Structured university-style questions", ["Answer several parts about one program or situation.", "Explain your reasoning in writing as well as in code.", "Recognise what separates a Pass, Merit and Distinction answer."], solution) + [code(CHECK)]
    for q in structured:
        cells.append(md(f"## {q['id']}. {q['title']}\n{q['marks']} marks / about {q['minutes']} minutes / {q['subtopic']}\n\n{q['context']}" + ("\n\n" + fence(q["code"]) if q["code"] else "")))
        for letter, p in zip("abcdef", q["parts"]):
            cells.append(md(f"### {q['id']} ({letter}) {p['level']}, {p['marks']} marks\n\n{p['prompt']}"))
            if p["kind"] == "code":
                if p["before"] or p["driver"]:
                    cells.append(md("The next cell contains supporting code for the tests. Run it before your answer."))
                    cells.append(code("\n\n".join(filter(None, [p["before"], p["driver"]]))))
                calls = "[\n" + "".join(f"    ({t['call']!r}, {t['expected']}),\n" for t in p["tests"]) + "]"
                if solution:
                    cells += [code(p["solution"]), code("\n".join(f"assert {t['call']} == {t['expected']}" for t in p["tests"]) + f"\nprint('All {len(p['tests'])} tests passed')", f"All {len(p['tests'])} tests passed"), md("**Why.** " + p["why"])]
                elif "____" in p["starter"]:
                    cells.append(md(fence(p["starter"])))
                    cells += [code("# Write the completed function here.\n"), code("check(" + calls + ")")]
                else:
                    cells += [code(p["starter"]), code("check(" + calls + ")")]
            elif solution:
                cells.append(md((("**Answer**\n\n" + fence(p["output"], "text") + "\n\n") if p["kind"] == "print" else "**Model answer.** ") + p["why"]
                                + ("" if p["kind"] == "print" else "\n\n**Marks**\n" + "\n".join(f"- {r['text']} ({r['marks']})" for r in p["rubric"]))))
            else:
                cells.append(code("# Your answer:\n"))
    cells.append(md(ASSESS))
    save("exam-preparation/" + ("solutions/" if solution else "") + "12_structured_questions", merge(cells))

# Chapter notebooks: the website text, new worked examples and exercises for all 19 chapters.
reader = json.loads((ROOT / "src/reader.json").read_text(encoding="utf8"))
places = {m["id"]: m["cell"] for m in json.loads((ROOT / "src/map.json").read_text(encoding="utf8"))}
drawn = {t["name"]: t["code"] for t in json.loads((ROOT / "src/course.json").read_text(encoding="utf8"))["traces"]}
chapter_tasks = {n: [] for n in range(1, 20)}
for number, kind, *fields in lines(read("chapters.txt")):
    n = int(number)
    q = question(f"Exercise {n}.{len(chapter_tasks[n]) + 1}", kind, fields)
    q["level"] = ["Warm-up", "Core", "Core", "Stretch", "Repair"][len(chapter_tasks[n])]
    chapter_tasks[n].append(q)
assert [len(t) for t in chapter_tasks.values()] == [5] * 18 + [3]
used = [q["code"] or q["answer"] for t in chapter_tasks.values() for q in t]
assert len(set(used)) == 93 and not set(used) & {q["code"] or q["answer"] for q in bank + practice + extra + exam_questions}


def chapter_task(q, solution):
    cells = task_cells(dict(q, difficulty=q["level"], marks=0, minutes=0), solution)
    cells[0].source = re.sub(r" / 0 marks / about 0 minutes", "", cells[0].source)
    return cells


for chunk in re.split(r"^=== ", read("chapters.md"), flags=re.M)[1:]:
    head, body = chunk.split("\n", 1)
    n, title = int(head.split("|")[0]), head.split("|")[1].strip()
    blocks, mistake, check = parse_body(f"Chapter {n}", body)
    sections, seeds = reader[n], nb.read(ROOT / f"seeds/chap{n:02}.ipynb", 4).cells
    for solution in (True, False):
        top = md(f"# {sections[0]['title']}\n**{BRAND}**\n\n" + ("Full notebook with worked examples and solutions. Use the blank notebook first if you want to practise." if solution
                 else "Practice notebook. Read each part, then write the code yourself. Compare with the full notebook when you finish.")
                 + "\n\nSave a copy in Drive before editing. Colab files are temporary. Use invented data only.\n\n## In this notebook\n1. The idea in a nutshell\n2. The chapter, section by section\n3. Exercises" + (" with solutions" if solution else " with automatic checks"))
        cells = [top] + lesson_cells(dict(title="Before you start", blocks=blocks, mistake=mistake))
        cells += [md("## Warm-up lab\nPredict the result, run the cell, and then change one value."), code(seeds[1].source), md(seeds[2].source.replace("## ", "**").split("\n")[0] + "**\n\n" + "\n".join(seeds[2].source.split("\n")[1:]) if seeds[2].source.startswith("## ") else seeds[2].source), code("# Write your version here")]
        if n in (3, 7, 13):
            name = {3: "Scope", 7: "While loop", 13: "File operations"}[n]
            cells += [md("### One more to trace: " + name.lower() + "\nWrite down each value before you run it."), code(drawn[name])]
        cells.append(md("# The chapter, section by section"))
        for s in sections:
            task = re.search(r"Exercise$|Debugging$", s["title"])
            link = f"[Read this section in the original book]({next((m['source'] for m in json.loads((ROOT / 'src/map.json').read_text(encoding='utf8')) if m['id'] == s['key']), 'https://allendowney.github.io/ThinkPython/')})"
            words = f"## {s['title']}\n{s['before']}"
            if not s["code"]:
                cell = md(words + ("\n\n" + s["after"] if s["after"] else "") + "\n\n" + link)
                cell.id = places.get(s["key"], f"lab-x{s['key']}")
                cells.append(cell)
                continue
            fixed = "/workspace" not in s["output"]
            goal = f"\n\nIt should print:\n\n{fence(s['output'], 'text')}" if s["output"] and fixed else ""
            cell = md(words + ("" if solution else ("\n\n**Your turn.** " + s["after"] if s["after"] else "\n\n**Your turn.** Write the code.") + goal) + "\n\n" + link)
            cell.id = places.get(s["key"], f"lab-x{s['key']}")
            cells.append(cell)
            if solution:
                cells += [code(s["code"], s["output"] if fixed else None)] + ([md("**What happened?** " + s["after"])] if s["after"] else [])
                if not task:
                    cells.append(code("# Try your own version here"))
            else:
                cells.append(code("# Write your code here"))
        cells += [md("# Exercises\nThey go from easy to harder. The last one is a program to repair or a small challenge."), code(CHECK)]
        for q in chapter_tasks[n]:
            cells += chapter_task(q, solution)
        cells += [md(f"## Quick check\n{check[0]}" + (f"\n\n**Answer.** {check[1]}" if solution else "\n\nThe answer is in the full notebook.")), md(ASSESS),
                  md(seeds[-1].source + "\n\nThe explanations, examples and exercises in this notebook were written for the Ahmed Salama course. The section order follows the book.")]
        save(("" if solution else "blank/") + f"chap{n:02}", merge(cells), script=False)

for s in syllabus:
    assert (ROOT / "notebooks" / (s["notebook"] + ".ipynb")).exists(), s

# ---------------------------------------------------------------- coverage document
doc = ["# Ahmed Salama | University syllabus coverage", "",
       "This file is generated by `python supplement.py` from supplement/syllabus.txt. The build stops if a notebook is missing, a topic has fewer than two bank questions, or an example does not produce the stated output. The browser tests open every route in the table.", "",
       "Content availability is separate from student mastery. Mastery is calculated in the browser from completed lessons and answered questions.", "",
       "| # | Requirement | Lesson | Interactive | Practice | Assessment | Bank questions | Notebook | Status |", "|---|---|---|---|---|---|---:|---|---|"]
last = ""
for s in syllabus:
    if s["category"] != last:
        last = s["category"]
        doc.append(f"| | **{last}** | | | | | | | |")
    doc.append(f"| {s['id']} | {s['name']} | `#{s['lesson']}` | `#{s['interactive']}` | `#{s['exercise']}` | `#{s['question']}` | {s['questions']} | {s['notebook']} | Available, checked locally |")
doc += ["", "Items 35 to 40 count the bank questions of the matching type, so they overlap with items 1 to 34.", "", "## Missing content", "",
        "Every requirement has a lesson, an interactive example, a practice task, an assessment question and a notebook.", "", "## Not yet verified", "",
        "- Google Colab links. The repository has no published branch, so these addresses cannot be opened yet.",
        "- The hosted GitHub Pages site and the GitHub Actions run.",
        "- Difficulty, timing and wording with real students. An instructor should review these before class.", ""]
(ROOT / "docs/university-syllabus-coverage.md").write_text("\n".join(doc), encoding="utf8", newline="\n")

print(len(used), "chapter exercises,", len(extra), "extra exercises,", len(structured), "structured questions,", sum(len(q["parts"]) for q in structured), "parts,", len(bank), "exam questions,", len(practice), "practice exercises,", len(lessons), "lessons,", len(exam_questions), "mock questions,",
      len(list((ROOT / "notebooks/supplementary").rglob("*.ipynb"))) + len(list((ROOT / "notebooks/exam-preparation").rglob("*.ipynb"))), "notebooks")
print({d: sum(q["difficulty"] == d for q in bank) for d in LEVELS}, {s["id"]: s["questions"] for s in syllabus})

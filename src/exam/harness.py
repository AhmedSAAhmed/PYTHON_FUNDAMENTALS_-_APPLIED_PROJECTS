"""Ahmed Salama | Trace, mark and run student programs. Shared by the site and the build."""
import ast
import io
import json
import sys
import traceback
import types
from contextlib import redirect_stderr, redirect_stdout

NAME = "<program>"
MAX_STEPS = 600
MAX_EVENTS = 400000


class Limit(BaseException):
    """Raised inside a program that exceeds its allowance."""


def show(value, depth=0):
    """Describe a value without calling student-defined __repr__ methods."""
    if depth > 3:
        return "..."
    kind = type(value)
    if kind in (list, tuple, set, frozenset, dict):
        parts = []
        # Sets have no fixed order, so members are sorted to keep the display stable.
        items = value.items() if kind is dict else sorted(value, key=lambda v: (type(v).__name__, show(v, depth + 1))) if kind in (set, frozenset) else value
        for i, item in enumerate(items):
            if i == 20:
                parts.append("...")
                break
            if kind is dict:
                parts.append(show(item[0], depth + 1) + ": " + show(item[1], depth + 1))
            else:
                parts.append(show(item, depth + 1))
        body = ", ".join(parts)
        if kind is list:
            return "[" + body + "]"
        if kind is tuple:
            return "(" + body + ("," if len(value) == 1 else "") + ")"
        if kind is dict:
            return "{" + body + "}"
        return "{" + body + "}" if value and kind is set else kind.__name__ + "(" + ("{" + body + "}" if value else "") + ")"
    if isinstance(value, types.FunctionType):
        return "function " + value.__name__ + "()"
    if isinstance(value, type):
        return "class " + value.__name__
    if getattr(kind, "__module__", "") == "__main__" and not isinstance(value, BaseException):
        fields = getattr(value, "__dict__", {})
        return kind.__name__ + "(" + ", ".join(k + "=" + show(v, depth + 1) for k, v in fields.items()) + ")"
    try:
        text = repr(value)
    except Exception:
        return kind.__name__ + " object"
    if " at 0x" in text:
        text = text.split(" at 0x")[0].lstrip("<")
    return text if len(text) < 160 else text[:157] + "..."


def names(space):
    return [dict(name=k, value=show(v), type=type(v).__name__) for k, v in list(space.items())
            if not k.startswith(("__", ".")) and not isinstance(v, types.ModuleType)]


class Probe(ast.NodeTransformer):
    """Record each test result once, without evaluating the test again."""

    def wrap(self, node):
        self.generic_visit(node)
        call = ast.Call(ast.Name("__probe__", ast.Load()), [ast.Constant(node.lineno), node.test], [])
        node.test = ast.fix_missing_locations(ast.copy_location(call, node.test))
        return node

    visit_If = visit_While = visit_IfExp = wrap


def feeder(text, echo=True):
    answers = iter(text.split("\n") if text else [])

    def ask(prompt=""):
        if echo:
            print(prompt, end="")
        try:
            answer = next(answers)
        except StopIteration:
            raise EOFError("EOF when reading a line") from None
        if echo:
            print(answer)
        return answer
    return ask


def problem(error, source=""):
    """Summarize an exception with the last program line it passed through."""
    line = getattr(error, "lineno", None) if isinstance(error, SyntaxError) else None
    if not line:
        for frame in traceback.extract_tb(error.__traceback__):
            if frame.filename == NAME:
                line = frame.lineno
    message = error.msg if isinstance(error, SyntaxError) else str(error)
    return dict(type=type(error).__name__, message=message, line=line)


def trace(source, answers="", limit=MAX_STEPS):
    """Run source under sys.settrace and return every line, call, return and exception."""
    steps, conditions, output = [], [], io.StringIO()
    result = dict(steps=steps, error=None, limited=False, output="")
    try:
        tree = ast.parse(source, NAME)
        loops = sorted({(n.lineno, n.end_lineno, isinstance(n, ast.While))
                        for n in ast.walk(tree) if isinstance(n, (ast.For, ast.While))})
        compile(source, NAME, "exec")
        code = compile(ast.fix_missing_locations(Probe().visit(tree)), NAME, "exec")
    except (SyntaxError, ValueError) as error:
        result["error"] = problem(error)
        return result
    counts, last, ticks = {}, {}, 0

    def probe(line, value):
        conditions.append(dict(line=line, value=bool(value)))
        key = (id(sys._getframe(1)), line)
        if value and key in counts:
            counts[key] += 1
        return value

    def watch(frame, event, arg):
        nonlocal ticks
        if frame.f_code.co_filename != NAME:
            return None
        # A one-line loop may repeat without new line events, so opcodes are counted too.
        frame.f_trace_opcodes = True
        ticks += 1
        if ticks > MAX_EVENTS // 4:
            raise Limit()
        if event not in ("line", "call", "return", "exception"):
            return watch
        me, line = id(frame), frame.f_lineno
        if event == "call":
            for key in [k for k in counts if k[0] == me]:
                del counts[key]
            last.pop(me, None)
        if event == "line":
            before = last.get(me)
            for start, end, is_while in loops:
                if line == start and (before is None or not start <= before <= end):
                    counts[me, start] = 0
                if not is_while and before == start and start < line <= end and (me, start) in counts:
                    counts[me, start] += 1
            last[me] = line
        if len(steps) >= limit:
            raise Limit()
        stack, f = [], frame
        while f:
            if f.f_code.co_filename == NAME:
                module = f.f_code.co_name == "<module>"
                body = not f.f_code.co_flags & 1  # Class bodies are not optimized function code.
                stack.append(dict(name="Global" if module else "class " + f.f_code.co_name if body else f.f_code.co_name + "()", line=f.f_lineno,
                                  values=names(f.f_globals if module else f.f_locals)))
            f = f.f_back
        step = dict(line=line, event=event, stack=stack[::-1], output=output.getvalue()[-4000:],
                    conditions=conditions[:],
                    loops=[dict(line=s, count=counts[me, s]) for s, e, _ in loops
                           if s <= line <= e and counts.get((me, s))])
        conditions.clear()
        if event == "return":
            step["returned"] = show(arg)
        if event == "exception":
            step["exception"] = arg[0].__name__ + ": " + str(arg[1])
        steps.append(step)
        return watch

    space = {"__name__": "__main__", "input": feeder(answers), "__probe__": probe}
    before = sys.gettrace()
    try:
        with redirect_stdout(output), redirect_stderr(output):
            sys.settrace(watch)
            try:
                exec(code, space)
            finally:
                sys.settrace(before)
    except Limit:
        result["limited"] = True
    except BaseException as error:
        result["error"] = problem(error)
    # The injected input function and probe are not student names.
    for step in steps:
        for item in step["stack"]:
            if item["name"] == "Global":
                item["values"] = [v for v in item["values"] if not (v["name"] == "input" and v["value"].startswith("function ask"))]
    result["output"] = output.getvalue()
    return result


def bounded(action):
    """Run action with an instruction allowance so an endless loop becomes a result."""
    count = 0

    def watch(frame, event, arg):
        nonlocal count
        if frame.f_code.co_filename != NAME:
            return None
        frame.f_trace_opcodes = True
        count += 1
        if count > MAX_EVENTS:
            raise Limit()
        return watch
    before = sys.gettrace()
    sys.settrace(watch)
    try:
        return action()
    finally:
        sys.settrace(before)


def run(source, answers=""):
    """Return printed text and an error summary."""
    output, error = io.StringIO(), None
    try:
        code = compile(source, NAME, "exec")
        space = {"__name__": "__main__", "input": feeder(answers)}
        with redirect_stdout(output), redirect_stderr(io.StringIO()):
            bounded(lambda: exec(code, space))
    except Limit:
        error = dict(type="Limit", message="Stopped after too many steps. Check that the loop condition can become false.", line=None)
    except BaseException as e:
        error = problem(e)
    return dict(output=output.getvalue(), error=error)


def tidy(text):
    return "\n".join(line.rstrip() for line in text.strip("\n").split("\n"))


def same(a, b):
    """Compare values and types so 1, 1.0 and True stay distinct inside containers."""
    if type(a) is not type(b):
        return False
    if isinstance(a, float):
        return a == b or abs(a - b) <= 1e-9 * max(abs(a), abs(b))
    if isinstance(a, (list, tuple)):
        return len(a) == len(b) and all(map(same, a, b))
    if isinstance(a, dict):
        return list(a) == list(b) and all(same(a[k], b[k]) for k in a) or a.keys() == b.keys() and all(same(a[k], b[k]) for k in a)
    return a == b


def grade(job):
    """Mark one job. Output jobs compare text. Call jobs compare returned values."""
    source = job["source"]
    if "expected" in job:
        got = run(source, job.get("answers", ""))
        ok = got["error"] is None and tidy(got["output"]) == tidy(job["expected"])
        return dict(passed=int(ok), total=1, cases=[dict(label="Program output", ok=ok, expected=job["expected"],
                    got=got["output"] or "", error=got["error"])])
    cases = []
    for test in job["tests"]:
        import copy
        output, error, value, ok = io.StringIO(), None, None, False
        try:
            code = compile(source, NAME, "exec")
            call = compile(test["call"], "<test>", "eval")
            space = {"__name__": "__main__", "input": feeder("")}

            def attempt():
                exec(code, space)
                return eval(call, space)
            with redirect_stdout(output), redirect_stderr(io.StringIO()):
                value = copy.deepcopy(bounded(attempt))
            ok = same(value, ast.literal_eval(test["expected"]))
        except Limit:
            error = dict(type="Limit", message="Stopped after too many steps.", line=None)
        except BaseException as e:
            error = problem(e)
        cases.append(dict(label=test["call"], ok=ok, expected=test["expected"], got="" if error else show(value), error=error))
    return dict(passed=sum(c["ok"] for c in cases), total=len(cases), cases=cases)


def files(job):
    """Run source in a folder holding the supplied virtual files and return the folder."""
    import base64
    import os
    import shutil
    from pathlib import Path
    root = Path(job.get("root", "/home/pyodide/lab"))
    if root.exists():
        shutil.rmtree(root)
    root.mkdir(parents=True)
    home = os.getcwd()
    for name, body in job["files"].items():
        path = root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(base64.b64decode(body["b64"]) if "b64" in body else body["text"].encode("utf-8"))
    os.chdir(root)
    try:
        got = run(job["source"], job.get("answers", ""))
    finally:
        os.chdir(home)
    found = {}
    for path in sorted(root.rglob("*")):
        if path.is_file():
            raw = path.read_bytes()
            try:
                found[path.relative_to(root).as_posix()] = dict(text=raw.decode("utf-8"))
            except UnicodeDecodeError:
                found[path.relative_to(root).as_posix()] = dict(b64=base64.b64encode(raw).decode())
    return dict(got, files=found)


def serve(text):
    """Entry point used by the browser worker."""
    job = json.loads(text)
    kind = job["kind"]
    if kind == "trace":
        return json.dumps(trace(job["source"], job.get("answers", "")))
    if kind == "grade":
        return json.dumps([grade(j) for j in job["jobs"]])
    if kind == "files":
        return json.dumps(files(job))
    return json.dumps(run(job["source"], job.get("answers", "")))

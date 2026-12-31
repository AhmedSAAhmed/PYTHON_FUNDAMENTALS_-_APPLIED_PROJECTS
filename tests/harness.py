"""Check the shared tracing and marking engine against ordinary Python execution."""
import contextlib
import io
import sys
import tempfile
sys.path.insert(0, "src/exam")
from harness import files, grade, run, show, trace


def plain(src):
    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        exec(src, {"__name__": "__main__"})
    return out.getvalue()


src = "count = 1\nwhile count <= 3:\n    print(count)\n    count += 1\nprint('end')\n"
t = trace(src)
assert t["output"] == plain(src) and t["error"] is None
assert [c["value"] for s in t["steps"] for c in s["conditions"]] == [True, True, True, False]
assert [s["loops"][0]["count"] for s in t["steps"] if s["line"] == 3] == [1, 2, 3]

src = "for r in range(2):\n    for c in range(3):\n        x = r * c\nprint(x)\n"
t = trace(src)
assert [[l["count"] for l in s["loops"]] for s in t["steps"] if s["line"] == 3] == [[1, 1], [1, 2], [1, 3], [2, 1], [2, 2], [2, 3]]

# A break must not leak its count into the next entry of the inner loop.
src = "for r in range(2):\n    n = 0\n    while True:\n        n += 1\n        if n == 2:\n            break\n"
t = trace(src)
assert [s["loops"][-1]["count"] for s in t["steps"] if s["line"] == 4] == [1, 2, 1, 2]

src = "def f(n):\n    if n == 0:\n        return 1\n    return n * f(n - 1)\nprint(f(3))\n"
t = trace(src)
assert max(len(s["stack"]) for s in t["steps"]) == 5
assert [s["returned"] for s in t["steps"] if s["event"] == "return"][:4] == ["1", "1", "2", "6"]

# Conditions are evaluated once, so side effects do not repeat.
src = "calls = []\ndef test():\n    calls.append(1)\n    return False\nif test():\n    pass\nprint(len(calls))\n"
assert trace(src)["output"] == plain(src) == "1\n"

assert trace("while True:\n    pass\n")["limited"]
assert len(trace("while True:\n    pass\n")["steps"]) == 600
assert trace("print(1")["error"]["type"] == "SyntaxError"
t = trace("x = int('a')\n")
assert t["error"] == dict(type="ValueError", message="invalid literal for int() with base 10: 'a'", line=1)
assert any("exception" in s for s in t["steps"])
assert trace("print(input('Name? '))", "Mona")["output"] == "Name? Mona\nMona\n"
assert trace("input()")["error"]["type"] == "EOFError"
class_src = "class Dog:\n    def __init__(self, n):\n        self.n = n\n    def __repr__(self):\n        print('noise')\n        return 'x'\nd = Dog(2)\n"
assert trace(class_src)["output"] == ""
assert show({"a": (1,)}) == "{'a': (1,)}" and show(set()) == "set()"
assert show({"b", "a", "c"}) == "{'a', 'b', 'c'}"

assert run("while True: pass")["error"]["type"] == "Limit"
assert grade(dict(source="print(3)", expected="3"))["passed"] == 1
assert grade(dict(source="print(3.0)", expected="3"))["passed"] == 0
tests = [dict(call="f(2)", expected="4"), dict(call="f(0)", expected="0")]
assert grade(dict(source="def f(n): return n*2", tests=tests))["passed"] == 2
assert grade(dict(source="def f(n): return n*2.0", tests=tests))["passed"] == 0
assert grade(dict(source="def f(n):\n while n: pass\n return 0", tests=tests))["passed"] == 1
assert grade(dict(source="def f(n) return 1", tests=tests))["cases"][0]["error"]["type"] == "SyntaxError"

with tempfile.TemporaryDirectory() as d:
    got = files(dict(root=d + "/lab", files={"a.txt": dict(text="one\n")},
                     source="with open('a.txt','a',newline='') as f: f.write('two\\n')\nopen('b.bin','wb').write(b'\\xff')\n"))
    assert got["error"] is None and got["files"]["a.txt"] == dict(text="one\ntwo\n") and "b64" in got["files"]["b.bin"], got
print("Tracing, marking and virtual file checks passed.")

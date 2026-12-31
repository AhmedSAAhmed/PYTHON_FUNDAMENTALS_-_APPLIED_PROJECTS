"""Run the package examples from the toolkit lessons and compare their stated output.

Use an environment that has requests, pandas, matplotlib, numpy and openpyxl. The first
example needs an internet connection, so it is tried several times.
"""
import json
import subprocess
import sys
import tempfile
import time
from pathlib import Path

lessons = json.loads(Path("src/exam/lessons.json").read_text(encoding="utf8"))["lessons"]
examples = [b for l in lessons for b in l["blocks"] if b.get("kind") == "pkg"]
assert len(examples) == 5
for example in examples:
    for attempt in range(8):
        with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as folder:
            done = subprocess.run([sys.executable, "-c", example["code"]], cwd=folder, capture_output=True, text=True, timeout=60)
        if done.returncode == 0 or "requests" not in example["code"]:
            break
        time.sleep(1)
    assert done.returncode == 0 and done.stdout.strip() == example["output"], (example["code"], done.stdout, done.stderr[-600:])
    print("passed:", example["code"].splitlines()[0])

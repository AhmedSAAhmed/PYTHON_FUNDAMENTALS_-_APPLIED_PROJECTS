"""Ahmed Salama | Execute notebooks in clean kernels and compare recorded results.

Pass a pattern such as "supplementary/**/*.ipynb" to check part of the collection.
"""
from pathlib import Path
from nbclient import NotebookClient
import concurrent.futures
import nbformat
import os
import sys
import tempfile


def check(p):
    n = nbformat.read(p, 4)
    nbformat.validate(n)
    # Colab commands and downloaded packages are checked separately, not in this environment.
    for c in n.cells:
        if {"colab", "pkg"} & set(c.metadata.get("tags", [])):
            c.source = "pass"
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as d:
        NotebookClient(n, timeout=60, kernel_name="python3", resources={"metadata": {"path": d}}).execute()
    compared = 0
    for c in n.cells:
        if "expected" in c.metadata:
            text = "".join(o.get("text", "") for o in c.outputs if o.output_type == "stream" and o.name == "stdout")
            if "ask(prompt=''):" not in c.source:
                assert text.rstrip("\n") == c.metadata["expected"], (str(p), c.source, text)
                compared += 1
    print(p, "|", len(n.cells), "cells |", compared, "outputs compared", flush=True)


patterns = sys.argv[1:] or ["**/*.ipynb"]
paths = sorted({p for pattern in patterns for p in Path("notebooks").glob(pattern)})
assert paths, "No notebooks match"
with concurrent.futures.ThreadPoolExecutor(min(6, os.cpu_count() or 2)) as ex:
    list(ex.map(check, paths))
print(len(paths), "notebooks passed")

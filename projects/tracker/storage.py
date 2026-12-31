# Ahmed Salama | Python Fundamentals & Applied Projects
import csv
from validation import validate

fields = ["id", "date", "description", "category", "amount"]


def load(path):
    if not path.exists():
        return {}
    rows = {}
    with path.open(encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f, strict=True)
        if reader.fieldnames != fields:
            raise ValueError("Wrong CSV header")
        for row in reader:
            if None in row or validate(row)["id"] in rows:
                raise ValueError("Unexpected column or duplicate ID")
            if row["category"] == "@budget" and row["id"] != "budget-"+row["date"]:
                raise ValueError("Bad budget key")
            rows[row["id"]] = row
    return rows


def save(path, rows):
    with atomic(path) as f:
        writer = csv.DictWriter(f, fields)
        writer.writeheader()
        writer.writerows(rows.values())

from contextlib import contextmanager
from tempfile import NamedTemporaryFile
from pathlib import Path
from shutil import copyfile


@contextmanager
def atomic(path):
    load(path)
    with NamedTemporaryFile(mode="w", encoding="utf-8", newline="", dir=path.parent, delete=False) as f:
        temp = Path(f.name)
        try:
            yield f
        except BaseException:
            f.close()
            temp.unlink(missing_ok=True)
            raise
    try:
        load(temp)
        if path.exists():
            copyfile(path,path.with_suffix(".bak"))
        temp.replace(path)
    finally:
        temp.unlink(missing_ok=True)

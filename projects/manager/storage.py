# Ahmed Salama | Python Fundamentals & Applied Projects
from manager import Manager, Item, Task
import json
import csv


def unique(pairs):
    if len(pairs) != len(dict(pairs)):
        raise ValueError("Duplicate JSON field")
    return dict(pairs)


def load(path):
    m = Manager()
    if path.exists():
        data = json.loads(path.read_text(encoding="utf-8"),object_pairs_hook=unique)
        if not isinstance(data,dict) or set(data) != {"items","tasks"}:
            raise ValueError("Expected items and tasks")
        for k,kind in (("items",Item),("tasks",Task)):
            if not isinstance(data[k],list):
                raise ValueError("Expected list")
            for row in data[k]:
                m.put(kind(**row))
    return m


def save(path,m):
    with atomic(path) as f:
        json.dump({"items":[vars(i) for i in m.of(Item)],"tasks":[vars(t) for t in m.of(Task)]},f,indent=2)


def export(m):
    for kind in (Item,Task):
        with open(kind.__name__+".csv","w",encoding="utf-8",newline="") as f:
            writer = csv.DictWriter(f,kind.__annotations__)
            writer.writeheader()
            writer.writerows(vars(r) for r in m.of(kind))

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


class FileManager:
    def __init__(self,path):
        self.path = path

    def read(self):
        return load(self.path)

    def write(self,manager):
        save(self.path,manager)

# # CSV and JSON
# **Ahmed Salama | Python Fundamentals & Applied Projects**
#
# Student notebook. Save a copy in Drive before you start.
#
# Files created here are temporary. Download anything you want to keep. Use invented data only.

# ## Learning objectives
# - Read and write CSV records.
# - Save and load nested data as JSON.
# - Report malformed records.

# ## CSV files
#
# CSV is a text format for tables: one record per line, with commas between the fields. It looks easy enough to handle with `split`, until a field contains a comma.

# %%
import csv

line = 'Pens,"blue, fine",3'
print(line.split(","))
print(next(csv.reader([line])))

# The `csv` module understands the quotes. Use it for reading and for writing.
#
# ### Writing and reading rows

# %%
import csv

rows = [["name", "mark"], ["Mona", 82], ["Omar", 75]]
with open("marks.csv", "w", newline="", encoding="utf-8") as file:
    csv.writer(file).writerows(rows)

with open("marks.csv", newline="", encoding="utf-8") as file:
    for row in csv.reader(file):
        print(row)

# Two details matter. Open the file with `newline=""`, so that the module controls the line endings. And notice that 82 came back as `'82'`: every CSV value is text.
#
# ### Records with names

# %%
import csv

with open("marks.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(file, fieldnames=["name", "mark"])
    writer.writeheader()
    writer.writerow({"name": "Mona", "mark": 82})
    writer.writerow({"name": "Omar", "mark": 75})

total = 0
with open("marks.csv", newline="", encoding="utf-8") as file:
    for row in csv.DictReader(file):
        total += int(row["mark"])
print(total)

# `DictReader` uses the header as keys, so `row["mark"]` keeps working if somebody reorders the columns.
#
# ### Adding a record

# %%
import csv
from pathlib import Path

def add(name, mark):
    path = Path("results.csv")
    new = not path.exists()
    with path.open("a", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        if new:
            writer.writerow(["name", "mark"])
        writer.writerow([name, mark])

add("Mona", 82)
add("Lina", 91)
print(Path("results.csv").read_text(encoding="utf-8"))

# The header is written once, only when the file is new.
#
# ### Malformed records

# %%
import csv
import io

text = "name,mark\nMona,82\nOmar\nLina,ninety\n"
good, bad = [], []
for number, row in enumerate(csv.DictReader(io.StringIO(text)), start=2):
    try:
        good.append((row["name"], int(row["mark"])))
    except (TypeError, ValueError):
        bad.append(number)
print(good, bad)

# A missing field becomes `None`, and `int(None)` raises TypeError. Reporting line numbers lets the owner repair the file.
#
# **Common mistake.** Adding marks without converting them. `"82" + "75"` is `"8275"`.

# ## JSON files
#
# JSON stores nested data: dictionaries inside lists inside dictionaries. It keeps numbers as numbers, which CSV does not.
#
# - `json.dump(data, file)` writes to a file. `json.load(file)` reads from one.
# - `json.dumps(data)` makes a string. `json.loads(text)` reads a string. The s stands for string.

# %%
import json

state = {"month": "2026-05", "budget": 500, "expenses": [{"item": "bus", "amount": 12.5}]}

with open("state.json", "w", encoding="utf-8") as file:
    json.dump(state, file, indent=2)

with open("state.json", encoding="utf-8") as file:
    loaded = json.load(file)

print(loaded["expenses"][0]["amount"] + 1)
print(loaded == state)

# ### What changes on the way

# %%
import json

data = {1: (2, 3), "ok": True, "none": None}
text = json.dumps(data)
print(text)
print(json.loads(text))

# Keys become strings, tuples become lists, `True` is written `true` and `None` is written `null`. Sets and your own objects are refused with a TypeError.
#
# ### Names in other alphabets
#
# `json.dump(data, file, ensure_ascii=False)` writes منى as it is, instead of as escape codes. Both forms load correctly.
#
# ### Loading the state of an application

# %%
import json
from pathlib import Path

def load_state(path):
    try:
        data = json.loads(Path(path).read_text(encoding="utf-8"))
    except FileNotFoundError:
        return {"budget": 0, "expenses": []}
    if not isinstance(data, dict) or "expenses" not in data:
        raise ValueError("This file is not a budget")
    return data

print(load_state("new.json"))

# A missing file is normal on the first run. A file with the wrong shape is not, so it is reported.
#
# ### Invalid JSON

# %%
import json

for text in ['{"a": 1}', "{'a': 1}", '{"a": 1,}']:
    try:
        print(json.loads(text))
    except json.JSONDecodeError as error:
        print("Invalid at line", error.lineno, "column", error.colno)

# JSON needs double quotes and allows no trailing comma. JSONDecodeError is a kind of ValueError.
#
# **Common mistake.** Appending a second `json.dump` to the same file. Two documents in one file are not valid JSON. Load, change and write the whole structure.

# ## Practice

# %%
def check(calls):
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
    print(passed, "of", len(calls), "passed")

# ### F11. Read the second CSV column for every row with at least two fields
# Foundational / 4 marks / about 6 minutes / Reading and writing files
#
# Read the second CSV column for every row with at least two fields.
#
# Signature: `column(s)`
#
# Argument types in the tests: str. Return the result and do not print it.
#
# Sample results:
# - `column('a,1\nx\nb,2')` returns `['1', '2']`
# - `column('')` returns `[]`

# %%
def column(s):
    pass

# %%
check([
    ("column('a,1\\nx\\nb,2')", ['1', '2']),
    ("column('')", []),
])

# ### F12. Export one CSV row with correct comma quoting and a line feed ending
# Foundational / 4 marks / about 6 minutes / Reading and writing files
#
# Export one CSV row with correct comma quoting and a line feed ending.
#
# Signature: `csv_row(a)`
#
# Argument types in the tests: list. Return the result and do not print it.
#
# Sample results:
# - `csv_row(['a,b', 'c'])` returns `'"a,b",c\n'`
# - `csv_row(['x'])` returns `'x\n'`

# %%
def csv_row(a):
    pass

# %%
check([
    ("csv_row(['a,b', 'c'])", '"a,b",c\n'),
    ("csv_row(['x'])", 'x\n'),
    ('csv_row([])', '\n'),
])

# ### F13. Write an id and name CSV header plus one dictionary record
# Intermediate / 5 marks / about 10 minutes / Reading and writing files
#
# Write an id and name CSV header plus one dictionary record.
#
# Signature: `csv_dict(row)`
#
# Argument types in the tests: dict. Return the result and do not print it.
#
# Sample results:
# - `csv_dict({'name': 'Amy', 'id': 1})` returns `'id,name\n1,Amy\n'`
# - `csv_dict({'id': 3})` returns `'id,name\n3,\n'`

# %%
def csv_dict(row):
    pass

# %%
check([
    ("csv_dict({'name': 'Amy', 'id': 1})", 'id,name\n1,Amy\n'),
    ("csv_dict({'id': 3})", 'id,name\n3,\n'),
])

# ### F14. Return a sorted JSON document without extra spaces
# Foundational / 4 marks / about 6 minutes / Reading and writing files
#
# Return a sorted JSON document without extra spaces.
#
# Signature: `compact(data)`
#
# Argument types in the tests: dict or list. Return the result and do not print it.
#
# Sample results:
# - `compact({'b': 2, 'a': 1})` returns `'{"a":1,"b":2}'`
# - `compact({})` returns `'{}'`

# %%
def compact(data):
    pass

# %%
check([
    ("compact({'b': 2, 'a': 1})", '{"a":1,"b":2}'),
    ('compact({})', '{}'),
    ('compact([1, 2])', '[1,2]'),
])

# ### F15. Save a nested profile to a stream and read its score
# Intermediate / 5 marks / about 10 minutes / Reading and writing files
#
# Save a nested profile to a stream and read its score.
#
# Signature: `profile(score)`
#
# Argument types in the tests: int. Return the result and do not print it.
#
# Sample results:
# - `profile(12)` returns `12`
# - `profile(0)` returns `0`

# %%
def profile(score):
    pass

# %%
check([
    ('profile(12)', 12),
    ('profile(0)', 0),
])

# ### F16. Collect invalid CSV row numbers after a header where amount is missing or nonnumeric
# Intermediate / 5 marks / about 10 minutes / Reading and writing files
#
# Collect invalid CSV row numbers after a header where amount is missing or nonnumeric.
#
# Signature: `invalid(text)`
#
# Argument types in the tests: str. Return the result and do not print it.
#
# Sample results:
# - `invalid('amount\n4\nx')` returns `[3]`
# - `invalid('amount\n3')` returns `[]`

# %%
def invalid(text):
    pass

# %%
check([
    ("invalid('amount\\n4\\nx')", [3]),
    ("invalid('amount\\n3')", []),
    ("invalid('other\\n2')", [2]),
])

# ### F20. Replace valid JSON records only when the candidate is a list of integers
# Intermediate / 5 marks / about 10 minutes / Reading and writing files
#
# Replace valid JSON records only when the candidate is a list of integers.
#
# Signature: `recover(old,candidate)`
#
# Argument types in the tests: list, str. Return the result and do not print it.
#
# Sample results:
# - `recover([2], '[3,4]')` returns `[3, 4]`
# - `recover([1], 'bad')` returns `[1]`

# %%
def recover(old,candidate):
    pass

# %%
check([
    ("recover([2], '[3,4]')", [3, 4]),
    ("recover([1], 'bad')", [1]),
    ("recover([3], '[true]')", [3]),
])

# ## Quick checks
# - Why does the numbering start at 2 in the last example?
# - After saving `{1: "a"}` and loading it, does `data[1]` work?

# ## Self-assessment
# - Which task took the longest, and which rule would have helped?
# - Repeat every task you could not finish without looking at the solution, on a different day.
# - Move on when you can solve four out of five tasks unaided.

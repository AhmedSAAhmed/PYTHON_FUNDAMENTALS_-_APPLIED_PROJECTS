=== D-1 | File modes | 13 | Essential instructor-led content | 20 | 26 | library/functions, tutorial/inputoutput | 07_file_handling
The second argument of `open` states what you intend to do. The wrong mode can erase a file before you write a single character.

:::modes

## The one to be careful with
`w` empties an existing file at the moment it is opened, not when you first write.

```run
with open("notes.txt", "w", encoding="utf-8") as file:
    file.write("important")

with open("notes.txt", "w", encoding="utf-8") as file:
    pass

with open("notes.txt", encoding="utf-8") as file:
    print(repr(file.read()))
```

## Refusing to overwrite
```run
with open("report.txt", "x", encoding="utf-8") as file:
    file.write("first version")
try:
    open("report.txt", "x", encoding="utf-8")
except FileExistsError:
    print("The report already exists.")
```

## Text and binary
Without `b`, Python converts between bytes and characters for you. With `rb` or `wb` you handle the bytes yourself, as you would for an image. Do not pass `encoding` in binary mode.

! Opening with `r+` in the hope of adding at the end. It starts at the beginning and overwrites the characters there. Use `a`.
? Which modes create the file if it does not exist?
= `w`, `a`, `x`, `w+`, `a+` and `wb`. The modes `r`, `r+` and `rb` raise FileNotFoundError.

=== D-2 | Reading files | 13 | Essential instructor-led content | 25 | 26 | tutorial/inputoutput | 07_file_handling
`open` returns a file object. It remembers a position, and each read continues from where the last one stopped.

```run
with open("shop.txt", "w", encoding="utf-8") as file:
    file.write("pen 3\nink 5\ncup 2\n")

with open("shop.txt", "r", encoding="utf-8") as file:
    print(repr(file.readline()))
    print(repr(file.read()))
    print(repr(file.read()))
```

The last read returns an empty string, because the position is already at the end.

## Four ways to read
- `read()` returns everything as one string.
- `readline()` returns the next line, including its newline.
- `readlines()` returns a list of all the remaining lines.
- `for line in file:` gives one line at a time and suits files of any size.

## Reading line by line
```run
with open("shop.txt", "w", encoding="utf-8") as file:
    file.write("pen 3\nink 5\n")

total = 0
with open("shop.txt", encoding="utf-8") as file:
    for line in file:
        name, count = line.rstrip("\n").split()
        total += int(count)
print(total)
```

Each line keeps its `\n`. Remove it with `rstrip("\n")`, or printing will leave blank lines between records.

## Encoding
A file stores bytes. The encoding is the agreement about which bytes stand for which characters. Name it every time: `encoding="utf-8"`. Without it, Python may use a different default on another computer, and names such as José or منى can be damaged.

! Calling `read()` and then looping over the same file. The position is at the end, so the loop has nothing left.
? What does `readline()` return at the end of the file?
= An empty string. A blank line in the middle of a file is returned as `"\n"`, so the two can be told apart.

=== D-3 | Writing files | 13 | Essential instructor-led content | 20 | 26 | tutorial/inputoutput | 07_file_handling
`write` sends one string to the file. It adds nothing: no newline and no spaces.

```run
with open("list.txt", "w", encoding="utf-8") as file:
    count = file.write("pen\n")
    file.write("ink\n")
print(count)
print(open("list.txt", encoding="utf-8").read())
```

It returns the number of characters written.

## Numbers must become text
```error
with open("total.txt", "w", encoding="utf-8") as file:
    file.write(42)
```

Use `str(42)` or an f-string.

## Several records
```run
sales = [("pen", 2, 1.5), ("ink", 1, 12)]
with open("sales.txt", "w", encoding="utf-8") as file:
    for name, count, price in sales:
        file.write(f"{name:<6}{count:>3}{price:>8.2f}\n")
print(open("sales.txt", encoding="utf-8").read())
```

## writelines does not add lines
```run
names = ["Mona", "Omar"]
with open("names.txt", "w", encoding="utf-8") as file:
    file.writelines(name + "\n" for name in names)
print(open("names.txt", encoding="utf-8").read())
```

In spite of its name, `writelines` writes the strings one after another. Supply each `\n` yourself.

## Protecting an existing file
Opening with `w` replaces the old content. If losing it would matter, write the new version to a second file and swap the names after it is complete. The files and exceptions lesson shows how.

! Forgetting the newline and finding `MonaOmar` in the file.
? A program writes to a file and then reads it before closing. Why might the text be missing?
= Text can wait in memory until the file is flushed or closed. Leave the `with` block before you read.

=== D-4 | Appending to files | 13 | Guided classroom exercises | 15 | 26 | tutorial/inputoutput | 07_file_handling
Mode `a` opens a file for adding. Existing content is kept, every write goes to the end, and the file is created if it is missing.

```run
def log(event):
    with open("events.log", "a", encoding="utf-8") as file:
        file.write(event + "\n")

log("opened")
log("saved")
log("closed")
print(open("events.log", encoding="utf-8").read())
```

Each call opens, writes and closes, so the log is safe on disk after every event.

## Adding a record to a list
```run
from pathlib import Path

path = Path("students.txt")
path.write_text("Mona\nOmar", encoding="utf-8")
with path.open("a", encoding="utf-8") as file:
    file.write("Lina\n")
print(path.read_text(encoding="utf-8"))
```

The old file did not end with a newline, so two names ran together. Always finish a record with `\n`, including the last one.

## Reading and appending
`a+` can read as well, but it opens at the end. Call `file.seek(0)` first if you want the whole text. Writes still go to the end.

! Using `w` inside a loop that saves records one at a time. Only the last record survives.
? A program runs three times and appends one line each time. How many lines are in the file?
= Three, plus any that were there before the first run.

=== D-5 | Context managers | 13 | Essential instructor-led content | 20 | 26 | tutorial/inputoutput, reference/compound_stmts | 07_file_handling
An open file must be closed so that its content is saved and other programs can use it. The `with` statement closes it for you.

```run
with open("students.txt", "w", encoding="utf-8") as file:
    file.write("Mona\nOmar\n")

with open("students.txt", "r", encoding="utf-8") as file:
    content = file.read()

print(file.closed)
print(content)
```

- `open(...)` creates the file object.
- `as file` names it for the block.
- When the block ends, the file is closed automatically.
- `content` is an ordinary string and is still available afterwards.

## Closed even after a failure
```run
try:
    with open("data.txt", "w", encoding="utf-8") as file:
        file.write("first line\n")
        int("oops")
except ValueError:
    print("closed:", file.closed)
print(open("data.txt", encoding="utf-8").read())
```

The exception still reached the handler. `with` cleaned up on the way out. It did not hide the problem.

## Using a file after the block
```error
with open("a.txt", "w", encoding="utf-8") as file:
    file.write("one")
file.write("two")
```

The name `file` still exists, but the file behind it is closed.

! Doing slow work inside the block. Read what you need, leave the block, and then process it.
? What would you have to write without `with` to get the same guarantee?
= A `try` block with `file.close()` inside `finally`.

=== D-6 | File paths | 13 | Guided classroom exercises | 25 | 26 | library/pathlib | 07_file_handling
A path says where a file is. An absolute path starts from the top of the disk. A relative path starts from the current working directory, which is the folder the program was started in and not always the folder containing the `.py` file.

```run
from pathlib import Path

folder = Path("data")
folder.mkdir(exist_ok=True)
path = folder / "marks.txt"
path.write_text("82", encoding="utf-8")

print(path.as_posix())
print(path.name, path.stem, path.suffix)
print(path.exists(), Path("missing.txt").exists())
print(path.is_absolute())
```

The `/` operator joins parts with the right separator for the computer you are using.

## Windows, macOS and Linux
- Windows: `C:\Users\Mona\data\marks.txt`. It has a drive letter and backslashes.
- macOS and Linux: `/Users/mona/data/marks.txt`. It starts with a forward slash.
- File names that differ only in capitals are usually the same file on Windows and macOS and different files on Linux.

```run
from pathlib import PurePosixPath, PureWindowsPath

print(PureWindowsPath("data") / "marks.txt")
print(PurePosixPath("data") / "marks.txt")
```

A backslash also starts an escape sequence inside a string: `"C:\new"` contains a newline. Forward slashes or `pathlib` avoid the problem.

## Where am I?
`Path.cwd()` returns the current working directory. If a file you can see is reported missing, print this first.

## Creating folders
```run
from pathlib import Path

Path("backup/2026").mkdir(parents=True, exist_ok=True)
print(Path("backup/2026").is_dir())
```

`parents=True` creates the missing folders above it. `exist_ok=True` makes it safe to run twice.

! Pasting an absolute path from your own laptop into a program you will hand in. It cannot exist on the examiner's computer.
? Why can a program work in one folder and raise FileNotFoundError when started from another?
= A relative path is resolved from the current working directory, and that changed.

=== D-7 | CSV files | 13 | Essential instructor-led content | 35 | 26 | library/csv | 08_csv_and_json
CSV is a text format for tables: one record per line, with commas between the fields. It looks easy enough to handle with `split`, until a field contains a comma.

```run
import csv

line = 'Pens,"blue, fine",3'
print(line.split(","))
print(next(csv.reader([line])))
```

The `csv` module understands the quotes. Use it for reading and for writing.

## Writing and reading rows
```run
import csv

rows = [["name", "mark"], ["Mona", 82], ["Omar", 75]]
with open("marks.csv", "w", newline="", encoding="utf-8") as file:
    csv.writer(file).writerows(rows)

with open("marks.csv", newline="", encoding="utf-8") as file:
    for row in csv.reader(file):
        print(row)
```

Two details matter. Open the file with `newline=""`, so that the module controls the line endings. And notice that 82 came back as `'82'`: every CSV value is text.

## Records with names
```run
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
```

`DictReader` uses the header as keys, so `row["mark"]` keeps working if somebody reorders the columns.

## Adding a record
```run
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
```

The header is written once, only when the file is new.

## Malformed records
```run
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
```

A missing field becomes `None`, and `int(None)` raises TypeError. Reporting line numbers lets the owner repair the file.

! Adding marks without converting them. `"82" + "75"` is `"8275"`.
? Why does the numbering start at 2 in the last example?
= The header is on line 1, so the first record is on line 2.

=== D-8 | JSON files | 13 | Essential instructor-led content | 30 | 26 | library/json | 08_csv_and_json
JSON stores nested data: dictionaries inside lists inside dictionaries. It keeps numbers as numbers, which CSV does not.

- `json.dump(data, file)` writes to a file. `json.load(file)` reads from one.
- `json.dumps(data)` makes a string. `json.loads(text)` reads a string. The s stands for string.

```run
import json

state = {"month": "2026-05", "budget": 500, "expenses": [{"item": "bus", "amount": 12.5}]}

with open("state.json", "w", encoding="utf-8") as file:
    json.dump(state, file, indent=2)

with open("state.json", encoding="utf-8") as file:
    loaded = json.load(file)

print(loaded["expenses"][0]["amount"] + 1)
print(loaded == state)
```

## What changes on the way
```run
import json

data = {1: (2, 3), "ok": True, "none": None}
text = json.dumps(data)
print(text)
print(json.loads(text))
```

Keys become strings, tuples become lists, `True` is written `true` and `None` is written `null`. Sets and your own objects are refused with a TypeError.

## Names in other alphabets
`json.dump(data, file, ensure_ascii=False)` writes منى as it is, instead of as escape codes. Both forms load correctly.

## Loading the state of an application
```run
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
```

A missing file is normal on the first run. A file with the wrong shape is not, so it is reported.

## Invalid JSON
```run
import json

for text in ['{"a": 1}', "{'a': 1}", '{"a": 1,}']:
    try:
        print(json.loads(text))
    except json.JSONDecodeError as error:
        print("Invalid at line", error.lineno, "column", error.colno)
```

JSON needs double quotes and allows no trailing comma. JSONDecodeError is a kind of ValueError.

! Appending a second `json.dump` to the same file. Two documents in one file are not valid JSON. Load, change and write the whole structure.
? After saving `{1: "a"}` and loading it, does `data[1]` work?
= No. The key is now the string `"1"`, so `data[1]` raises KeyError.

=== D-9 | Files and exceptions together | 13 | Guided classroom exercises | 30 | 26 | tutorial/errors, tutorial/inputoutput | 07_file_handling
Files are shared with people and other programs, so they fail in ways that calculations do not. Decide in advance what each failure should do.

## Several failures, several answers
```run
from pathlib import Path

def read_marks(path):
    try:
        text = Path(path).read_text(encoding="utf-8")
    except FileNotFoundError:
        return "no file yet"
    except PermissionError:
        return "close the file in the other program"
    except UnicodeDecodeError:
        return "not a UTF-8 text file"
    if not text.strip():
        return "the file is empty"
    return [int(line) for line in text.split()]

Path("empty.txt").write_text("", encoding="utf-8")
Path("photo.txt").write_bytes(b"\xff\xd8\xff")
Path("marks.txt").write_text("80\n95\n", encoding="utf-8")
for name in ["none.txt", "empty.txt", "photo.txt", "marks.txt"]:
    print(name, "->", read_marks(name))
```

An empty file is not an exception. Reading it succeeds and returns an empty string, so test for it yourself.

## Corrupted records
Keep the good rows and list the bad ones. Do not silently drop data.

```run
lines = ["pen,3", "ink,?", "cup"]
stock, problems = {}, []
for number, line in enumerate(lines, start=1):
    try:
        name, count = line.split(",")
        stock[name] = int(count)
    except ValueError as error:
        problems.append((number, str(error)))
print(stock)
for problem in problems:
    print(problem)
```

Both failures are ValueErrors: a conversion that failed, and a line with too few parts to unpack.

## Protecting existing data
If a program stops halfway through a `w`, the old data is gone and the new data is incomplete. Write a temporary file first, then replace the original in one step.

```run
import json
from pathlib import Path

def save(path, data):
    path = Path(path)
    temporary = path.with_suffix(".tmp")
    temporary.write_text(json.dumps(data), encoding="utf-8")
    temporary.replace(path)

save("state.json", {"count": 1})
try:
    save("state.json", {"count": {1, 2}})
except TypeError:
    print("save refused")
print(Path("state.json").read_text(encoding="utf-8"))
```

A set cannot be stored as JSON. The conversion failed before the original was touched, so the last good version is still there.

! Catching an error while loading and then saving an empty structure over the damaged file. Keep the damaged copy so it can be repaired.
? Why does `read_marks` list the handlers for FileNotFoundError and PermissionError separately instead of using OSError?
= The user has to do something different in each case.

=== D-10 | Interactive file laboratory | 13 | Independent homework | 40 | 26 | tutorial/inputoutput, library/csv, library/json | 07_file_handling
This laboratory gives you a folder of sample files and a Python editor that works on them. Run the program, then look at the file list to see what was created, changed or deleted.

:::file-lab

## Three places a file can live
- Browser virtual files: the files above. They are kept in this browser on this device. Python on this page sees a temporary copy. Clearing the browser data removes them. Your laptop's own files are never visible here.
- Google Colab files: they are on a Google machine that is switched off after a period of inactivity. Download them or save them to Drive before you leave.
- Local files: they are on your own computer, in the working directory of the program, and stay until you delete them.

The code is the same in all three. Only the folder and its lifetime differ.

## Suggested investigations
- Append a student to `students.txt` and check that no two names run together.
- Open `students.txt` with mode `w`, write nothing, and see what is left. Then reset the samples.
- Read `expenses.csv` with `csv.DictReader`, skip the malformed rows and write a clean copy to a new file.
- Load `settings.json`, change one nested value and save it with `indent=2`.
- Open a file that does not exist and handle the exception.

! Uploading personal records for practice. Use invented data.
? You create `result.txt` here and then look for it in your Documents folder. Why is it not there?
= It is a virtual file inside the browser. Use its Download button to copy it to your computer.

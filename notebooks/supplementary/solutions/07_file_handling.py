# # File handling
# **Ahmed Salama | Python Fundamentals & Applied Projects**
#
# Solution notebook. Try the student notebook first.
#
# Files created here are temporary. Download anything you want to keep. Use invented data only.

# ## Learning objectives
# - Choose the correct file mode.
# - Read, write and append text safely.
# - Recover from missing and damaged files.

# ## File modes
#
# The second argument of `open` states what you intend to do. The wrong mode can erase a file before you write a single character.
#
# | Mode | Read | Write | Creates | Existing content | Use |
# |---|---|---|---|---|---|
# | `r` | yes | no | no | Kept | Read an existing text file. |
# | `w` | no | yes | yes | Erased on opening | Start a text file again from nothing. |
# | `a` | no | yes | yes | Kept | Add to the end of a text file. |
# | `x` | no | yes | yes | Refuses to open | Create a new text file and refuse to overwrite. |
# | `r+` | yes | yes | no | Kept | Read and change an existing file, starting at the beginning. |
# | `w+` | yes | yes | yes | Erased on opening | Empty the file, then write and read it back. |
# | `a+` | yes | yes | yes | Kept | Read the file and add to its end. |
# | `rb` | yes | no | no | Kept | Read bytes such as an image. |
# | `wb` | no | yes | yes | Erased on opening | Write bytes such as an image. |
#
# ### The one to be careful with
#
# `w` empties an existing file at the moment it is opened, not when you first write.

# %%
with open("notes.txt", "w", encoding="utf-8") as file:
    file.write("important")

with open("notes.txt", "w", encoding="utf-8") as file:
    pass

with open("notes.txt", encoding="utf-8") as file:
    print(repr(file.read()))

# ### Refusing to overwrite

# %%
with open("report.txt", "x", encoding="utf-8") as file:
    file.write("first version")
try:
    open("report.txt", "x", encoding="utf-8")
except FileExistsError:
    print("The report already exists.")

# ### Text and binary
#
# Without `b`, Python converts between bytes and characters for you. With `rb` or `wb` you handle the bytes yourself, as you would for an image. Do not pass `encoding` in binary mode.
#
# **Common mistake.** Opening with `r+` in the hope of adding at the end. It starts at the beginning and overwrites the characters there. Use `a`.

# ## Reading files
#
# `open` returns a file object. It remembers a position, and each read continues from where the last one stopped.

# %%
with open("shop.txt", "w", encoding="utf-8") as file:
    file.write("pen 3\nink 5\ncup 2\n")

with open("shop.txt", "r", encoding="utf-8") as file:
    print(repr(file.readline()))
    print(repr(file.read()))
    print(repr(file.read()))

# The last read returns an empty string, because the position is already at the end.
#
# ### Four ways to read
#
# - `read()` returns everything as one string.
# - `readline()` returns the next line, including its newline.
# - `readlines()` returns a list of all the remaining lines.
# - `for line in file:` gives one line at a time and suits files of any size.
#
# ### Reading line by line

# %%
with open("shop.txt", "w", encoding="utf-8") as file:
    file.write("pen 3\nink 5\n")

total = 0
with open("shop.txt", encoding="utf-8") as file:
    for line in file:
        name, count = line.rstrip("\n").split()
        total += int(count)
print(total)

# Each line keeps its `\n`. Remove it with `rstrip("\n")`, or printing will leave blank lines between records.
#
# ### Encoding
#
# A file stores bytes. The encoding is the agreement about which bytes stand for which characters. Name it every time: `encoding="utf-8"`. Without it, Python may use a different default on another computer, and names such as José or منى can be damaged.
#
# **Common mistake.** Calling `read()` and then looping over the same file. The position is at the end, so the loop has nothing left.

# ## Writing files
#
# `write` sends one string to the file. It adds nothing: no newline and no spaces.

# %%
with open("list.txt", "w", encoding="utf-8") as file:
    count = file.write("pen\n")
    file.write("ink\n")
print(count)
print(open("list.txt", encoding="utf-8").read())

# It returns the number of characters written.
#
# ### Numbers must become text
#
# This program stops with an error:
#
# ```python
# with open("total.txt", "w", encoding="utf-8") as file:
#     file.write(42)
# ```
#
# `TypeError: write() argument must be str, not int`
#
# Use `str(42)` or an f-string.
#
# ### Several records

# %%
sales = [("pen", 2, 1.5), ("ink", 1, 12)]
with open("sales.txt", "w", encoding="utf-8") as file:
    for name, count, price in sales:
        file.write(f"{name:<6}{count:>3}{price:>8.2f}\n")
print(open("sales.txt", encoding="utf-8").read())

# ### writelines does not add lines

# %%
names = ["Mona", "Omar"]
with open("names.txt", "w", encoding="utf-8") as file:
    file.writelines(name + "\n" for name in names)
print(open("names.txt", encoding="utf-8").read())

# In spite of its name, `writelines` writes the strings one after another. Supply each `\n` yourself.
#
# ### Protecting an existing file
#
# Opening with `w` replaces the old content. If losing it would matter, write the new version to a second file and swap the names after it is complete. The files and exceptions lesson shows how.
#
# **Common mistake.** Forgetting the newline and finding `MonaOmar` in the file.

# ## Appending to files
#
# Mode `a` opens a file for adding. Existing content is kept, every write goes to the end, and the file is created if it is missing.

# %%
def log(event):
    with open("events.log", "a", encoding="utf-8") as file:
        file.write(event + "\n")

log("opened")
log("saved")
log("closed")
print(open("events.log", encoding="utf-8").read())

# Each call opens, writes and closes, so the log is safe on disk after every event.
#
# ### Adding a record to a list

# %%
from pathlib import Path

path = Path("students.txt")
path.write_text("Mona\nOmar", encoding="utf-8")
with path.open("a", encoding="utf-8") as file:
    file.write("Lina\n")
print(path.read_text(encoding="utf-8"))

# The old file did not end with a newline, so two names ran together. Always finish a record with `\n`, including the last one.
#
# ### Reading and appending
#
# `a+` can read as well, but it opens at the end. Call `file.seek(0)` first if you want the whole text. Writes still go to the end.
#
# **Common mistake.** Using `w` inside a loop that saves records one at a time. Only the last record survives.

# ## Context managers
#
# An open file must be closed so that its content is saved and other programs can use it. The `with` statement closes it for you.

# %%
with open("students.txt", "w", encoding="utf-8") as file:
    file.write("Mona\nOmar\n")

with open("students.txt", "r", encoding="utf-8") as file:
    content = file.read()

print(file.closed)
print(content)

# - `open(...)` creates the file object.
# - `as file` names it for the block.
# - When the block ends, the file is closed automatically.
# - `content` is an ordinary string and is still available afterwards.
#
# ### Closed even after a failure

# %%
try:
    with open("data.txt", "w", encoding="utf-8") as file:
        file.write("first line\n")
        int("oops")
except ValueError:
    print("closed:", file.closed)
print(open("data.txt", encoding="utf-8").read())

# The exception still reached the handler. `with` cleaned up on the way out. It did not hide the problem.
#
# ### Using a file after the block
#
# This program stops with an error:
#
# ```python
# with open("a.txt", "w", encoding="utf-8") as file:
#     file.write("one")
# file.write("two")
# ```
#
# `ValueError: I/O operation on closed file.`
#
# The name `file` still exists, but the file behind it is closed.
#
# **Common mistake.** Doing slow work inside the block. Read what you need, leave the block, and then process it.

# ## File paths
#
# A path says where a file is. An absolute path starts from the top of the disk. A relative path starts from the current working directory, which is the folder the program was started in and not always the folder containing the `.py` file.

# %%
from pathlib import Path

folder = Path("data")
folder.mkdir(exist_ok=True)
path = folder / "marks.txt"
path.write_text("82", encoding="utf-8")

print(path.as_posix())
print(path.name, path.stem, path.suffix)
print(path.exists(), Path("missing.txt").exists())
print(path.is_absolute())

# The `/` operator joins parts with the right separator for the computer you are using.
#
# ### Windows, macOS and Linux
#
# - Windows: `C:\Users\Mona\data\marks.txt`. It has a drive letter and backslashes.
# - macOS and Linux: `/Users/mona/data/marks.txt`. It starts with a forward slash.
# - File names that differ only in capitals are usually the same file on Windows and macOS and different files on Linux.

# %%
from pathlib import PurePosixPath, PureWindowsPath

print(PureWindowsPath("data") / "marks.txt")
print(PurePosixPath("data") / "marks.txt")

# A backslash also starts an escape sequence inside a string: `"C:\new"` contains a newline. Forward slashes or `pathlib` avoid the problem.
#
# ### Where am I?
#
# `Path.cwd()` returns the current working directory. If a file you can see is reported missing, print this first.
#
# ### Creating folders

# %%
from pathlib import Path

Path("backup/2026").mkdir(parents=True, exist_ok=True)
print(Path("backup/2026").is_dir())

# `parents=True` creates the missing folders above it. `exist_ok=True` makes it safe to run twice.
#
# **Common mistake.** Pasting an absolute path from your own laptop into a program you will hand in. It cannot exist on the examiner's computer.

# ## Files and exceptions together
#
# Files are shared with people and other programs, so they fail in ways that calculations do not. Decide in advance what each failure should do.
#
# ### Several failures, several answers

# %%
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

# An empty file is not an exception. Reading it succeeds and returns an empty string, so test for it yourself.
#
# ### Corrupted records
#
# Keep the good rows and list the bad ones. Do not silently drop data.

# %%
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

# Both failures are ValueErrors: a conversion that failed, and a line with too few parts to unpack.
#
# ### Protecting existing data
#
# If a program stops halfway through a `w`, the old data is gone and the new data is incomplete. Write a temporary file first, then replace the original in one step.

# %%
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

# A set cannot be stored as JSON. The conversion failed before the original was touched, so the last good version is still there.
#
# **Common mistake.** Catching an error while loading and then saving an empty structure over the damaged file. Keep the damaged copy so it can be repaired.

# ## Interactive file laboratory
#
# This laboratory gives you a folder of sample files and a Python editor that works on them. Run the program, then look at the file list to see what was created, changed or deleted.
#
# The course website has an interactive version of this step.
#
# ### Three places a file can live
#
# - Browser virtual files: the files above. They are kept in this browser on this device. Python on this page sees a temporary copy. Clearing the browser data removes them. Your laptop's own files are never visible here.
# - Google Colab files: they are on a Google machine that is switched off after a period of inactivity. Download them or save them to Drive before you leave.
# - Local files: they are on your own computer, in the working directory of the program, and stay until you delete them.
#
# The code is the same in all three. Only the folder and its lifetime differ.
#
# ### Suggested investigations
#
# - Append a student to `students.txt` and check that no two names run together.
# - Open `students.txt` with mode `w`, write nothing, and see what is left. Then reset the samples.
# - Read `expenses.csv` with `csv.DictReader`, skip the malformed rows and write a clean copy to a new file.
# - Load `settings.json`, change one nested value and save it with `indent=2`.
# - Open a file that does not exist and handle the exception.
#
# **Common mistake.** Uploading personal records for practice. Use invented data.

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

# ### F01. Read the first line without its newline from supplied file text
# Foundational / 4 marks / about 6 minutes / Reading and writing files
#
# Read the first line without its newline from supplied file text.
#
# Signature: `first_line(text)`
#
# Argument types in the tests: str. Return the result and do not print it.
#
# Sample results:
# - `first_line('one\ntwo')` returns `'one'`
# - `first_line('')` returns `''`

# %%
def first_line(text):
    from io import StringIO
    return StringIO(text).readline().rstrip('\n')

# **Why it works.** Remove the line ending while preserving meaningful spaces.
#
# **Steps for the first case**
# - Check the first case: first_line('one\ntwo').
# - Call first_line() with text = 'one\ntwo'.
# - first_line() returns 'one'.
#
# **Watch out.** Testing only the first example. Run the boundary cases before you call the task finished.

# %%
assert first_line('one\ntwo') == 'one'
assert first_line('') == ''
assert first_line(' A \n') == ' A '
print('All 3 tests passed')

# ### F02. Return the first k characters and the remaining content
# Foundational / 4 marks / about 6 minutes / Reading and writing files
#
# Return the first k characters and the remaining content.
#
# Signature: `split_file(text,k)`
#
# Argument types in the tests: str, int. Return the result and do not print it.
#
# Sample results:
# - `split_file('hello', 2)` returns `('he', 'llo')`
# - `split_file('ab', 4)` returns `('ab', '')`

# %%
def split_file(text, k):
    from io import StringIO
    f = StringIO(text)
    return (f.read(k), f.read())

# **Why it works.** The second read resumes at the current position.
#
# **Steps for the first case**
# - Check the first case: split_file('hello', 2).
# - Call split_file() with text = 'hello', k = 2.
# - Line 3: f becomes _io.StringIO object.
# - split_file() returns ('he', 'llo').
#
# **Watch out.** Testing only the first example. Run the boundary cases before you call the task finished.

# %%
assert split_file('hello', 2) == ('he', 'llo')
assert split_file('ab', 4) == ('ab', '')
assert split_file('', 0) == ('', '')
print('All 3 tests passed')

# ### F03. Number nonempty file records using original line numbers
# Foundational / 4 marks / about 6 minutes / Reading and writing files
#
# Number nonempty file records using original line numbers.
#
# Signature: `records(text)`
#
# Argument types in the tests: str. Return the result and do not print it.
#
# Sample results:
# - `records('A\n\nB')` returns `[(1, 'A'), (3, 'B')]`
# - `records('')` returns `[]`

# %%
def records(text):
    return [(i, s) for i, s in enumerate(text.splitlines(), 1) if s]

# **Why it works.** Enumerate before filtering to preserve source locations.
#
# **Steps for the first case**
# - Check the first case: records('A\n\nB').
# - Call records() with text = 'A\n\nB'.
# - Line 2: i becomes 1.
# - Line 2: s becomes 'A'.
# - Line 2: i becomes 2.
# - Line 2: s becomes ''.
# - Line 2: i becomes 3.
# - Line 2: s becomes 'B'.
# - records() returns [(1, 'A'), (3, 'B')].
#
# **Watch out.** Testing only the first example. Run the boundary cases before you call the task finished.

# %%
assert records('A\n\nB') == [(1, 'A'), (3, 'B')]
assert records('') == []
print('All 2 tests passed')

# ### F04. Write a list of strings with a newline after each
# Foundational / 4 marks / about 6 minutes / Reading and writing files
#
# Write a list of strings with a newline after each.
#
# Signature: `write_rows(a)`
#
# Argument types in the tests: list. Return the result and do not print it.
#
# Sample results:
# - `write_rows(['a', 'b'])` returns `'a\nb\n'`
# - `write_rows([])` returns `''`

# %%
def write_rows(a):
    from io import StringIO
    f = StringIO()
    f.writelines((s + '\n' for s in a))
    return f.getvalue()

# **Why it works.** Writelines adds no separators automatically.
#
# **Steps for the first case**
# - Check the first case: write_rows(['a', 'b']).
# - Call write_rows() with a = ['a', 'b'].
# - Line 3: f becomes _io.StringIO object.
# - Line 4: s becomes 'a'.
# - Line 4: s becomes 'b'.
# - write_rows() returns 'a\nb\n'.
#
# **Watch out.** Testing only the first example. Run the boundary cases before you call the task finished.

# %%
assert write_rows(['a', 'b']) == 'a\nb\n'
assert write_rows([]) == ''
assert write_rows(['']) == '\n'
print('All 3 tests passed')

# ### F05. Return the result of overwriting an existing file with a shorter message
# Foundational / 4 marks / about 6 minutes / Reading and writing files
#
# Return the result of overwriting an existing file with a shorter message.
#
# Signature: `overwrite(old,new)`
#
# Argument types in the tests: str, str. Return the result and do not print it.
#
# Sample results:
# - `overwrite('abcdef', 'xy')` returns `'xy'`
# - `overwrite('', 'test')` returns `'test'`

# %%
def overwrite(old, new):
    from pathlib import Path
    p = Path('practice.txt')
    p.write_text(old, encoding='utf8')
    p.write_text(new, encoding='utf8')
    return p.read_text(encoding='utf8')

# **Why it works.** Each write_text call opens in truncating mode, so no old suffix remains.
#
# **Steps for the first case**
# - Check the first case: overwrite('abcdef', 'xy').
# - Call overwrite() with old = 'abcdef', new = 'xy'.
# - Line 3: p becomes Path('practice.txt').
# - overwrite() returns 'xy'.
#
# **Watch out.** Testing only the first example. Run the boundary cases before you call the task finished.

# %%
assert overwrite('abcdef', 'xy') == 'xy'
assert overwrite('', 'test') == 'test'
print('All 2 tests passed')

# ### F06. Append a line to a possibly unterminated log
# Foundational / 4 marks / about 6 minutes / Reading and writing files
#
# Append a line to a possibly unterminated log.
#
# Signature: `append_log(old,line)`
#
# Argument types in the tests: str, str. Return the result and do not print it.
#
# Sample results:
# - `append_log('one', 'two')` returns `'one\ntwo\n'`
# - `append_log('', 'A')` returns `'A\n'`

# %%
def append_log(old, line):
    sep = '\n' if old and (not old.endswith('\n')) else ''
    return old + sep + line + '\n'

# **Why it works.** Only insert a separator when a prior record lacks one.
#
# **Steps for the first case**
# - Check the first case: append_log('one', 'two').
# - Call append_log() with old = 'one', line = 'two'.
# - Line 2: sep becomes '\n'.
# - Line 2: the condition is True.
# - append_log() returns 'one\ntwo\n'.
#
# **Watch out.** Testing only the first example. Run the boundary cases before you call the task finished.

# %%
assert append_log('one', 'two') == 'one\ntwo\n'
assert append_log('', 'A') == 'A\n'
assert append_log('a\n', 'b') == 'a\nb\n'
print('All 3 tests passed')

# ### F07. Verify a stream closes after a deliberate exception
# Foundational / 4 marks / about 6 minutes / Reading and writing files
#
# Verify a stream closes after a deliberate exception.
#
# Signature: `closed(text)`
#
# Argument types in the tests: str. Return the result and do not print it.
#
# Sample results:
# - `closed('abc')` returns `True`
# - `closed('')` returns `True`

# %%
def closed(text):
    from io import StringIO
    try:
        with StringIO(text) as f:
            raise ValueError()
    except ValueError:
        return f.closed

# **Why it works.** Leaving the context closes the handle before the handler inspects it.
#
# **Steps for the first case**
# - Check the first case: closed('abc').
# - Call closed() with text = 'abc'.
# - Line 4: f becomes _io.StringIO object.
# - Line 5 raises ValueError: .
# - closed() returns True.
#
# **Watch out.** Testing only the first example. Run the boundary cases before you call the task finished.

# %%
assert closed('abc') == True
assert closed('') == True
print('All 2 tests passed')

# ### F08. Extract the suffix from a path with multiple extensions
# Foundational / 4 marks / about 6 minutes / Reading and writing files
#
# Extract the suffix from a path with multiple extensions.
#
# Signature: `suffix(s)`
#
# Argument types in the tests: str. Return the result and do not print it.
#
# Sample results:
# - `suffix('data/a.tar.gz')` returns `'.gz'`
# - `suffix('README')` returns `''`

# %%
def suffix(s):
    from pathlib import PurePosixPath
    return PurePosixPath(s).suffix

# **Why it works.** A suffix identifies the final extension, excluding a leading dot on a hidden name.
#
# **Steps for the first case**
# - Check the first case: suffix('data/a.tar.gz').
# - Call suffix() with s = 'data/a.tar.gz'.
# - suffix() returns '.gz'.
#
# **Watch out.** Testing only the first example. Run the boundary cases before you call the task finished.

# %%
assert suffix('data/a.tar.gz') == '.gz'
assert suffix('README') == ''
assert suffix('.env') == ''
print('All 3 tests passed')

# ### F09. Return the parent directory name for a Windows path
# Foundational / 4 marks / about 6 minutes / Reading and writing files
#
# Return the parent directory name for a Windows path.
#
# Signature: `parent(s)`
#
# Argument types in the tests: str. Return the result and do not print it.
#
# Sample results:
# - `parent('C:/lab/demo/a.txt')` returns `'demo'`
# - `parent('folder/data.csv')` returns `'folder'`

# %%
def parent(s):
    from pathlib import PureWindowsPath
    return PureWindowsPath(s).parent.name

# **Why it works.** PureWindowsPath understands Windows path syntax without accessing a drive.
#
# **Steps for the first case**
# - Check the first case: parent('C:/lab/demo/a.txt').
# - Call parent() with s = 'C:/lab/demo/a.txt'.
# - parent() returns 'demo'.
#
# **Watch out.** Testing only the first example. Run the boundary cases before you call the task finished.

# %%
assert parent('C:/lab/demo/a.txt') == 'demo'
assert parent('folder/data.csv') == 'folder'
print('All 2 tests passed')

# ### F10. Count UTF-8 bytes written for a text string
# Foundational / 4 marks / about 6 minutes / Reading and writing files
#
# Count UTF-8 bytes written for a text string.
#
# Signature: `byte_size(s)`
#
# Argument types in the tests: str. Return the result and do not print it.
#
# Sample results:
# - `byte_size('é')` returns `2`
# - `byte_size('')` returns `0`

# %%
def byte_size(s):
    return len(s.encode('utf8'))

# **Why it works.** Encode before counting because a character can occupy more than one byte.
#
# **Steps for the first case**
# - Check the first case: byte_size('é').
# - Call byte_size() with s = 'é'.
# - byte_size() returns 2.
#
# **Watch out.** Testing only the first example. Run the boundary cases before you call the task finished.

# %%
assert byte_size('é') == 2
assert byte_size('') == 0
assert byte_size('AED') == 3
print('All 3 tests passed')

# ### F17. Count lines starting with a comment after leading whitespace
# Foundational / 4 marks / about 6 minutes / Reading and writing files
#
# Count lines starting with a comment after leading whitespace.
#
# Signature: `comments(s)`
#
# Argument types in the tests: str. Return the result and do not print it.
#
# Sample results:
# - `comments(' # a\nb\n# c')` returns `2`
# - `comments('')` returns `0`

# %%
def comments(s):
    return sum((line.lstrip().startswith('#') for line in s.splitlines()))

# **Why it works.** Left stripping preserves the rest of the line for other processing.
#
# **Steps for the first case**
# - Check the first case: comments(' # a\nb\n# c').
# - Call comments() with s = ' # a\nb\n# c'.
# - Line 2: line becomes ' # a'.
# - Line 2: line becomes 'b'.
# - Line 2: line becomes '# c'.
# - comments() returns 2.
#
# **Watch out.** Testing only the first example. Run the boundary cases before you call the task finished.

# %%
assert comments(' # a\nb\n# c') == 2
assert comments('') == 0
print('All 2 tests passed')

# ### F18. Return the last k lines without endings, treating zero as none
# Foundational / 4 marks / about 6 minutes / Reading and writing files
#
# Return the last k lines without endings, treating zero as none.
#
# Signature: `tail(s,k)`
#
# Argument types in the tests: str, int. Return the result and do not print it.
#
# Sample results:
# - `tail('a\nb\nc', 2)` returns `['b', 'c']`
# - `tail('one', 0)` returns `[]`

# %%
def tail(s, k):
    return s.splitlines()[-k:] if k > 0 else []

# **Why it works.** A negative zero slice starts at zero and needs a separate case.
#
# **Steps for the first case**
# - Check the first case: tail('a\nb\nc', 2).
# - Call tail() with s = 'a\nb\nc', k = 2.
# - Line 2: the condition is True.
# - tail() returns ['b', 'c'].
#
# **Watch out.** Testing only the first example. Run the boundary cases before you call the task finished.

# %%
assert tail('a\nb\nc', 2) == ['b', 'c']
assert tail('one', 0) == []
assert tail('', 3) == []
print('All 3 tests passed')

# ### F19. Test exclusive creation twice without changing the first file
# Intermediate / 5 marks / about 10 minutes / Reading and writing files
#
# Test exclusive creation twice without changing the first file.
#
# Signature: `exclusive(text)`
#
# Argument types in the tests: str. Return the result and do not print it.
#
# Sample results:
# - `exclusive('first')` returns `'first'`
# - `exclusive('')` returns `''`

# %%
def exclusive(text):
    import tempfile
    from pathlib import Path
    with tempfile.TemporaryDirectory() as d:
        p = Path(d) / 'new.txt'
        with p.open('x') as f:
            f.write(text)
        try:
            p.open('x').close()
        except FileExistsError:
            return p.read_text()

# **Why it works.** Exclusive mode raises if a path exists and leaves the first data intact.
#
# **Steps for the first case**
# - Check the first case: exclusive('first').
# - Call exclusive() with text = 'first'.
# - Line 4: d becomes '/workspace'.
# - Line 5: p becomes Path('/workspace/new.txt').
# - Line 6: f becomes <_io.TextIOWrapper name='/workspace/new.txt' mode='x' encoding='cp1252'>.
# - Line 9 raises FileExistsError: [Errno 17] File exists: '/workspace/new.txt'.
# - exclusive() returns 'first'.
#
# **Watch out.** Testing only the first example. Run the boundary cases before you call the task finished.

# %%
assert exclusive('first') == 'first'
assert exclusive('') == ''
print('All 2 tests passed')

# ## Quick checks
# - Which modes create the file if it does not exist? **`w`, `a`, `x`, `w+`, `a+` and `wb`. The modes `r`, `r+` and `rb` raise FileNotFoundError.**
# - What does `readline()` return at the end of the file? **An empty string. A blank line in the middle of a file is returned as `"\n"`, so the two can be told apart.**
# - A program writes to a file and then reads it before closing. Why might the text be missing? **Text can wait in memory until the file is flushed or closed. Leave the `with` block before you read.**
# - A program runs three times and appends one line each time. How many lines are in the file? **Three, plus any that were there before the first run.**
# - What would you have to write without `with` to get the same guarantee? **A `try` block with `file.close()` inside `finally`.**
# - Why can a program work in one folder and raise FileNotFoundError when started from another? **A relative path is resolved from the current working directory, and that changed.**
# - Why does `read_marks` list the handlers for FileNotFoundError and PermissionError separately instead of using OSError? **The user has to do something different in each case.**
# - You create `result.txt` here and then look for it in your Documents folder. Why is it not there? **It is a virtual file inside the browser. Use its Download button to copy it to your computer.**

# ## Self-assessment
# - Which task took the longest, and which rule would have helped?
# - Repeat every task you could not finish without looking at the solution, on a different day.
# - Move on when you can solve four out of five tasks unaided.

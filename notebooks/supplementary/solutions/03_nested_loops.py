# # Nested loops
# **Ahmed Salama | Python Fundamentals & Applied Projects**
#
# Solution notebook. Try the student notebook first.
#
# Files created here are temporary. Download anything you want to keep. Use invented data only.

# ## Learning objectives
# - Count the passes of nested loops.
# - Print patterns and tables.
# - Visit every cell of a two-dimensional list.

# ## Nested loops
#
# A loop body can contain any statement, including another loop. For each single pass of the outer loop, the inner loop runs from its beginning to its end.

# %%
for hour in range(2):
    for minute in range(3):
        print(hour, minute)

# Think of a clock. The minute hand completes its whole journey before the hour hand moves once.
#
# ### Counting the passes
#
# When the inner loop always has the same length, multiply. When its length depends on the outer variable, add.

# %%
square = 0
triangle = 0
for r in range(4):
    for c in range(4):
        square += 1
    for c in range(r):
        triangle += 1
print(square, triangle)

# The square visits 4 × 4 cells. The triangle visits 0 + 1 + 2 + 3.
#
# ### A multiplication table

# %%
for r in range(1, 4):
    line = ""
    for c in range(1, 4):
        line += f"{r * c:4}"
    print(line)

# `line = ""` sits inside the outer loop and outside the inner one, so each row starts empty. Where you place the reset decides what is being collected.
#
# ### Star and number patterns

# %%
for row in range(1, 5):
    print("*" * row)

for row in range(1, 4):
    for n in range(1, row + 1):
        print(n, end=" ")
    print()

# The bare `print()` ends the line. It belongs to the outer loop, once per row.
#
# ### Walking a matrix

# %%
seats = [["free", "taken", "free"],
         ["taken", "taken", "free"]]
for r, row in enumerate(seats):
    for c, state in enumerate(row):
        if state == "free":
            print("row", r, "seat", c)

# `seats[r][c]` reads left to right: choose the row first, then the column inside it.
#
# ### Comparing every pair once

# %%
scores = {"Mona": 82, "Omar": 75, "Lina": 82}
names = list(scores)
for i in range(len(names)):
    for j in range(i + 1, len(names)):
        if scores[names[i]] == scores[names[j]]:
            print(names[i], "ties with", names[j])

# Starting `j` at `i + 1` avoids comparing a student with themselves and avoids seeing each pair twice.
#
# ### Nested while loops

# %%
row = 1
while row <= 3:
    col = 1
    while col <= row:
        print(col, end="")
        col += 1
    print()
    row += 1

# `col = 1` must be inside the outer loop. If it moves above it, the second row finds `col` already past its limit and prints nothing.
#
# ### Mixing the two kinds

# %%
for name in ["cup", "pen"]:
    left = 3
    while left > 0:
        left -= 2
    print(name, left)

# **Common mistake.** Resetting the inner variable in the wrong place. Ask how often the reset should happen and indent it to match.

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

# ### L13. Produce an n by n multiplication table beginning at one
# Foundational / 4 marks / about 6 minutes / Nested loops
#
# Produce an n by n multiplication table beginning at one.
#
# Signature: `table(n)`
#
# Argument types in the tests: int. Return the result and do not print it.
#
# Sample results:
# - `table(3)` returns `[[1, 2, 3], [2, 4, 6], [3, 6, 9]]`
# - `table(0)` returns `[]`

# %%
def table(n):
    return [[i * j for j in range(1, n + 1)] for i in range(1, n + 1)]

# **Why it works.** Use a fresh row for every multiplier.
#
# **Steps for the first case**
# - Check the first case: table(3).
# - Call table() with n = 3.
# - Line 2: j becomes 1.
# - Line 2: j becomes 2.
# - Line 2: j becomes 3.
# - Line 2: j becomes 1.
# - Line 2: j becomes 2.
# - Line 2: j becomes 3.
# - Line 2: j becomes 1.
# - Line 2: j becomes 2.
# - Line 2: j becomes 3.
# - table() returns [[1, 2, 3], [2, 4, 6], [3, 6, 9]].
#
# **Watch out.** Testing only the first example. Run the boundary cases before you call the task finished.

# %%
assert table(3) == [[1, 2, 3], [2, 4, 6], [3, 6, 9]]
assert table(0) == []
assert table(1) == [[1]]
print('All 3 tests passed')

# ### L14. Build a growing number pattern from 1 through n for n below ten
# Foundational / 4 marks / about 6 minutes / Nested loops
#
# Build a growing number pattern from 1 through n for n below ten.
#
# Signature: `numbers(n)`
#
# Argument types in the tests: int. Return the result and do not print it.
#
# Sample results:
# - `numbers(3)` returns `['1', '12', '123']`
# - `numbers(1)` returns `['1']`

# %%
def numbers(n):
    return [''.join((str(j) for j in range(1, i + 1))) for i in range(1, n + 1)]

# **Why it works.** The row number sets the last digit of each prefix.
#
# **Steps for the first case**
# - Check the first case: numbers(3).
# - Call numbers() with n = 3.
# - Line 2: j becomes 1.
# - Line 2: j becomes 2.
# - Line 2: j becomes 1.
# - Line 2: j becomes 2.
# - Line 2: j becomes 3.
# - numbers() returns ['1', '12', '123'].
#
# **Watch out.** Testing only the first example. Run the boundary cases before you call the task finished.

# %%
assert numbers(3) == ['1', '12', '123']
assert numbers(1) == ['1']
assert numbers(0) == []
print('All 3 tests passed')

# ### L15. Build right-aligned star rows of width n
# Foundational / 4 marks / about 6 minutes / Nested loops
#
# Build right-aligned star rows of width n.
#
# Signature: `stars(n)`
#
# Argument types in the tests: int. Return the result and do not print it.
#
# Sample results:
# - `stars(3)` returns `['  *', ' **', '***']`
# - `stars(0)` returns `[]`

# %%
def stars(n):
    return [' ' * (n - i) + '*' * i for i in range(1, n + 1)]

# **Why it works.** Decrease leading padding when the star count rises.
#
# **Steps for the first case**
# - Check the first case: stars(3).
# - Call stars() with n = 3.
# - Line 2: i becomes 1.
# - Line 2: i becomes 2.
# - Line 2: i becomes 3.
# - stars() returns ['  *', ' **', '***'].
#
# **Watch out.** Testing only the first example. Run the boundary cases before you call the task finished.

# %%
assert stars(3) == ['  *', ' **', '***']
assert stars(0) == []
assert stars(1) == ['*']
print('All 3 tests passed')

# ### L16. Visit a matrix by rows reversing alternate rows
# Foundational / 4 marks / about 6 minutes / Nested loops
#
# Visit a matrix by rows reversing alternate rows.
#
# Signature: `snake(rows)`
#
# Argument types in the tests: list. Return the result and do not print it.
#
# Sample results:
# - `snake([[1, 2], [3, 4], [5]])` returns `[1, 2, 4, 3, 5]`
# - `snake([])` returns `[]`

# %%
def snake(rows):
    return [v for i, row in enumerate(rows) for v in (row if i % 2 == 0 else row[::-1])]

# **Why it works.** Use parity to choose the traversal for each row.
#
# **Steps for the first case**
# - Check the first case: snake([[1, 2], [3, 4], [5]]).
# - Call snake() with rows = [[1, 2], [3, 4], [5]].
# - Line 2: i becomes 0.
# - Line 2: row becomes [1, 2].
# - Line 2: v becomes 1.
# - Line 2: the condition is True.
# - Line 2: v becomes 2.
# - Line 2: i becomes 1.
# - Line 2: row becomes [3, 4].
# - Line 2: v becomes 4.
# - The same pattern continues for 6 more steps.
# - snake() returns [1, 2, 4, 3, 5].
#
# **Watch out.** Testing only the first example. Run the boundary cases before you call the task finished.

# %%
assert snake([[1, 2], [3, 4], [5]]) == [1, 2, 4, 3, 5]
assert snake([]) == []
print('All 2 tests passed')

# ### L17. Number classroom seats by row skipping blocked pairs
# Intermediate / 5 marks / about 10 minutes / Nested loops
#
# Number classroom seats by row skipping blocked pairs.
#
# Signature: `desks(r,c,blocked)`
#
# Argument types in the tests: int, int, list. Return the result and do not print it.
#
# Sample results:
# - `desks(2, 2, [(1, 1)])` returns `[(1, 2), (2, 1), (2, 2)]`
# - `desks(0, 4, [])` returns `[]`

# %%
def desks(r, c, blocked):
    return [(i, j) for i in range(1, r + 1) for j in range(1, c + 1) if (i, j) not in blocked]

# **Why it works.** Check a full coordinate before accepting a seat.
#
# **Steps for the first case**
# - Check the first case: desks(2, 2, [(1, 1)]).
# - Call desks() with r = 2, c = 2, blocked = [(1, 1)].
# - Line 2: i becomes 1.
# - Line 2: j becomes 1.
# - Line 2: j becomes 2.
# - Line 2: i becomes 2.
# - Line 2: j becomes 1.
# - Line 2: j becomes 2.
# - desks() returns [(1, 2), (2, 1), (2, 2)].
#
# **Watch out.** Testing only the first example. Run the boundary cases before you call the task finished.

# %%
assert desks(2, 2, [(1, 1)]) == [(1, 2), (2, 1), (2, 2)]
assert desks(0, 4, []) == []
print('All 2 tests passed')

# ### L18. Count how many other scores each student strictly beats
# Foundational / 4 marks / about 6 minutes / Nested loops
#
# Count how many other scores each student strictly beats.
#
# Signature: `beat(scores)`
#
# Argument types in the tests: list. Return the result and do not print it.
#
# Sample results:
# - `beat([5, 3, 5])` returns `[1, 0, 1]`
# - `beat([])` returns `[]`

# %%
def beat(scores):
    return [sum((y < x for y in scores)) for x in scores]

# **Why it works.** Compare each score with every score. Strict comparison excludes ties.
#
# **Steps for the first case**
# - Check the first case: beat([5, 3, 5]).
# - Call beat() with scores = [5, 3, 5].
# - Line 2: y becomes 5.
# - Line 2: y becomes 3.
# - Line 2: y becomes 5.
# - Line 2: y becomes 3.
# - Line 2: y becomes 5.
# - Line 2: y becomes 3.
# - Line 2: y becomes 5.
# - beat() returns [1, 0, 1].
#
# **Watch out.** Testing only the first example. Run the boundary cases before you call the task finished.

# %%
assert beat([5, 3, 5]) == [1, 0, 1]
assert beat([]) == []
assert beat([1]) == [0]
print('All 3 tests passed')

# ### L19. Locate the first negative matrix element or None
# Foundational / 4 marks / about 6 minutes / Nested loops
#
# Locate the first negative matrix element or None.
#
# Signature: `locate(rows)`
#
# Argument types in the tests: list. Return the result and do not print it.
#
# Sample results:
# - `locate([[1], [-2, 3]])` returns `(1, 0)`
# - `locate([])` returns `None`

# %%
def locate(rows):
    for i, row in enumerate(rows):
        for j, v in enumerate(row):
            if v < 0:
                return (i, j)
    return None

# **Why it works.** A return exits both loops and the function.
#
# **Steps for the first case**
# - Check the first case: locate([[1], [-2, 3]]).
# - Call locate() with rows = [[1], [-2, 3]].
# - Line 2: i becomes 0.
# - Line 2: row becomes [1].
# - Line 3: j becomes 0.
# - Line 3: v becomes 1.
# - Line 4: the condition is False.
# - Line 2: i becomes 1.
# - Line 2: row becomes [-2, 3].
# - Line 3: v becomes -2.
# - Line 4: the condition is True.
# - locate() returns (1, 0).
#
# **Watch out.** Testing only the first example. Run the boundary cases before you call the task finished.

# %%
assert locate([[1], [-2, 3]]) == (1, 0)
assert locate([]) == None
assert locate([[]]) == None
print('All 3 tests passed')

# ### L20. Take the prefix before zero in each row separately
# Intermediate / 5 marks / about 10 minutes / Nested loops
#
# Take the prefix before zero in each row separately.
#
# Signature: `prefix(rows)`
#
# Argument types in the tests: list. Return the result and do not print it.
#
# Sample results:
# - `prefix([[2, 0, 3], [1, 2]])` returns `[[2], [1, 2]]`
# - `prefix([[]])` returns `[[]]`

# %%
def prefix(rows):
    out = []
    for row in rows:
        part = []
        for v in row:
            if v == 0:
                break
            part.append(v)
        out.append(part)
    return out

# **Why it works.** The inner break ends the current row only.
#
# **Steps for the first case**
# - Check the first case: prefix([[2, 0, 3], [1, 2]]).
# - Call prefix() with rows = [[2, 0, 3], [1, 2]].
# - Line 2: out becomes [].
# - Line 3: row becomes [2, 0, 3].
# - Line 4: part becomes [].
# - Line 5: v becomes 2.
# - Line 6: the condition is False.
# - Line 8: part becomes [2].
# - Line 5: v becomes 0.
# - Line 6: the condition is True.
# - The same pattern continues for 10 more steps.
# - prefix() returns [[2], [1, 2]].
#
# **Watch out.** Testing only the first example. Run the boundary cases before you call the task finished.

# %%
assert prefix([[2, 0, 3], [1, 2]]) == [[2], [1, 2]]
assert prefix([[]]) == [[]]
print('All 2 tests passed')

# ### L23. Match each word with the count of consecutive leading spaces
# Intermediate / 5 marks / about 10 minutes / Nested loops
#
# Match each word with the count of consecutive leading spaces.
#
# Signature: `indent(words)`
#
# Argument types in the tests: list. Return the result and do not print it.
#
# Sample results:
# - `indent([' a', '  x', 'b'])` returns `[1, 2, 0]`
# - `indent([])` returns `[]`

# %%
def indent(words):
    out = []
    for w in words:
        i = 0
        while i < len(w) and w[i] == ' ':
            i += 1
        out.append(i)
    return out

# **Why it works.** Reset the inner counter before examining a new word.
#
# **Steps for the first case**
# - Check the first case: indent([' a', '  x', 'b']).
# - Call indent() with words = [' a', '  x', 'b'].
# - Line 2: out becomes [].
# - Line 3: w becomes ' a'.
# - Line 4: i becomes 0.
# - Line 5: the condition is True.
# - Line 6: i becomes 1.
# - Line 5: the condition is False.
# - Line 7: out becomes [1].
# - Line 3: w becomes '  x'.
# - The same pattern continues for 11 more steps.
# - indent() returns [1, 2, 0].
#
# **Watch out.** Testing only the first example. Run the boundary cases before you call the task finished.

# %%
assert indent([' a', '  x', 'b']) == [1, 2, 0]
assert indent([]) == []
print('All 2 tests passed')

# ### L24. Count visits in nested while loops whose inner limit equals its row from one to n
# Foundational / 4 marks / about 6 minutes / Nested loops
#
# Count visits in nested while loops whose inner limit equals its row from one to n.
#
# Signature: `visits(n)`
#
# Argument types in the tests: int. Return the result and do not print it.
#
# Sample results:
# - `visits(4)` returns `10`
# - `visits(0)` returns `0`

# %%
def visits(n):
    i = visits = 0
    while i < n:
        i += 1
        j = 0
        while j < i:
            visits += 1
            j += 1
    return visits

# **Why it works.** Initialize the column counter inside the outer loop and update both indices.
#
# **Steps for the first case**
# - Check the first case: visits(4).
# - Call visits() with n = 4.
# - Line 2: i becomes 0.
# - Line 2: visits becomes 0.
# - Line 3: the condition is True.
# - Line 4: i becomes 1.
# - Line 5: j becomes 0.
# - Line 6: the condition is True.
# - Line 7: visits becomes 1.
# - Line 8: j becomes 1.
# - The same pattern continues for 41 more steps.
# - visits() returns 10.
#
# **Watch out.** Testing only the first example. Run the boundary cases before you call the task finished.

# %%
assert visits(4) == 10
assert visits(0) == 0
assert visits(1) == 1
print('All 3 tests passed')

# ## Quick checks
# - An outer loop runs 5 times and its inner loop is `for k in range(2, 6)`. How many times does the inner body run? **20. The inner range has 4 members (2, 3, 4, 5) and 5 × 4 is 20.**

# ## Self-assessment
# - Which task took the longest, and which rule would have helped?
# - Repeat every task you could not finish without looking at the solution, on a different day.
# - Move on when you can solve four out of five tasks unaided.

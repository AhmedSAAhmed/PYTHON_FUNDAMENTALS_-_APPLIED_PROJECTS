# # Nested loops
# **Ahmed Salama | Python Fundamentals & Applied Projects**
#
# Student notebook. Save a copy in Drive before you start.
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
    pass

# %%
check([
    ('table(3)', [[1, 2, 3], [2, 4, 6], [3, 6, 9]]),
    ('table(0)', []),
    ('table(1)', [[1]]),
])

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
    pass

# %%
check([
    ('numbers(3)', ['1', '12', '123']),
    ('numbers(1)', ['1']),
    ('numbers(0)', []),
])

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
    pass

# %%
check([
    ('stars(3)', ['  *', ' **', '***']),
    ('stars(0)', []),
    ('stars(1)', ['*']),
])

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
    pass

# %%
check([
    ('snake([[1, 2], [3, 4], [5]])', [1, 2, 4, 3, 5]),
    ('snake([])', []),
])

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
def desks(r,c,blocked):
    pass

# %%
check([
    ('desks(2, 2, [(1, 1)])', [(1, 2), (2, 1), (2, 2)]),
    ('desks(0, 4, [])', []),
])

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
    pass

# %%
check([
    ('beat([5, 3, 5])', [1, 0, 1]),
    ('beat([])', []),
    ('beat([1])', [0]),
])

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
    pass

# %%
check([
    ('locate([[1], [-2, 3]])', (1, 0)),
    ('locate([])', None),
    ('locate([[]])', None),
])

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
    pass

# %%
check([
    ('prefix([[2, 0, 3], [1, 2]])', [[2], [1, 2]]),
    ('prefix([[]])', [[]]),
])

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
    pass

# %%
check([
    ("indent([' a', '  x', 'b'])", [1, 2, 0]),
    ('indent([])', []),
])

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
    pass

# %%
check([
    ('visits(4)', 10),
    ('visits(0)', 0),
    ('visits(1)', 1),
])

# ## Quick checks
# - An outer loop runs 5 times and its inner loop is `for k in range(2, 6)`. How many times does the inner body run?

# ## Self-assessment
# - Which task took the longest, and which rule would have helped?
# - Repeat every task you could not finish without looking at the solution, on a different day.
# - Move on when you can solve four out of five tasks unaided.

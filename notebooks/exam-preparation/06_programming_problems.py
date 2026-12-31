# # Programming problems
# **Ahmed Salama | Python Fundamentals & Applied Projects**
#
# Student notebook. Save a copy in Drive before you start.
#
# Files created here are temporary. Download anything you want to keep. Use invented data only.

# ## Learning objectives
# - Work without running code until your answer is written.
# - Compare every step with the explanation.
# - Record the topics you need to revise.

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

# ### R01. Calculate parcel cost of 8 for the first kg plus 3 for each started extra kg, zero for nonpositive weight
# Intermediate / 5 marks / about 10 minutes / Integers and floats
#
# Calculate parcel cost of 8 for the first kg plus 3 for each started extra kg, zero for nonpositive weight.
#
# Signature: `post(kg)`
#
# Argument types in the tests: float or int. Return the result and do not print it.
#
# Sample results:
# - `post(1.2)` returns `11`
# - `post(0)` returns `0`

# %%
def post(kg):
    pass

# %%
check([
    ('post(1.2)', 11),
    ('post(0)', 0),
    ('post(1)', 8),
    ('post(3)', 14),
])

# ### R02. Return minimum buses of capacity k for n riders, None if capacity is not positive
# Intermediate / 5 marks / about 10 minutes / Arithmetic and logical operators
#
# Return minimum buses of capacity k for n riders, None if capacity is not positive.
#
# Signature: `buses(n,k)`
#
# Argument types in the tests: int, int. Return the result and do not print it.
#
# Sample results:
# - `buses(20, 6)` returns `4`
# - `buses(0, 8)` returns `0`

# %%
def buses(n,k):
    pass

# %%
check([
    ('buses(20, 6)', 4),
    ('buses(0, 8)', 0),
    ('buses(4, 0)', None),
    ('buses(6, 3)', 2),
])

# ### R03. Classify tickets as free below 5, reduced under 16 or from 65, standard otherwise, invalid below zero
# Challenging / 8 marks / about 16 minutes / If, elif and else statements
#
# Classify tickets as free below 5, reduced under 16 or from 65, standard otherwise, invalid below zero.
#
# Signature: `ticket(age)`
#
# Argument types in the tests: int. Return the result and do not print it.
#
# Sample results:
# - `ticket(65)` returns `'reduced'`
# - `ticket(5)` returns `'reduced'`

# %%
def ticket(age):
    pass

# %%
check([
    ('ticket(65)', 'reduced'),
    ('ticket(5)', 'reduced'),
    ('ticket(16)', 'standard'),
    ('ticket(4)', 'free'),
    ('ticket(-1)', 'invalid'),
])

# ### R04. Hide all but the final four characters of a label
# Intermediate / 5 marks / about 10 minutes / Strings and string manipulation
#
# Hide all but the final four characters of a label.
#
# Signature: `mask(s)`
#
# Argument types in the tests: str. Return the result and do not print it.
#
# Sample results:
# - `mask('123456')` returns `'**3456'`
# - `mask('abcd')` returns `'abcd'`

# %%
def mask(s):
    pass

# %%
check([
    ("mask('123456')", '**3456'),
    ("mask('abcd')", 'abcd'),
    ("mask('')", ''),
    ("mask('abc')", 'abc'),
])

# ### R05. Produce numbered receipt lines with two decimal places separated by newlines
# Challenging / 8 marks / about 16 minutes / Input and output
#
# Produce numbered receipt lines with two decimal places separated by newlines.
#
# Signature: `receipt(a)`
#
# Argument types in the tests: list. Return the result and do not print it.
#
# Sample results:
# - `receipt([4, 1.5])` returns `'1. 4.00\n2. 1.50'`
# - `receipt([])` returns `''`

# %%
def receipt(a):
    pass

# %%
check([
    ('receipt([4, 1.5])', '1. 4.00\n2. 1.50'),
    ('receipt([])', ''),
    ('receipt([0])', '1. 0.00'),
])

# ### R06. Find the longest streak of strictly positive readings
# Challenging / 8 marks / about 16 minutes / For loops
#
# Find the longest streak of strictly positive readings.
#
# Signature: `streak(a)`
#
# Argument types in the tests: list. Return the result and do not print it.
#
# Sample results:
# - `streak([1, 2, 0, 4])` returns `2`
# - `streak([])` returns `0`

# %%
def streak(a):
    pass

# %%
check([
    ('streak([1, 2, 0, 4])', 2),
    ('streak([])', 0),
    ('streak([-2, 1, 1, 1])', 3),
])

# ### R07. Return the number of digits in a signed integer without converting to text
# Challenging / 8 marks / about 16 minutes / While loops
#
# Return the number of digits in a signed integer without converting to text.
#
# Signature: `digits(n)`
#
# Argument types in the tests: int. Return the result and do not print it.
#
# Sample results:
# - `digits(-1200)` returns `4`
# - `digits(0)` returns `1`

# %%
def digits(n):
    pass

# %%
check([
    ('digits(-1200)', 4),
    ('digits(0)', 1),
    ('digits(7)', 1),
])

# ### R08. List pairs of different indices in ascending order whose values sum to a target
# Challenging / 8 marks / about 16 minutes / Nested loops
#
# List pairs of different indices in ascending order whose values sum to a target.
#
# Signature: `pairs(a,t)`
#
# Argument types in the tests: list, int. Return the result and do not print it.
#
# Sample results:
# - `pairs([1, 2, 2, 3], 4)` returns `[(0, 3), (1, 2)]`
# - `pairs([], 0)` returns `[]`

# %%
def pairs(a,t):
    pass

# %%
check([
    ('pairs([1, 2, 2, 3], 4)', [(0, 3), (1, 2)]),
    ('pairs([], 0)', []),
    ('pairs([2, 2, 2], 4)', [(0, 1), (0, 2), (1, 2)]),
])

# ### R09. Process a queue until STOP, omit blank entries and preserve other strings
# Challenging / 8 marks / about 16 minutes / Break and continue
#
# Process a queue until STOP, omit blank entries and preserve other strings.
#
# Signature: `queue(a)`
#
# Argument types in the tests: list. Return the result and do not print it.
#
# Sample results:
# - `queue(['a', '', 'b', 'STOP', 'c'])` returns `['a', 'b']`
# - `queue([])` returns `[]`

# %%
def queue(a):
    pass

# %%
check([
    ("queue(['a', '', 'b', 'STOP', 'c'])", ['a', 'b']),
    ('queue([])', []),
    ("queue(['STOP'])", []),
])

# ### R10. Generate ticket codes for rows A through C and seats 1 to n in row order
# Intermediate / 5 marks / about 10 minutes / Range
#
# Generate ticket codes for rows A through C and seats 1 to n in row order.
#
# Signature: `seats(n)`
#
# Argument types in the tests: int. Return the result and do not print it.
#
# Sample results:
# - `seats(2)` returns `['A1', 'A2', 'B1', 'B2', 'C1', 'C2']`
# - `seats(0)` returns `[]`

# %%
def seats(n):
    pass

# %%
check([
    ('seats(2)', ['A1', 'A2', 'B1', 'B2', 'C1', 'C2']),
    ('seats(0)', []),
    ('seats(1)', ['A1', 'B1', 'C1']),
])

# ### R11. Combine two sorted price lists into one ordered list retaining duplicates
# Intermediate / 5 marks / about 10 minutes / Lists
#
# Combine two sorted price lists into one ordered list retaining duplicates.
#
# Signature: `prices(a,b)`
#
# Argument types in the tests: list, list. Return the result and do not print it.
#
# Sample results:
# - `prices([2, 4], [1, 2])` returns `[1, 2, 2, 4]`
# - `prices([], [4])` returns `[4]`

# %%
def prices(a,b):
    pass

# %%
check([
    ('prices([2, 4], [1, 2])', [1, 2, 2, 4]),
    ('prices([], [4])', [4]),
    ('prices([], [])', []),
])

# ### R12. Return the best player and score, earliest entry wins ties or None
# Intermediate / 5 marks / about 10 minutes / Tuples
#
# Return the best player and score, earliest entry wins ties or None.
#
# Signature: `winner(rows)`
#
# Argument types in the tests: list. Return the result and do not print it.
#
# Sample results:
# - `winner([('A', 3), ('B', 3)])` returns `('A', 3)`
# - `winner([])` returns `None`

# %%
def winner(rows):
    pass

# %%
check([
    ("winner([('A', 3), ('B', 3)])", ('A', 3)),
    ('winner([])', None),
    ("winner([('X', -2)])", ('X', -2)),
])

# ### R13. List sorted participants registered for exactly one of two events
# Intermediate / 5 marks / about 10 minutes / Sets
#
# List sorted participants registered for exactly one of two events.
#
# Signature: `exclusive(a,b)`
#
# Argument types in the tests: list, list. Return the result and do not print it.
#
# Sample results:
# - `exclusive(['A', 'B'], ['B', 'C'])` returns `['A', 'C']`
# - `exclusive([], [])` returns `[]`

# %%
def exclusive(a,b):
    pass

# %%
check([
    ("exclusive(['A', 'B'], ['B', 'C'])", ['A', 'C']),
    ('exclusive([], [])', []),
    ('exclusive([1, 1], [2])', [1, 2]),
])

# ### R14. Group delivery codes by first letter, skipping empty labels
# Challenging / 8 marks / about 16 minutes / Dictionaries
#
# Group delivery codes by first letter, skipping empty labels.
#
# Signature: `routes(a)`
#
# Argument types in the tests: list. Return the result and do not print it.
#
# Sample results:
# - `routes(['A1', 'B2', 'A3'])` returns `{'A': ['A1', 'A3'], 'B': ['B2']}`
# - `routes([''])` returns `{}`

# %%
def routes(a):
    pass

# %%
check([
    ("routes(['A1', 'B2', 'A3'])", {'A': ['A1', 'A3'], 'B': ['B2']}),
    ("routes([''])", {}),
    ('routes([])', {}),
])

# ### R15. Split a message into chunks of width k, returning None for invalid width
# Challenging / 8 marks / about 16 minutes / Indexing and slicing
#
# Split a message into chunks of width k, returning None for invalid width.
#
# Signature: `chunks(s,k)`
#
# Argument types in the tests: str, int. Return the result and do not print it.
#
# Sample results:
# - `chunks('abcde', 2)` returns `['ab', 'cd', 'e']`
# - `chunks('', 3)` returns `[]`

# %%
def chunks(s,k):
    pass

# %%
check([
    ("chunks('abcde', 2)", ['ab', 'cd', 'e']),
    ("chunks('', 3)", []),
    ("chunks('tea', 0)", None),
])

# ### R16. Return sorted names of students with average at least 70, skipping missing scores
# Challenging / 8 marks / about 16 minutes / List comprehensions
#
# Return sorted names of students with average at least 70, skipping missing scores.
#
# Signature: `passed(d)`
#
# Argument types in the tests: dict. Return the result and do not print it.
#
# Sample results:
# - `passed({'Jo': [60, 80], 'Bo': []})` returns `['Jo']`
# - `passed({})` returns `[]`

# %%
def passed(d):
    pass

# %%
check([
    ("passed({'Jo': [60, 80], 'Bo': []})", ['Jo']),
    ('passed({})', []),
    ("passed({'A': [69]})", []),
])

# ### R17. Apply a price change to copies of flat product dictionaries
# Challenging / 8 marks / about 16 minutes / Mutability and immutability
#
# Apply a price change to copies of flat product dictionaries.
#
# Signature: `revise(rows,delta)`
#
# Argument types in the tests: list, int. Return the result and do not print it.
#
# Sample results:
# - `revise([{'p': 4}], 2)` returns `[{'p': 6}]`
# - `revise([], 1)` returns `[]`

# %%
def revise(rows,delta):
    pass

# %%
check([
    ("revise([{'p': 4}], 2)", [{'p': 6}]),
    ('revise([], 1)', []),
    ("revise([{'p': 10, 'id': 2}], -2)", [{'p': 8, 'id': 2}]),
])

# ### R18. Apply tiered billing, first ten units at base rate and extras at twice the rate
# Intermediate / 5 marks / about 10 minutes / Parameters and arguments
#
# Apply tiered billing, first ten units at base rate and extras at twice the rate.
#
# Signature: `charge(n,base)`
#
# Argument types in the tests: int, int. Return the result and do not print it.
#
# Sample results:
# - `charge(12, 3)` returns `42`
# - `charge(10, 4)` returns `40`

# %%
def charge(n,base):
    pass

# %%
check([
    ('charge(12, 3)', 42),
    ('charge(10, 4)', 40),
    ('charge(0, 1)', 0),
])

# ### R19. Report net cash and the number of withdrawals from signed transfers
# Intermediate / 5 marks / about 10 minutes / Return values
#
# Report net cash and the number of withdrawals from signed transfers.
#
# Signature: `cash(a)`
#
# Argument types in the tests: list. Return the result and do not print it.
#
# Sample results:
# - `cash([10, -2, -3])` returns `(5, 2)`
# - `cash([])` returns `(0, 0)`

# %%
def cash(a):
    pass

# %%
check([
    ('cash([10, -2, -3])', (5, 2)),
    ('cash([])', (0, 0)),
    ('cash([0, 1])', (1, 0)),
])

# ### R20. Calculate maximum nesting depth where scalars have depth zero and empty lists depth one
# Challenging / 8 marks / about 16 minutes / Recursion
#
# Calculate maximum nesting depth where scalars have depth zero and empty lists depth one.
#
# Signature: `depth(x)`
#
# Argument types in the tests: int or list. Return the result and do not print it.
#
# Sample results:
# - `depth([1, [2, []]])` returns `3`
# - `depth([])` returns `1`

# %%
def depth(x):
    pass

# %%
check([
    ('depth([1, [2, []]])', 3),
    ('depth([])', 1),
    ('depth(3)', 0),
])

# ### R21. Parse price strings, counting invalid entries separately from the total
# Challenging / 8 marks / about 16 minutes / Exceptions
#
# Parse price strings, counting invalid entries separately from the total.
#
# Signature: `audit(a)`
#
# Argument types in the tests: list. Return the result and do not print it.
#
# Sample results:
# - `audit(['2', 'bad', '3'])` returns `(5, 1)`
# - `audit([])` returns `(0, 0)`

# %%
def audit(a):
    pass

# %%
check([
    ("audit(['2', 'bad', '3'])", (5, 1)),
    ('audit([])', (0, 0)),
    ("audit(['0', '-1', 'x'])", (-1, 1)),
])

# ### R22. Return a safe percentage or None for a zero divisor or invalid text
# Challenging / 8 marks / about 16 minutes / Try and except
#
# Return a safe percentage or None for a zero divisor or invalid text.
#
# Signature: `percent(a,b)`
#
# Argument types in the tests: str, str. Return the result and do not print it.
#
# Sample results:
# - `percent('3', '4')` returns `75.0`
# - `percent('1', '0')` returns `None`

# %%
def percent(a,b):
    pass

# %%
check([
    ("percent('3', '4')", 75.0),
    ("percent('1', '0')", None),
    ("percent('x', '4')", None),
])

# ### R23. Check whether a roster has distinct nonblank identifiers ignoring case and outer spaces
# Challenging / 8 marks / about 16 minutes / Testing and assertions
#
# Check whether a roster has distinct nonblank identifiers ignoring case and outer spaces.
#
# Signature: `valid(a)`
#
# Argument types in the tests: list. Return the result and do not print it.
#
# Sample results:
# - `valid([' A', 'a'])` returns `False`
# - `valid([])` returns `True`

# %%
def valid(a):
    pass

# %%
check([
    ("valid([' A', 'a'])", False),
    ('valid([])', True),
    ("valid(['x', ' '])", False),
    ("valid(['ab'])", True),
])

# ### R24. Find the total of the two diagonals of a square matrix counting the center once
# Challenging / 8 marks / about 16 minutes / Nested loops
#
# Find the total of the two diagonals of a square matrix counting the center once.
#
# Signature: `cross(a)`
#
# Argument types in the tests: list. Return the result and do not print it.
#
# Sample results:
# - `cross([[1, 2], [3, 4]])` returns `10`
# - `cross([[5]])` returns `5`

# %%
def cross(a):
    pass

# %%
check([
    ('cross([[1, 2], [3, 4]])', 10),
    ('cross([[5]])', 5),
    ('cross([])', 0),
])

# ### R25. Reconcile a stock dictionary with signed movements, rejecting any intermediate negative count
# Challenging / 8 marks / about 16 minutes / Dictionaries
#
# Reconcile a stock dictionary with signed movements, rejecting any intermediate negative count. Return None when the input is refused or there is no result.
#
# Signature: `reconcile(d,moves)`
#
# Argument types in the tests: dict, list. Return the result and do not print it.
#
# Sample results:
# - `reconcile({'a': 3}, [('a', -2)])` returns `{'a': 1}`
# - `reconcile({}, [('b', -1), ('b', 2)])` returns `None`

# %%
def reconcile(d,moves):
    pass

# %%
check([
    ("reconcile({'a': 3}, [('a', -2)])", {'a': 1}),
    ("reconcile({}, [('b', -1), ('b', 2)])", None),
    ('reconcile({}, [])', {}),
])

# ## Self-assessment
# - Which task took the longest, and which rule would have helped?
# - Repeat every task you could not finish without looking at the solution, on a different day.
# - Move on when you can solve four out of five tasks unaided.

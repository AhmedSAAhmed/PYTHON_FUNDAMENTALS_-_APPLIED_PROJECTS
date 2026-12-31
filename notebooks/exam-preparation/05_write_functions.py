# # Write functions independently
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

# ### W01. Test whether an integer is prime
# Challenging / 8 marks / about 16 minutes / For loops
#
# Test whether an integer is prime.
#
# Signature: `prime(n)`
#
# Argument types in the tests: int. Return the result and do not print it.
#
# Sample results:
# - `prime(2)` returns `True`
# - `prime(1)` returns `False`

# %%
def prime(n):
    pass

# %%
check([
    ('prime(2)', True),
    ('prime(1)', False),
    ('prime(-7)', False),
    ('prime(49)', False),
    ('prime(13)', True),
])

# ### W02. Count vowels ignoring case
# Intermediate / 5 marks / about 10 minutes / Strings and string manipulation
#
# Count vowels ignoring case.
#
# Signature: `vowels(s)`
#
# Argument types in the tests: str. Return the result and do not print it.
#
# Sample results:
# - `vowels('Aloe')` returns `3`
# - `vowels('')` returns `0`

# %%
def vowels(s):
    pass

# %%
check([
    ("vowels('Aloe')", 3),
    ("vowels('')", 0),
    ("vowels('dry')", 0),
    ("vowels('Aa')", 2),
])

# ### W03. Reverse text exactly
# Intermediate / 5 marks / about 10 minutes / Indexing and slicing
#
# Reverse text exactly.
#
# Signature: `reverse(s)`
#
# Argument types in the tests: str. Return the result and do not print it.
#
# Sample results:
# - `reverse('a b')` returns `'b a'`
# - `reverse('')` returns `''`

# %%
def reverse(s):
    pass

# %%
check([
    ("reverse('a b')", 'b a'),
    ("reverse('')", ''),
    ("reverse('aa')", 'aa'),
])

# ### W04. Check a palindrome ignoring spaces and case
# Intermediate / 5 marks / about 10 minutes / Strings and string manipulation
#
# Check a palindrome ignoring spaces and case.
#
# Signature: `mirror(s)`
#
# Argument types in the tests: str. Return the result and do not print it.
#
# Sample results:
# - `mirror('Nurses run')` returns `True`
# - `mirror('')` returns `True`

# %%
def mirror(s):
    pass

# %%
check([
    ("mirror('Nurses run')", True),
    ("mirror('')", True),
    ("mirror('desk')", False),
])

# ### W05. Find the second-largest distinct integer or None
# Challenging / 8 marks / about 16 minutes / Sets
#
# Find the second-largest distinct integer or None.
#
# Signature: `runner_up(a)`
#
# Argument types in the tests: list. Return the result and do not print it.
#
# Sample results:
# - `runner_up([7, 7, 5])` returns `5`
# - `runner_up([])` returns `None`

# %%
def runner_up(a):
    pass

# %%
check([
    ('runner_up([7, 7, 5])', 5),
    ('runner_up([])', None),
    ('runner_up([-1, -3])', -3),
    ('runner_up([2, 2])', None),
])

# ### W06. Deduplicate hashable values in arrival order
# Intermediate / 5 marks / about 10 minutes / Dictionaries
#
# Deduplicate hashable values in arrival order.
#
# Signature: `unique(a)`
#
# Argument types in the tests: list. Return the result and do not print it.
#
# Sample results:
# - `unique([3, 1, 3, 2])` returns `[3, 1, 2]`
# - `unique([])` returns `[]`

# %%
def unique(a):
    pass

# %%
check([
    ('unique([3, 1, 3, 2])', [3, 1, 2]),
    ('unique([])', []),
    ("unique(['a', 'a'])", ['a']),
])

# ### W07. Mean of grades or None for empty or out of range
# Challenging / 8 marks / about 16 minutes / Return values
#
# Mean of grades or None for empty or out of range.
#
# Signature: `mean_grade(a)`
#
# Argument types in the tests: list. Return the result and do not print it.
#
# Sample results:
# - `mean_grade([90, 70])` returns `80.0`
# - `mean_grade([])` returns `None`

# %%
def mean_grade(a):
    pass

# %%
check([
    ('mean_grade([90, 70])', 80.0),
    ('mean_grade([])', None),
    ('mean_grade([101])', None),
    ('mean_grade([0, 100])', 50.0),
    ('mean_grade([-1])', None),
])

# ### W08. Count words ignoring case and splitting whitespace
# Challenging / 8 marks / about 16 minutes / Dictionaries
#
# Count words ignoring case and splitting whitespace.
#
# Signature: `frequencies(s)`
#
# Argument types in the tests: str. Return the result and do not print it.
#
# Sample results:
# - `frequencies('Go go up')` returns `{'go': 2, 'up': 1}`
# - `frequencies('')` returns `{}`

# %%
def frequencies(s):
    pass

# %%
check([
    ("frequencies('Go go up')", {'go': 2, 'up': 1}),
    ("frequencies('')", {}),
    ("frequencies(' a  b ')", {'a': 1, 'b': 1}),
])

# ### W09. Merge two dictionaries with the right side winning
# Intermediate / 5 marks / about 10 minutes / Dictionaries
#
# Merge two dictionaries with the right side winning.
#
# Signature: `merge(a,b)`
#
# Argument types in the tests: dict, dict. Return the result and do not print it.
#
# Sample results:
# - `merge({'a': 2}, {'a': 4})` returns `{'a': 4}`
# - `merge({}, {})` returns `{}`

# %%
def merge(a,b):
    pass

# %%
check([
    ("merge({'a': 2}, {'a': 4})", {'a': 4}),
    ('merge({}, {})', {}),
    ("merge({'x': 1}, {'y': 2})", {'x': 1, 'y': 2}),
])

# ### W10. Compute factorial recursively or None for negatives
# Challenging / 8 marks / about 16 minutes / Recursion
#
# Compute factorial recursively or None for negatives.
#
# Signature: `fact(n)`
#
# Argument types in the tests: int. Return the result and do not print it.
#
# Sample results:
# - `fact(5)` returns `120`
# - `fact(0)` returns `1`

# %%
def fact(n):
    pass

# %%
check([
    ('fact(5)', 120),
    ('fact(0)', 1),
    ('fact(-2)', None),
    ('fact(1)', 1),
])

# ### W11. Find a nonnegative greatest common divisor including gcd of two zeros as zero
# Challenging / 8 marks / about 16 minutes / While loops
#
# Find a nonnegative greatest common divisor including gcd of two zeros as zero.
#
# Signature: `gcd(a,b)`
#
# Argument types in the tests: int, int. Return the result and do not print it.
#
# Sample results:
# - `gcd(48, 18)` returns `6`
# - `gcd(-8, 12)` returns `4`

# %%
def gcd(a,b):
    pass

# %%
check([
    ('gcd(48, 18)', 6),
    ('gcd(-8, 12)', 4),
    ('gcd(0, 0)', 0),
    ('gcd(9, 0)', 9),
])

# ### W12. Total the expenses in one requested category
# Intermediate / 5 marks / about 10 minutes / Parameters and arguments
#
# Total the expenses in one requested category.
#
# Signature: `expenses(rows,category)`
#
# Argument types in the tests: list, str. Return the result and do not print it.
#
# Sample results:
# - `expenses([('bus', 3), ('tea', 4), ('bus', 2)], 'bus')` returns `5`
# - `expenses([], 'food')` returns `0`

# %%
def expenses(rows,category):
    pass

# %%
check([
    ("expenses([('bus', 3), ('tea', 4), ('bus', 2)], 'bus')", 5),
    ("expenses([], 'food')", 0),
    ("expenses([('a', -2)], 'a')", -2),
])

# ### W13. Parse whole numbers from text or return None
# Intermediate / 5 marks / about 10 minutes / Try and except
#
# Parse whole numbers from text or return None.
#
# Signature: `whole(s)`
#
# Argument types in the tests: str. Return the result and do not print it.
#
# Sample results:
# - `whole(' 17 ')` returns `17`
# - `whole('-5')` returns `-5`

# %%
def whole(s):
    pass

# %%
check([
    ("whole(' 17 ')", 17),
    ("whole('-5')", -5),
    ("whole('2.3')", None),
    ("whole('')", None),
    ("whole('bad')", None),
])

# ### W14. Read a text stream and return line and word counts
# Challenging / 8 marks / about 16 minutes / Reading and writing files
#
# Read a text stream and return line and word counts.
#
# Signature: `summary(text)`
#
# Argument types in the tests: str. Return the result and do not print it.
#
# Sample results:
# - `summary('one two\nthree')` returns `(2, 3)`
# - `summary('')` returns `(0, 0)`

# %%
def summary(text):
    pass

# %%
check([
    ("summary('one two\\nthree')", (2, 3)),
    ("summary('')", (0, 0)),
    ("summary('a\\n\\nb\\n')", (3, 2)),
])

# ### W15. Value stock from quantity and unit price pairs, rejecting negative entries with None
# Challenging / 8 marks / about 16 minutes / Lists
#
# Value stock from quantity and unit price pairs, rejecting negative entries with None.
#
# Signature: `value(rows)`
#
# Argument types in the tests: list. Return the result and do not print it.
#
# Sample results:
# - `value([(2, 4), (1, 8)])` returns `16`
# - `value([])` returns `0`

# %%
def value(rows):
    pass

# %%
check([
    ('value([(2, 4), (1, 8)])', 16),
    ('value([])', 0),
    ('value([(-1, 3)])', None),
    ('value([(0, 10)])', 0),
])

# ### W16. Rotate a tuple left by k, wrapping negative offsets
# Challenging / 8 marks / about 16 minutes / Tuples
#
# Rotate a tuple left by k, wrapping negative offsets.
#
# Signature: `rotate(t,k)`
#
# Argument types in the tests: tuple, int. Return the result and do not print it.
#
# Sample results:
# - `rotate((1, 2, 3), 4)` returns `(2, 3, 1)`
# - `rotate((), 5)` returns `()`

# %%
def rotate(t,k):
    pass

# %%
check([
    ('rotate((1, 2, 3), 4)', (2, 3, 1)),
    ('rotate((), 5)', ()),
    ('rotate((1, 2, 3), -1)', (3, 1, 2)),
])

# ### W17. Return the first nonrepeated character or None
# Challenging / 8 marks / about 16 minutes / Defining and calling functions
#
# Return the first nonrepeated character or None.
#
# Signature: `lonely(s)`
#
# Argument types in the tests: str. Return the result and do not print it.
#
# Sample results:
# - `lonely('swiss')` returns `'w'`
# - `lonely('')` returns `None`

# %%
def lonely(s):
    pass

# %%
check([
    ("lonely('swiss')", 'w'),
    ("lonely('')", None),
    ("lonely('abba')", None),
    ("lonely('a')", 'a'),
])

# ### W18. Sum multiples of three or five below a limit once
# Challenging / 8 marks / about 16 minutes / Range
#
# Sum multiples of three or five below a limit once.
#
# Signature: `multiples(n)`
#
# Argument types in the tests: int. Return the result and do not print it.
#
# Sample results:
# - `multiples(16)` returns `60`
# - `multiples(0)` returns `0`

# %%
def multiples(n):
    pass

# %%
check([
    ('multiples(16)', 60),
    ('multiples(0)', 0),
    ('multiples(-1)', 0),
    ('multiples(6)', 8),
])

# ### W19. Transpose rectangular rows and return None for ragged input
# Challenging / 8 marks / about 16 minutes / List comprehensions
#
# Transpose rectangular rows and return None for ragged input.
#
# Signature: `transpose(rows)`
#
# Argument types in the tests: list. Return the result and do not print it.
#
# Sample results:
# - `transpose([[1, 2], [3, 4]])` returns `[[1, 3], [2, 4]]`
# - `transpose([])` returns `[]`

# %%
def transpose(rows):
    pass

# %%
check([
    ('transpose([[1, 2], [3, 4]])', [[1, 3], [2, 4]]),
    ('transpose([])', []),
    ('transpose([[1], [2, 3]])', None),
])

# ### W20. Return running balances without modifying the caller list
# Challenging / 8 marks / about 16 minutes / Local and global scope
#
# Return running balances without modifying the caller list.
#
# Signature: `balances(opening,changes)`
#
# Argument types in the tests: int, list. Return the result and do not print it.
#
# Sample results:
# - `balances(10, [-4, 8])` returns `[6, 14]`
# - `balances(0, [])` returns `[]`

# %%
def balances(opening,changes):
    pass

# %%
check([
    ('balances(10, [-4, 8])', [6, 14]),
    ('balances(0, [])', []),
    ('balances(-1, [1, 0])', [0, 0]),
])

# ### W21. Find the first pair of indices with equal adjacent values or None
# Challenging / 8 marks / about 16 minutes / Break and continue
#
# Find the first pair of indices with equal adjacent values or None.
#
# Signature: `adjacent(a)`
#
# Argument types in the tests: list. Return the result and do not print it.
#
# Sample results:
# - `adjacent([3, 2, 2, 2])` returns `(1, 2)`
# - `adjacent([1])` returns `None`

# %%
def adjacent(a):
    pass

# %%
check([
    ('adjacent([3, 2, 2, 2])', (1, 2)),
    ('adjacent([1])', None),
    ('adjacent([])', None),
    ('adjacent([-1, -1])', (0, 1)),
])

# ### W22. Recursively flatten nested lists of integers
# Challenging / 8 marks / about 16 minutes / Recursion
#
# Recursively flatten nested lists of integers.
#
# Signature: `flatten(a)`
#
# Argument types in the tests: list. Return the result and do not print it.
#
# Sample results:
# - `flatten([1, [2, [3]], 4])` returns `[1, 2, 3, 4]`
# - `flatten([])` returns `[]`

# %%
def flatten(a):
    pass

# %%
check([
    ('flatten([1, [2, [3]], 4])', [1, 2, 3, 4]),
    ('flatten([])', []),
    ('flatten([[], [-1]])', [-1]),
])

# ### W23. Convert signed minutes to normalized hours and minutes
# Intermediate / 5 marks / about 10 minutes / Arithmetic and logical operators
#
# Convert signed minutes to normalized hours and minutes.
#
# Signature: `clock(n)`
#
# Argument types in the tests: int. Return the result and do not print it.
#
# Sample results:
# - `clock(65)` returns `(1, 5)`
# - `clock(-1)` returns `(23, 59)`

# %%
def clock(n):
    pass

# %%
check([
    ('clock(65)', (1, 5)),
    ('clock(-1)', (23, 59)),
    ('clock(0)', (0, 0)),
    ('clock(1440)', (0, 0)),
])

# ### W24. Partition values into negative and nonnegative lists in original order
# Challenging / 8 marks / about 16 minutes / Mutability and immutability
#
# Partition values into negative and nonnegative lists in original order.
#
# Signature: `partition(a)`
#
# Argument types in the tests: list. Return the result and do not print it.
#
# Sample results:
# - `partition([0, -2, 1, -1])` returns `([-2, -1], [0, 1])`
# - `partition([])` returns `([], [])`

# %%
def partition(a):
    pass

# %%
check([
    ('partition([0, -2, 1, -1])', ([-2, -1], [0, 1])),
    ('partition([])', ([], [])),
    ('partition([1, 1])', ([], [1, 1])),
])

# ### W25. Validate balanced round brackets while ignoring other characters
# Challenging / 8 marks / about 16 minutes / Testing and assertions
#
# Validate balanced round brackets while ignoring other characters.
#
# Signature: `balanced(s)`
#
# Argument types in the tests: str. Return the result and do not print it.
#
# Sample results:
# - `balanced('(a())')` returns `True`
# - `balanced(')(')` returns `False`

# %%
def balanced(s):
    pass

# %%
check([
    ("balanced('(a())')", True),
    ("balanced(')(')", False),
    ("balanced('(()')", False),
    ("balanced('')", True),
])

# ## Self-assessment
# - Which task took the longest, and which rule would have helped?
# - Repeat every task you could not finish without looking at the solution, on a different day.
# - Move on when you can solve four out of five tasks unaided.

# # Testing and assertions
# **Ahmed Salama | Python Fundamentals & Applied Projects**
#
# Student notebook. Save a copy in Drive before you start.
#
# Files created here are temporary. Download anything you want to keep. Use invented data only.

# ## Learning objectives
# - Write assertions for ordinary and boundary cases.
# - Test that bad input is refused.
# - Use doctest and unittest.

# ## Testing and assertions
#
# Running a program once and liking the answer is not a test. A test states the expected result before the code runs, and it can be repeated after every change.
#
# ### assert

# %%
def average(numbers):
    return sum(numbers) / len(numbers)

assert average([4, 6]) == 5
assert average([7]) == 7, "one number is its own average"
print("all passed")

# `assert condition, message` does nothing when the condition is true. When it is false, it raises AssertionError with the message.
#
# This program stops with an error:
#
# ```python
# def largest(numbers):
#     best = 0
#     for n in numbers:
#         if n > best:
#             best = n
#     return best
#
# assert largest([3, 9, 2]) == 9
# assert largest([-5, -2]) == -2, f"got {largest([-5, -2])}"
# ```
#
# `AssertionError: got 0`
#
# The first test passes and the second reveals the mistake: starting `best` at 0 is wrong when every number is negative.
#
# ### Choosing cases
#
# - An ordinary case, so you know the main idea works.
# - The boundaries: the first and last accepted values and the ones just outside.
# - An empty input, a single item and repeated items.
# - Invalid input, with a decision about what should happen.
#
# ### Testing that an exception is raised

# %%
def pay(amount):
    if amount <= 0:
        raise ValueError("amount must be positive")
    return amount

try:
    pay(0)
except ValueError:
    print("refused, as expected")
else:
    raise AssertionError("pay(0) should have been refused")

# ### Doctest: examples that check themselves

# %%
import doctest

def initials(name):
    """Return the first letter of each word.

    >>> initials("mona ali")
    'MA'
    >>> initials("")
    ''
    """
    return "".join(word[0].upper() for word in name.split())

print(doctest.run_docstring_examples(initials, {"initials": initials}))

# No failures are reported, so only the `None` returned by the call is printed. Change `'MA'` to `'M'` and run it again to see a failure report.
#
# ### unittest for larger programs

# %%
import io
import unittest

def discount(price, rate):
    return round(price * (1 - rate), 2)

class DiscountTests(unittest.TestCase):
    def test_ordinary(self):
        self.assertEqual(discount(200, 0.25), 150)

    def test_no_discount(self):
        self.assertEqual(discount(80, 0), 80)

suite = unittest.defaultTestLoader.loadTestsFromTestCase(DiscountTests)
result = unittest.TextTestRunner(stream=io.StringIO()).run(suite)
print(result.testsRun, "tests,", len(result.failures), "failures")

# Each method whose name starts with `test` is a separate check. In a file, you would run `python -m unittest` in the terminal. Both course projects are tested this way.
#
# ### assert is for programmers, not users
#
# Python can be started with an option that removes every `assert`. Use `raise` to reject bad input, and `assert` to check your own reasoning.
#
# **Common mistake.** Copying the program's output into the test as the expected value. If the program is wrong, the test now protects the mistake. Work the answer out by hand.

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

# ### P32. Check failure
# Foundational / 2 marks / about 3 minutes / Testing and assertions
#
# Write exactly what this program prints.
#
# ```python
# try:
#     assert 3 % 2 == 0, 'odd'
# except AssertionError as e:
#     print(e)
# ```

# %%
# Write your prediction as comments first.
# Then paste the program below and compare.


# ### C22. Check a list is already sorted
# Foundational / 2 marks / about 3 minutes / Testing and assertions
#
# Replace the blank so that the program does this: check a list is already sorted.
#
# ```python
# a=[1,2,2]
# assert ____
# print('ordered')
# ```
#
# Expected output:
#
# ```text
# ordered
# ```

# %%
# Completed program:


# ### I29. Check a negative balance
# Foundational / 3 marks / about 4 minutes / Testing and assertions
#
# Name the faulty line and the kind of error, then correct the program. Goal: check a negative balance.
#
# ```python
# left=-4
# assert left>0
# print('over')
# ```
#
# Expected output:
#
# ```text
# over
# ```

# %%
# Line number:
# Kind of error (syntax, runtime or logical):
# Cause:

# Corrected program:


# ### K26. Test the empty collection correctly
# Foundational / 2 marks / about 3 minutes / Testing and assertions
#
# Correct the program. Goal: test the empty collection correctly.
#
# ```python
# items=[]
# assert items
# print('empty')
# ```
#
# Expected output:
#
# ```text
# empty
# ```

# %%
# Corrected program:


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

# ### K05. Read a binary number
# Foundational / 2 marks / about 3 minutes / Type conversion
#
# Correct the program. Goal: read a binary number.
#
# ```python
# print(int('101'))
# ```
#
# Expected output:
#
# ```text
# 5
# ```

# %%
# Corrected program:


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

# ### O07. Build Grade with valid attribute for a real mark in the inclusive interval zero to one hundred
# Intermediate / 5 marks / about 10 minutes / Constructors
#
# Build Grade with valid attribute for a real mark in the inclusive interval zero to one hundred.
#
# Signature: `Grade(mark).valid`
#
# Argument types in the tests: int. Return the result and do not print it.
#
# Sample results:
# - `Grade(0).valid` returns `True`
# - `Grade(100).valid` returns `True`

# %%
class Grade:
    pass

# %%
check([
    ('Grade(0).valid', True),
    ('Grade(100).valid', True),
    ('Grade(-1).valid', False),
    ('Grade(101).valid', False),
])

# ## Quick checks
# - A function should accept marks from 0 to 100. Which four values test the boundaries?

# ## Self-assessment
# - Which task took the longest, and which rule would have helped?
# - Repeat every task you could not finish without looking at the solution, on a different day.
# - Move on when you can solve four out of five tasks unaided.

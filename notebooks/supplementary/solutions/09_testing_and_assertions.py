# # Testing and assertions
# **Ahmed Salama | Python Fundamentals & Applied Projects**
#
# Solution notebook. Try the student notebook first.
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
#
# **Expected output**
#
# ```text
# odd
# ```
#
# **Why.** With assertions enabled, the failed comparison constructs an exception carrying the supplied message.
#
# **Step by step**
# - Line 2 raises AssertionError: odd.
# - Line 3: e becomes AssertionError('odd').
# - Line 4 prints 'odd'.
#
# **Watch out.** Printing the word AssertionError. str(e) is only the message.

# %%
try:
    assert 3 % 2 == 0, 'odd'
except AssertionError as e:
    print(e)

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
#
# **Missing part:** `a==sorted(a)`
#
# **Why.** Compare against a new sorted list to avoid changing the evidence.
#
# **Step by step**
# - Line 1: a becomes [1, 2, 2].
# - Line 3 prints 'ordered'.
#
# **Watch out.** Calling a.sort(), which changes the list and returns None.

# %%
a=[1,2,2]
assert a==sorted(a)
print('ordered')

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
#
# **Line 2. Runtime error.** Python reports AssertionError: 
#
# **Why.** The assertion must describe the expected negative sign.
#
# **Step by step**
# - Python reports AssertionError: 
# - The cause is on line 2: 'assert left>0'.
# - Change it to 'assert left<0'.
# - Run the corrected program and compare it with the expected output 'over'.
#
# **Watch out.** Hiding the AssertionError with a broad try block instead of removing its cause.

# %%
left=-4
assert left<0
print('over')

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
#
# **Line 2.** Python reports AssertionError: 
#
# **Why.** An empty collection is false. The check must express emptiness.
#
# **Step by step**
# - Python reports AssertionError: 
# - The cause is on line 2: 'assert items'.
# - Change it to 'assert not items'.
# - Run the corrected program and compare it with the expected output 'empty'.
#
# **Watch out.** Hiding the AssertionError with a broad try block instead of removing its cause.

# %%
items=[]
assert not items
print('empty')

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
    depth = 0
    for c in s:
        depth += (c == '(') - (c == ')')
        if depth < 0:
            return False
    return depth == 0

# **Why it works.** Reject a closing bracket when no opener remains. A final zero alone would accept reversed pairs.
#
# **Steps for the first case**
# - Check the first case: balanced('(a())').
# - Call balanced() with s = '(a())'.
# - Line 2: depth becomes 0.
# - Line 3: c becomes '('.
# - Line 4: depth becomes 1.
# - Line 5: the condition is False.
# - Line 3: c becomes 'a'.
# - Line 5: the condition is False.
# - Line 3: c becomes '('.
# - Line 4: depth becomes 2.
# - The same pattern continues for 6 more steps.
# - balanced() returns True.
#
# **Watch out.** Comparing only the totals of the brackets, which accepts )(.

# %%
assert balanced('(a())') == True
assert balanced(')(') == False
assert balanced('(()') == False
assert balanced('') == True
print('All 4 tests passed')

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
    keys = [s.strip().lower() for s in a]
    return all(keys) and len(set(keys)) == len(keys)

# **Why it works.** Validate normalized values and compare distinct and original counts.
#
# **Steps for the first case**
# - Check the first case: valid([' A', 'a']).
# - Call valid() with a = [' A', 'a'].
# - Line 2: s becomes ' A'.
# - Line 2: s becomes 'a'.
# - valid() returns False.
#
# **Watch out.** Comparing the raw text, so that ' A' and 'a' look different.

# %%
assert valid([' A', 'a']) == False
assert valid([]) == True
assert valid(['x', ' ']) == False
assert valid(['ab']) == True
print('All 4 tests passed')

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
#
# **Line 1.** The program prints '101' and no error appears.
#
# **Why.** Base ten gives a different quantity. Specify base two.
#
# **Step by step**
# - The program prints '101' and no error appears.
# - The cause is on line 1: "print(int('101'))".
# - Change it to "print(int('101',2))".
# - Run the corrected program and compare it with the expected output '5'.
#
# **Watch out.** Changing the printed result instead of the instruction that produced the wrong value.

# %%
print(int('101',2))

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
    if not a or any((n < 0 or n > 100 for n in a)):
        return None
    return sum(a) / len(a)

# **Why it works.** Validate each grade before dividing by the count.
#
# **Steps for the first case**
# - Check the first case: mean_grade([90, 70]).
# - Call mean_grade() with a = [90, 70].
# - Line 2: n becomes 90.
# - Line 2: n becomes 70.
# - Line 2: the condition is False.
# - mean_grade() returns 80.0.
#
# **Watch out.** Dividing by zero for an empty list, or excluding the valid marks 0 and 100.

# %%
assert mean_grade([90, 70]) == 80.0
assert mean_grade([]) == None
assert mean_grade([101]) == None
assert mean_grade([0, 100]) == 50.0
assert mean_grade([-1]) == None
print('All 5 tests passed')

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

    def __init__(self, mark):
        self.valid = 0 <= mark <= 100

# **Why it works.** Both endpoints are valid. A strict comparison would reject full marks.
#
# **Steps for the first case**
# - Check the first case: Grade(0).valid.
# - Call __init__() with self = Grade(), mark = 0.
# - Line 4: self becomes Grade(valid=True).
#
# **Watch out.** Using < at either end, which rejects 0 or 100.

# %%
assert Grade(0).valid == True
assert Grade(100).valid == True
assert Grade(-1).valid == False
assert Grade(101).valid == False
print('All 4 tests passed')

# ## Quick checks
# - A function should accept marks from 0 to 100. Which four values test the boundaries? **-1, 0, 100 and 101.**

# ## Self-assessment
# - Which task took the longest, and which rule would have helped?
# - Repeat every task you could not finish without looking at the solution, on a different day.
# - Move on when you can solve four out of five tasks unaided.

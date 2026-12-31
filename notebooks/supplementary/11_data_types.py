# # Python data types
# **Ahmed Salama | Python Fundamentals & Applied Projects**
#
# Student notebook. Save a copy in Drive before you start.
#
# Files created here are temporary. Download anything you want to keep. Use invented data only.

# ## Learning objectives
# - Name the type of any value.
# - Convert safely between types.
# - Handle decimals, None and dates correctly.

# ## Python data types: the complete guide
#
# ### In a nutshell
#
# Every value in Python has a type. The type decides what the value can do. You can divide a number, but you cannot divide a name.
#
# ### Think of it like this
#
# Kitchen containers have different jobs. A bottle holds liquid, a box holds biscuits, and a labelled spice rack lets you find things by name. You choose the container to fit the contents. Python types work the same way.
#
# ### Ask Python for the type

# %%
for value in (7, 7.5, "7", True, None, [7], (7,), {7}, {"n": 7}):
    print(value, type(value).__name__)

# The number 7 and the text "7" look alike on the screen, but they are different types. This is behind many beginner mistakes.
#
# ### All the main types side by side
#
# | Type | Example | Used for | Has positions | Changeable | Counts as false |
# |---|---|---|---|---|---|
# | int | `7` | Whole numbers | no | no | `0` |
# | float | `7.5` | Decimal numbers | no | no | `0.0` |
# | bool | `True` | Yes or no | no | no | `False` |
# | str | `'pen'` | Text | yes | no | `''` |
# | list | `[1, 2]` | A list you can change | yes | yes | `[]` |
# | tuple | `(1, 2)` | A fixed group | yes | no | `()` |
# | set | `{1, 2}` | Unique values | no | yes | `set()` |
# | dict | `{'a': 1}` | Look up by name | no | yes | `{}` |
# | NoneType | `None` | No value | no | no | `None` |
# | bytes | `b'ab'` | Raw bytes | yes | no | `b''` |
#
# - Has positions means that you can ask for an item by its number, such as `x[0]`. A dictionary remembers the order in which you added things, but you look them up by name.
# - Changeable means that you can alter the value without making a new one.
#
# ### Try your own values
#
# Type any value and Python will describe it. Text needs quotation marks.
#
# The course website has an interactive version of this step.
#
# ### Moving between types

# %%
print(int("12") + 1)
print(float("2.5") * 2)
print("Room " + str(5))
print(list("abc"))
print(int(3.9))

# `int` cuts off the decimal part. It does not round.
#
# ### When a conversion fails
#
# This program stops with an error:
#
# ```python
# print(int("twelve"))
# ```
#
# `ValueError: invalid literal for int() with base 10: 'twelve'`
#
# Python will not guess. Convert text from a user inside a `try` block, as shown in the exceptions module.
#
# **Common mistake.** Forgetting that `input()` always gives text. If the user types 5 and then 6, adding the two answers gives "56".

# ## Decimals, true and false, and None
#
# ### In a nutshell
#
# Decimal numbers are stored as very close approximations. Every value counts as true or false. `None` means that there is no value.
#
# ### The famous surprise

# %%
print(0.1 + 0.2)
print(0.1 + 0.2 == 0.3)

# ### Think of it like this
#
# Try to write one third as a decimal: 0.3333. You have to stop somewhere, so the number on paper is slightly wrong. The computer has the same problem with 0.1, because it counts in twos and not in tens.
#
# ### Three ways to handle it

# %%
import math
from decimal import Decimal

print(round(0.1 + 0.2, 2) == 0.3)
print(math.isclose(0.1 + 0.2, 0.3))
print(Decimal("0.1") + Decimal("0.2"))

# - To show a result, round it or use an f-string such as `f"{total:.2f}"`.
# - To compare two decimals, use `math.isclose`.
# - For money, use `Decimal` and create it from text. The budget project does this.
#
# ### What counts as false

# %%
for value in (0, 0.0, "", [], {}, None, "0", [0], -1):
    print(repr(value), bool(value))

# Zero, empty things and `None` are false. Everything else is true, including the text "0" and a list that contains a zero.
#
# That is why `if names:` is a normal way to ask whether a list has anything in it.
#
# ### None is not zero
#
# A mark of 0 means that the student got nothing right. `None` means that there is no mark. Use `is None` to test for it.

# %%
mark = 0
print(mark is None)
print(not mark)

# **Common mistake.** Writing `if not mark:` to find missing marks. It also catches a real mark of 0.

# ## Dates and times
#
# ### In a nutshell
#
# Python has a type for dates, so it can count days, find weekdays and handle leap years for you.
#
# ### Think of it like this
#
# If somebody asks how many days are left until your exam, you look at a calendar. You do not subtract the numbers 28 and 3, because the months are different lengths. The `date` type is that calendar.

# %%
from datetime import date, timedelta

exam = date(2026, 6, 15)
today = date(2026, 5, 28)
print(exam - today)
print((exam - today).days)
print(today + timedelta(days=7))
print(exam.strftime("%A %d %B %Y"))

# Subtracting two dates gives a length of time. Its `days` part is an ordinary whole number.
#
# ### From text to a date and back

# %%
from datetime import date

day = date.fromisoformat("2026-02-28")
print(day.year, day.month, day.day)
print(day.isoformat())

# The form year-month-day is a good choice for files. It is clear in every country, and it sorts correctly even as text.
#
# ### Impossible dates are refused
#
# This program stops with an error:
#
# ```python
# from datetime import date
# print(date(2026, 2, 30))
# ```
#
# `ValueError: day is out of range for month`
#
# `date.today()` gives the current date. Its result changes every day, so do not use it in a test with a fixed answer.
#
# **Common mistake.** Storing dates as text such as "3/4/2026". It could be March or April, and Python cannot count days with it.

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

# ### D01. Name the types
# Foundational / 3 marks / about 5 minutes / Integers and floats
#
# Write exactly what this program prints.
#
# ```python
# for v in (7, 7.0, '7', True, None, [7]):
#     print(type(v).__name__)
# ```

# %%
# Write your prediction as comments first.
# Then paste the program below and compare.


# ### D02. A decimal surprise
# Foundational / 3 marks / about 5 minutes / Integers and floats
#
# Write exactly what this program prints.
#
# ```python
# print(0.1 + 0.2 == 0.3)
# print(round(0.1 + 0.2, 2) == 0.3)
# ```

# %%
# Write your prediction as comments first.
# Then paste the program below and compare.


# ### D03. True or false?
# Foundational / 3 marks / about 5 minutes / Booleans
#
# Write exactly what this program prints.
#
# ```python
# for v in (0, '0', '', [], [0], None):
#     print(bool(v), end=' ')
# ```

# %%
# Write your prediction as comments first.
# Then paste the program below and compare.


# ### D04. Moving between types
# Foundational / 3 marks / about 5 minutes / Type conversion
#
# Write exactly what this program prints.
#
# ```python
# print(int('12') + int(3.9), str(5) * 2, float('2'))
# ```

# %%
# Write your prediction as comments first.
# Then paste the program below and compare.


# ### D05. One day back
# Foundational / 3 marks / about 5 minutes / Integers and floats
#
# Write exactly what this program prints.
#
# ```python
# from datetime import date, timedelta
# d = date(2026, 3, 1) - timedelta(days=1)
# print(d)
# print(d.month)
# ```

# %%
# Write your prediction as comments first.
# Then paste the program below and compare.


# ### D06. Brackets decide
# Foundational / 3 marks / about 5 minutes / Sets
#
# Write exactly what this program prints.
#
# ```python
# print(type({}).__name__, type({1}).__name__, type(1).__name__, type((1,)).__name__)
# ```

# %%
# Write your prediction as comments first.
# Then paste the program below and compare.


# ### D07. Print the total of two prices given as text
# Foundational / 3 marks / about 5 minutes / Type conversion
#
# Correct the program. Goal: print the total of two prices given as text.
#
# ```python
# p = '2.5'
# q = '4'
# print(int(p) + int(q))
# ```
#
# Expected output:
#
# ```text
# 6.5
# ```

# %%
# Corrected program:


# ### D08. Say missing only when there is no mark
# Foundational / 3 marks / about 5 minutes / Booleans
#
# Correct the program. Goal: say missing only when there is no mark.
#
# ```python
# mark = 0
# if not mark:
#     print('missing')
# else:
#     print('mark', mark)
# ```
#
# Expected output:
#
# ```text
# mark 0
# ```

# %%
# Corrected program:


# ### D09. Say whether the total is 0.3
# Foundational / 3 marks / about 5 minutes / Integers and floats
#
# Correct the program. Goal: say whether the total is 0.3.
#
# ```python
# total = 0.1 + 0.2
# print(total == 0.3)
# ```
#
# Expected output:
#
# ```text
# True
# ```

# %%
# Corrected program:


# ### D10. Join a room number to a word
# Foundational / 3 marks / about 5 minutes / Type conversion
#
# Replace the blank so that the program does this: join a room number to a word.
#
# ```python
# n = 3
# print('Room ' + ____)
# ```
#
# Expected output:
#
# ```text
# Room 3
# ```

# %%
# Completed program:


# ### D11. Say what a piece of text contains
# Foundational / 3 marks / about 5 minutes / Type conversion
#
# Say what a piece of text contains. Return 'int' for a whole number, 'float' for another number, and 'text' for anything else.
#
# Signature: `kind_of(text)`
#
# Argument types in the tests: str. Return the result and do not print it.
#
# Sample results:
# - `kind_of('12')` returns `'int'`
# - `kind_of('3.5')` returns `'float'`

# %%
def kind_of(text):
    pass

# %%
check([
    ("kind_of('12')", 'int'),
    ("kind_of('3.5')", 'float'),
    ("kind_of('abc')", 'text'),
    ("kind_of('-4')", 'int'),
    ("kind_of('')", 'text'),
])

# ### D12. Return the number of days between two dates given as text in the form 2026-01-31
# Foundational / 3 marks / about 5 minutes / Integers and floats
#
# Return the number of days between two dates given as text in the form 2026-01-31. The order of the dates does not matter.
#
# Signature: `days_between(a, b)`
#
# Argument types in the tests: str, str. Return the result and do not print it.
#
# Sample results:
# - `days_between('2026-01-01', '2026-01-31')` returns `30`
# - `days_between('2026-03-01', '2026-02-28')` returns `1`

# %%
def days_between(a, b):
    pass

# %%
check([
    ("days_between('2026-01-01', '2026-01-31')", 30),
    ("days_between('2026-03-01', '2026-02-28')", 1),
    ("days_between('2028-03-01', '2028-02-28')", 2),
    ("days_between('2026-05-05', '2026-05-05')", 0),
])

# ## Quick checks
# - What is the difference between `(5)` and `(5,)`?
# - Is `"False"` true or false when used in an `if`?
# - Why does `date(2026, 3, 1) - date(2026, 2, 28)` give 1 day, while the same dates in 2028 give 2?

# ## Self-assessment
# - Which task took the longest, and which rule would have helped?
# - Repeat every task you could not finish without looking at the solution, on a different day.
# - Move on when you can solve four out of five tasks unaided.

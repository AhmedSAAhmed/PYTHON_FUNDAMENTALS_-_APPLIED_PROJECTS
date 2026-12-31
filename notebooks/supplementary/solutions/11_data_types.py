# # Python data types
# **Ahmed Salama | Python Fundamentals & Applied Projects**
#
# Solution notebook. Try the student notebook first.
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
#
# **Expected output**
#
# ```text
# int
# float
# str
# bool
# NoneType
# list
# ```
#
# **Why.** Quotation marks make text, a decimal point makes a float, and None has a type of its own.
#
# **Step by step**
# - Line 1: v becomes 7.
# - Line 2 prints 'int'.
# - Line 1: v becomes 7.0.
# - Line 2 prints 'float'.
# - Line 1: v becomes '7'.
# - Line 2 prints 'str'.
# - Line 1: v becomes True.
# - Line 2 prints 'bool'.
# - Line 1: v becomes None.
# - Line 2 prints 'NoneType'.
# - Line 1: v becomes [7].
# - Line 2 prints 'list'.
#
# **Watch out.** Calling 7.0 an int because its value is whole.

# %%
for v in (7, 7.0, '7', True, None, [7]):
    print(type(v).__name__)

# ### D02. A decimal surprise
# Foundational / 3 marks / about 5 minutes / Integers and floats
#
# Write exactly what this program prints.
#
# ```python
# print(0.1 + 0.2 == 0.3)
# print(round(0.1 + 0.2, 2) == 0.3)
# ```
#
# **Expected output**
#
# ```text
# False
# True
# ```
#
# **Why.** The stored sum is very slightly more than 0.3. Rounding removes the tiny difference.
#
# **Step by step**
# - Line 1 prints 'False'.
# - Line 2 prints 'True'.
#
# **Watch out.** Expecting True on the first line, as on paper.

# %%
print(0.1 + 0.2 == 0.3)
print(round(0.1 + 0.2, 2) == 0.3)

# ### D03. True or false?
# Foundational / 3 marks / about 5 minutes / Booleans
#
# Write exactly what this program prints.
#
# ```python
# for v in (0, '0', '', [], [0], None):
#     print(bool(v), end=' ')
# ```
#
# **Expected output**
#
# ```text
# False True False False True False 
# ```
#
# **Why.** Zero, empty values and None are false. The text '0' and the list [0] both contain something.
#
# **Step by step**
# - Line 1: v becomes 0.
# - Line 2 prints 'False '.
# - Line 1: v becomes '0'.
# - Line 2 prints 'True '.
# - Line 1: v becomes ''.
# - Line 2 prints 'False '.
# - Line 1: v becomes [].
# - Line 2 prints 'False '.
# - Line 1: v becomes [0].
# - Line 2 prints 'True '.
# - Line 1: v becomes None.
# - Line 2 prints 'False '.
#
# **Watch out.** Treating the text '0' as false.

# %%
for v in (0, '0', '', [], [0], None):
    print(bool(v), end=' ')

# ### D04. Moving between types
# Foundational / 3 marks / about 5 minutes / Type conversion
#
# Write exactly what this program prints.
#
# ```python
# print(int('12') + int(3.9), str(5) * 2, float('2'))
# ```
#
# **Expected output**
#
# ```text
# 15 55 2.0
# ```
#
# **Why.** int cuts 3.9 to 3. Repeating the text 5 gives 55. A float always shows a decimal part.
#
# **Step by step**
# - Line 1 prints '15 55 2.0'.
#
# **Watch out.** Rounding 3.9 to 4, or giving 10 for the second value.

# %%
print(int('12') + int(3.9), str(5) * 2, float('2'))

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
#
# **Expected output**
#
# ```text
# 2026-02-28
# 2
# ```
#
# **Why.** 2026 is not a leap year, so the day before 1 March is 28 February.
#
# **Step by step**
# - Line 2: d becomes datetime.date(2026, 2, 28).
# - Line 3 prints '2026-02-28'.
# - Line 4 prints '2'.
#
# **Watch out.** Answering 2026-02-29 or keeping month 3.

# %%
from datetime import date, timedelta
d = date(2026, 3, 1) - timedelta(days=1)
print(d)
print(d.month)

# ### D06. Brackets decide
# Foundational / 3 marks / about 5 minutes / Sets
#
# Write exactly what this program prints.
#
# ```python
# print(type({}).__name__, type({1}).__name__, type(1).__name__, type((1,)).__name__)
# ```
#
# **Expected output**
#
# ```text
# dict set int tuple
# ```
#
# **Why.** Empty braces make a dictionary. Braces with a value make a set. Only the comma makes a tuple.
#
# **Step by step**
# - Line 1 prints 'dict set int tuple'.
#
# **Watch out.** Calling {} a set and (1) a tuple.

# %%
print(type({}).__name__, type({1}).__name__, type(1).__name__, type((1,)).__name__)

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
#
# **Line 3.** Python reports ValueError: invalid literal for int() with base 10: '2.5'
#
# **Why.** int cannot read a decimal point in text. float reads both values.
#
# **Step by step**
# - Python reports ValueError: invalid literal for int() with base 10: '2.5'
# - The cause is on line 3: 'print(int(p) + int(q))'.
# - Change it to 'print(float(p) + float(q))'.
# - Run the corrected program and compare it with the expected output '6.5'.
#
# **Watch out.** Joining the texts, which gives 2.54.

# %%
p = '2.5'
q = '4'
print(float(p) + float(q))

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
#
# **Line 2.** The program prints 'missing' and no error appears.
#
# **Why.** A mark of 0 is false, but it is a real mark. Only None means that nothing was recorded.
#
# **Step by step**
# - The program prints 'missing' and no error appears.
# - The cause is on line 2: 'if not mark:'.
# - Change it to 'if mark is None:'.
# - Run the corrected program and compare it with the expected output 'mark 0'.
#
# **Watch out.** Comparing with an empty string, which hides the real question.

# %%
mark = 0
if mark is None:
    print('missing')
else:
    print('mark', mark)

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
#
# **Line 2.** The program prints 'False' and no error appears.
#
# **Why.** Two decimals are close enough when their difference is tiny. math.isclose does the same job.
#
# **Step by step**
# - The program prints 'False' and no error appears.
# - The cause is on line 2: 'print(total == 0.3)'.
# - Change it to 'print(abs(total - 0.3) < 0.000001)'.
# - Run the corrected program and compare it with the expected output 'True'.
#
# **Watch out.** Rounding only one of the two sides without thinking about how many places matter.

# %%
total = 0.1 + 0.2
print(abs(total - 0.3) < 0.000001)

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
#
# **Missing part:** `str(n)`
#
# **Why.** The + sign joins text to text, so the number must become text first.
#
# **Step by step**
# - Line 1: n becomes 3.
# - Line 2 prints 'Room 3'.
#
# **Watch out.** Using int, which leaves the types different.

# %%
n = 3
print('Room ' + str(n))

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
    for kind in (int, float):
        try:
            kind(text)
            return kind.__name__
        except ValueError:
            pass
    return 'text'

# **Why it works.** Try the stricter conversion first. Every whole number would also pass the float test.
#
# **Steps for the first case**
# - Check the first case: kind_of('12').
# - Call kind_of() with text = '12'.
# - kind_of() returns 'int'.
#
# **Watch out.** Using isdigit, which refuses -4.

# %%
assert kind_of('12') == 'int'
assert kind_of('3.5') == 'float'
assert kind_of('abc') == 'text'
assert kind_of('-4') == 'int'
assert kind_of('') == 'text'
print('All 5 tests passed')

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
    from datetime import date
    return abs((date.fromisoformat(b) - date.fromisoformat(a)).days)

# **Why it works.** Convert both texts to dates and subtract. abs removes the minus sign when the dates are the other way round.
#
# **Steps for the first case**
# - Check the first case: days_between('2026-01-01', '2026-01-31').
# - Call days_between() with a = '2026-01-01', b = '2026-01-31'.
# - days_between() returns 30.
#
# **Watch out.** Subtracting the day numbers, which fails when the months differ.

# %%
assert days_between('2026-01-01', '2026-01-31') == 30
assert days_between('2026-03-01', '2026-02-28') == 1
assert days_between('2028-03-01', '2028-02-28') == 2
assert days_between('2026-05-05', '2026-05-05') == 0
print('All 4 tests passed')

# ## Quick checks
# - What is the difference between `(5)` and `(5,)`? **`(5)` is the number 5 with brackets around it. The comma in `(5,)` makes a tuple with one member.**
# - Is `"False"` true or false when used in an `if`? **True. It is text that is not empty. Python does not read its meaning.**
# - Why does `date(2026, 3, 1) - date(2026, 2, 28)` give 1 day, while the same dates in 2028 give 2? **2028 is a leap year, so there is a 29 February in between.**

# ## Self-assessment
# - Which task took the longest, and which rule would have helped?
# - Repeat every task you could not finish without looking at the solution, on a different day.
# - Move on when you can solve four out of five tasks unaided.

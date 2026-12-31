# # Object-oriented practice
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

# ### O01. Build Point with x and y and return their Manhattan distance from the origin
# Challenging / 8 marks / about 16 minutes / Classes and objects
#
# Build Point with x and y and return their Manhattan distance from the origin.
#
# Signature: `Point(x,y).distance()`
#
# Argument types in the tests: int, int. Return the result and do not print it.
#
# Sample results:
# - `Point(3, -2).distance()` returns `5`
# - `Point(0, 0).distance()` returns `0`

# %%
class Point:
    pass

# %%
check([
    ('Point(3, -2).distance()', 5),
    ('Point(0, 0).distance()', 0),
    ('Point(-1, -5).distance()', 6),
])

# ### O02. Create Product with an uppercase trimmed code attribute
# Intermediate / 5 marks / about 10 minutes / Constructors
#
# Create Product with an uppercase trimmed code attribute.
#
# Signature: `Product(code).code`
#
# Argument types in the tests: str. Return the result and do not print it.
#
# Sample results:
# - `Product(' p1 ').code` returns `'P1'`
# - `Product('a').code` returns `'A'`

# %%
class Product:
    pass

# %%
check([
    ("Product(' p1 ').code", 'P1'),
    ("Product('a').code", 'A'),
    ("Product('').code", ''),
])

# ### O03. Implement a counter whose bump method adds one and returns the updated total
# Intermediate / 5 marks / about 10 minutes / Self
#
# Implement a counter whose bump method adds one and returns the updated total.
#
# Signature: `Counter(n).bump()`
#
# Argument types in the tests: int. Return the result and do not print it.
#
# Sample results:
# - `Counter(3).bump()` returns `4`
# - `Counter(0).bump()` returns `1`

# %%
class Counter:
    pass

# %%
check([
    ('Counter(3).bump()', 4),
    ('Counter(0).bump()', 1),
    ('Counter(-2).bump()', -1),
])

# ### O04. Build a window reporting area after normalizing negative dimensions to zero
# Challenging / 8 marks / about 16 minutes / Attributes and methods
#
# Build a window reporting area after normalizing negative dimensions to zero.
#
# Signature: `Window(w,h).area()`
#
# Argument types in the tests: int, int. Return the result and do not print it.
#
# Sample results:
# - `Window(2, 4).area()` returns `8`
# - `Window(0, 1).area()` returns `0`

# %%
class Window:
    pass

# %%
check([
    ('Window(2, 4).area()', 8),
    ('Window(0, 1).area()', 0),
    ('Window(-2, -2).area()', 0),
])

# ### O05. Create a Basket that copies the input list and returns its total
# Intermediate / 5 marks / about 10 minutes / Classes and objects
#
# Create a Basket that copies the input list and returns its total.
#
# Signature: `Basket(values).total()`
#
# Argument types in the tests: list. Return the result and do not print it.
#
# Sample results:
# - `Basket([1, 3]).total()` returns `4`
# - `Basket([]).total()` returns `0`

# %%
class Basket:
    pass

# %%
check([
    ('Basket([1, 3]).total()', 4),
    ('Basket([]).total()', 0),
    ('Basket([-2, 1]).total()', -1),
])

# ### O06. Give Label a text method returning code and count separated by a slash
# Challenging / 8 marks / about 16 minutes / Attributes and methods
#
# Give Label a text method returning code and count separated by a slash.
#
# Signature: `Label(code,n).text()`
#
# Argument types in the tests: str, int. Return the result and do not print it.
#
# Sample results:
# - `Label('B', 2).text()` returns `'B/2'`
# - `Label('A', 0).text()` returns `'A/0'`

# %%
class Label:
    pass

# %%
check([
    ("Label('B', 2).text()", 'B/2'),
    ("Label('A', 0).text()", 'A/0'),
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

# ### O08. Design Clock so advance returns the hour after adding one modulo 24
# Challenging / 8 marks / about 16 minutes / Self
#
# Design Clock so advance returns the hour after adding one modulo 24.
#
# Signature: `Clock(hour).advance()`
#
# Argument types in the tests: int. Return the result and do not print it.
#
# Sample results:
# - `Clock(23).advance()` returns `0`
# - `Clock(0).advance()` returns `1`

# %%
class Clock:
    pass

# %%
check([
    ('Clock(23).advance()', 0),
    ('Clock(0).advance()', 1),
    ('Clock(8).advance()', 9),
])

# ### O09. Model a Team containing names and return the sorted unique members
# Intermediate / 5 marks / about 10 minutes / Classes and objects
#
# Model a Team containing names and return the sorted unique members.
#
# Signature: `Team(names).roster()`
#
# Argument types in the tests: list. Return the result and do not print it.
#
# Sample results:
# - `Team(['B', 'A', 'A']).roster()` returns `['A', 'B']`
# - `Team([]).roster()` returns `[]`

# %%
class Team:
    pass

# %%
check([
    ("Team(['B', 'A', 'A']).roster()", ['A', 'B']),
    ('Team([]).roster()', []),
])

# ### O10. Create Account that reports the funds available above a reserve with minimum zero
# Challenging / 8 marks / about 16 minutes / Attributes and methods
#
# Create Account that reports the funds available above a reserve with minimum zero.
#
# Signature: `Account(balance,reserve).available()`
#
# Argument types in the tests: int, int. Return the result and do not print it.
#
# Sample results:
# - `Account(50, 10).available()` returns `40`
# - `Account(4, 5).available()` returns `0`

# %%
class Account:
    pass

# %%
check([
    ('Account(50, 10).available()', 40),
    ('Account(4, 5).available()', 0),
    ('Account(3, 3).available()', 0),
])

# ## Self-assessment
# - Which task took the longest, and which rule would have helped?
# - Repeat every task you could not finish without looking at the solution, on a different day.
# - Move on when you can solve four out of five tasks unaided.

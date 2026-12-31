# # Object-oriented practice
# **Ahmed Salama | Python Fundamentals & Applied Projects**
#
# Solution notebook. Try the student notebook first.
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

    def __init__(self, x, y):
        self.x = x
        self.y = y

    def distance(self):
        return abs(self.x) + abs(self.y)

# **Why it works.** Store both coordinates on the new object and add magnitudes to avoid cancellation.
#
# **Steps for the first case**
# - Check the first case: Point(3, -2).distance().
# - Call __init__() with self = Point(), x = 3, y = -2.
# - Line 4: self becomes Point(x=3).
# - Line 5: self becomes Point(x=3, y=-2).
# - Call distance() with self = Point(x=3, y=-2).
# - distance() returns 5.
#
# **Watch out.** Adding x and y without abs, so that opposite signs cancel out.

# %%
assert Point(3, -2).distance() == 5
assert Point(0, 0).distance() == 0
assert Point(-1, -5).distance() == 6
print('All 3 tests passed')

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

    def __init__(self, code):
        self.code = code.strip().upper()

# **Why it works.** Normalize once at construction. Store the result on the instance.
#
# **Steps for the first case**
# - Check the first case: Product(' p1 ').code.
# - Call __init__() with self = Product(), code = ' p1 '.
# - Line 4: self becomes Product(code='P1').
#
# **Watch out.** Cleaning a local variable but storing the original code.

# %%
assert Product(' p1 ').code == 'P1'
assert Product('a').code == 'A'
assert Product('').code == ''
print('All 3 tests passed')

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

    def __init__(self, n):
        self.n = n

    def bump(self):
        self.n += 1
        return self.n

# **Why it works.** Update self.n before returning so successive calls advance the same instance.
#
# **Steps for the first case**
# - Check the first case: Counter(3).bump().
# - Call __init__() with self = Counter(), n = 3.
# - Line 4: self becomes Counter(n=3).
# - Call bump() with self = Counter(n=3).
# - Line 7: self becomes Counter(n=4).
# - bump() returns 4.
#
# **Watch out.** Returning before increasing the counter, or changing a local n.

# %%
assert Counter(3).bump() == 4
assert Counter(0).bump() == 1
assert Counter(-2).bump() == -1
print('All 3 tests passed')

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

    def __init__(self, w, h):
        self.w = max(w, 0)
        self.h = max(h, 0)

    def area(self):
        return self.w * self.h

# **Why it works.** Clamp dimensions independently before multiplying.
#
# **Steps for the first case**
# - Check the first case: Window(2, 4).area().
# - Call __init__() with self = Window(), w = 2, h = 4.
# - Line 4: self becomes Window(w=2).
# - Line 5: self becomes Window(w=2, h=4).
# - Call area() with self = Window(w=2, h=4).
# - area() returns 8.
#
# **Watch out.** Limiting the product instead of each side, which makes -2 by -2 equal 4.

# %%
assert Window(2, 4).area() == 8
assert Window(0, 1).area() == 0
assert Window(-2, -2).area() == 0
print('All 3 tests passed')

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

    def __init__(self, values):
        self.values = list(values)

    def total(self):
        return sum(self.values)

# **Why it works.** An outer copy prevents later appends by the caller from altering the basket.
#
# **Steps for the first case**
# - Check the first case: Basket([1, 3]).total().
# - Call __init__() with self = Basket(), values = [1, 3].
# - Line 4: self becomes Basket(values=[1, 3]).
# - Call total() with self = Basket(values=[1, 3]).
# - total() returns 4.
#
# **Watch out.** Storing the caller's list itself, so later changes appear in the basket.

# %%
assert Basket([1, 3]).total() == 4
assert Basket([]).total() == 0
assert Basket([-2, 1]).total() == -1
print('All 3 tests passed')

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

    def __init__(self, code, n):
        self.code = code
        self.n = n

    def text(self):
        return f'{self.code}/{self.n}'

# **Why it works.** Format both attributes without printing from the method.
#
# **Steps for the first case**
# - Check the first case: Label('B', 2).text().
# - Call __init__() with self = Label(), code = 'B', n = 2.
# - Line 4: self becomes Label(code='B').
# - Line 5: self becomes Label(code='B', n=2).
# - Call text() with self = Label(code='B', n=2).
# - text() returns 'B/2'.
#
# **Watch out.** Printing inside the method and returning None.

# %%
assert Label('B', 2).text() == 'B/2'
assert Label('A', 0).text() == 'A/0'
print('All 2 tests passed')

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

    def __init__(self, hour):
        self.hour = hour

    def advance(self):
        self.hour = (self.hour + 1) % 24
        return self.hour

# **Why it works.** Wrap after incrementing so midnight becomes zero.
#
# **Steps for the first case**
# - Check the first case: Clock(23).advance().
# - Call __init__() with self = Clock(), hour = 23.
# - Line 4: self becomes Clock(hour=23).
# - Call advance() with self = Clock(hour=23).
# - Line 7: self becomes Clock(hour=0).
# - advance() returns 0.
#
# **Watch out.** Writing > 24 in the wrap test, which lets the clock show 24.

# %%
assert Clock(23).advance() == 0
assert Clock(0).advance() == 1
assert Clock(8).advance() == 9
print('All 3 tests passed')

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

    def __init__(self, names):
        self.members = set(names)

    def roster(self):
        return sorted(self.members)

# **Why it works.** Composition lets a set maintain membership and sorting handles presentation.
#
# **Steps for the first case**
# - Check the first case: Team(['B', 'A', 'A']).roster().
# - Call __init__() with self = Team(), names = ['B', 'A', 'A'].
# - Line 4: self becomes Team(members={'A', 'B'}).
# - Call roster() with self = Team(members={'A', 'B'}).
# - roster() returns ['A', 'B'].
#
# **Watch out.** Returning the set, which has no guaranteed order.

# %%
assert Team(['B', 'A', 'A']).roster() == ['A', 'B']
assert Team([]).roster() == []
print('All 2 tests passed')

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

    def __init__(self, balance, reserve):
        self.balance = balance
        self.reserve = reserve

    def available(self):
        return max(0, self.balance - self.reserve)

# **Why it works.** The reserve is unavailable. Clamp a shortfall to zero after subtraction.
#
# **Steps for the first case**
# - Check the first case: Account(50, 10).available().
# - Call __init__() with self = Account(), balance = 50, reserve = 10.
# - Line 4: self becomes Account(balance=50).
# - Line 5: self becomes Account(balance=50, reserve=10).
# - Call available() with self = Account(balance=50, reserve=10).
# - available() returns 40.
#
# **Watch out.** Returning a negative number when the balance is below the reserve.

# %%
assert Account(50, 10).available() == 40
assert Account(4, 5).available() == 0
assert Account(3, 3).available() == 0
print('All 3 tests passed')

# ## Self-assessment
# - Which task took the longest, and which rule would have helped?
# - Repeat every task you could not finish without looking at the solution, on a different day.
# - Move on when you can solve four out of five tasks unaided.

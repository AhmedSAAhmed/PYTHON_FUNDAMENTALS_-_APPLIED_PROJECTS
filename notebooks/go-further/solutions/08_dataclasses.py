# # Dataclasses and friendlier objects
# **Ahmed Salama | Python Fundamentals & Applied Projects**
#
# Solution notebook. Try the student notebook first.
#
# Files created here are temporary. Download anything you want to keep. Use invented data only.

# ## Learning objectives
# - Explain the idea in one sentence.
# - Use it in a small program.
# - Know when a simpler tool is enough.

# ## Dataclasses and friendlier objects
#
# ### In a nutshell
#
# Most small classes just hold a few values. `@dataclass` writes the boring parts for you.
#
# ### Think of it like this
#
# You can draw a registration form by hand each time, or you can list the fields and have the form printed. The result is the same.
#
# ### By hand

# %%
class Item:
    def __init__(self, name, price):
        self.name = name
        self.price = price

print(Item("pen", 2) == Item("pen", 2))

# Two pens with the same details are not equal, because Python compares the objects and not their contents.
#
# ### With a dataclass

# %%
from dataclasses import dataclass

@dataclass
class Item:
    name: str
    price: float
    count: int = 1

    def total(self):
        return self.price * self.count

pen = Item("pen", 2, 5)
print(pen)
print(pen == Item("pen", 2, 5))
print(pen.total())

# You listed the fields once. Python supplied the constructor, a readable display and a sensible comparison.
#
# ### What it wrote for you
#
# You can write these yourself in any class:

# %%
class Coin:
    def __init__(self, value):
        self.value = value

    def __repr__(self):
        return f"Coin({self.value})"

    def __eq__(self, other):
        return isinstance(other, Coin) and self.value == other.value

print([Coin(1), Coin(5)], Coin(1) == Coin(1))

# `__repr__` decides how the object is shown. `__eq__` decides what equal means.
#
# ### A value that is worked out: property

# %%
class Room:
    def __init__(self, width, length):
        self.width = width
        self.length = length

    @property
    def area(self):
        return self.width * self.length

r = Room(4, 5)
r.width = 6
print(r.area)

# You read `r.area` without brackets, like a stored value. It is calculated each time, so it is never out of date.
#
# **Common mistake.** Writing `items: list = []` in a dataclass. Python refuses it, because all objects would share one list. Use `field(default_factory=list)`.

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

# ### G22. What did it write for me?
# Intermediate / 4 marks / about 8 minutes / Constructors
#
# Write exactly what this program prints.
#
# ```python
# from dataclasses import dataclass
#
# @dataclass
# class Item:
#     name: str
#     count: int = 1
# a = Item('pen')
# print(a)
# print(a == Item('pen', 1), a is Item('pen', 1))
# ```
#
# **Expected output**
#
# ```text
# Item(name='pen', count=1)
# True False
# ```
#
# **Why.** The dataclass supplies the display and compares the fields. The two items are equal, but they are separate objects.
#
# **Step by step**
# - Line 6: count becomes 1.
# - Line 7: a becomes Item(name='pen', count=1).
# - Line 8 prints "Item(name='pen', count=1)".
# - Line 9 prints 'True False'.
#
# **Watch out.** Expecting False for ==, as in an ordinary class.

# %%
from dataclasses import dataclass

@dataclass
class Item:
    name: str
    count: int = 1
a = Item('pen')
print(a)
print(a == Item('pen', 1), a is Item('pen', 1))

# ### G23. Write a class Room, created with a width and a length
# Foundational / 3 marks / about 5 minutes / Constructors
#
# Write a class Room, created with a width and a length. Its area must be a property, so it is read without brackets.
#
# Signature: `Room(width, length).area`
#
# Argument types in the tests: float, int or int, int. Return the result and do not print it.
#
# Sample results:
# - `Room(4, 5).area` returns `20`
# - `Room(0, 3).area` returns `0`

# %%
class Room:

    def __init__(self, width, length):
        self.width = width
        self.length = length

    @property
    def area(self):
        return self.width * self.length

# **Why it works.** The property is calculated each time it is read, so it stays correct when a side changes.
#
# **Steps for the first case**
# - Check the first case: Room(4, 5).area.
# - Line 8: area becomes property object.
# - Call __init__() with self = Room(), width = 4, length = 5.
# - Line 4: self becomes Room(width=4).
# - Line 5: self becomes Room(width=4, length=5).
# - Call area() with self = Room(width=4, length=5).
# - area() returns 20.
#
# **Watch out.** Storing the area in __init__, where it becomes out of date.

# %%
assert Room(4, 5).area == 20
assert Room(0, 3).area == 0
assert Room(2.5, 2).area == 5.0
print('All 3 tests passed')

# ### G24. A friendlier display
# Foundational / 3 marks / about 5 minutes / Attributes and methods
#
# Write exactly what this program prints.
#
# ```python
# class Coin:
#     def __init__(self, value):
#         self.value = value
#     def __repr__(self):
#         return f'Coin({self.value})'
# print([Coin(1), Coin(5)])
# ```
#
# **Expected output**
#
# ```text
# [Coin(1), Coin(5)]
# ```
#
# **Why.** A list shows each member with __repr__. Without it, you would see long memory addresses.
#
# **Step by step**
# - Call __init__() with self = Coin(), value = 1.
# - Line 3: self becomes Coin(value=1).
# - Call __init__() with self = Coin(), value = 5.
# - Line 3: self becomes Coin(value=5).
# - Call __repr__() with self = Coin(value=1).
# - __repr__() returns 'Coin(1)'.
# - Call __repr__() with self = Coin(value=5).
# - __repr__() returns 'Coin(5)'.
#
# **Watch out.** Expecting the values 1 and 5 without the word Coin.

# %%
class Coin:
    def __init__(self, value):
        self.value = value
    def __repr__(self):
        return f'Coin({self.value})'
print([Coin(1), Coin(5)])

# ## Quick checks
# - When is a normal class better than a dataclass? **When the object is mostly about behaviour, or when creating it needs real work.**

# ## Self-assessment
# - Which task took the longest, and which rule would have helped?
# - Repeat every task you could not finish without looking at the solution, on a different day.
# - Move on when you can solve four out of five tasks unaided.

# # Structured university-style questions
# **Ahmed Salama | Python Fundamentals & Applied Projects**
#
# Student notebook. Save a copy in Drive before you start.
#
# Files created here are temporary. Download anything you want to keep. Use invented data only.

# ## Learning objectives
# - Answer several parts about one program or situation.
# - Explain your reasoning in writing as well as in code.
# - Recognise what separates a Pass, Merit and Distinction answer.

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

# ## U01. Types, values and errors
# 10 marks / about 12 minutes / Type conversion
#
# A student writes these expressions in a Python session. `items = [4, "4", 4.0]` has already run.
#
# ### U01 (a) Pass, 4 marks
#
# Write the type name of each expression on its own line, in this order: `items[0] / 2`, `items[1] * 2`, `items[0] == items[2]`, `items[1:]`. Use names such as int, float, str, bool and list.

# %%
# Your answer:


# ### U01 (b) Merit, 3 marks
#
# Each of these is evaluated separately: `items[0] + items[1]`, `int("4.0")`, `items[3]`. Write the name of the exception each one raises, one on each line.

# %%
# Your answer:


# ### U01 (c) Distinction, 3 marks
#
# Explain why `items.count(4)` returns 2 and not 3.

# %%
# Your answer:


# ## U02. Following calls through a program
# 13 marks / about 15 minutes / Return values
#
# The program below is run once.
#
# ```python
# def fee(weight):
#     print("fee", weight)
#     if weight > 5:
#         return 12
#     return 7
#
# def discount(total, member):
#     print("discount", total, member)
#     if member:
#         total = total - 5
#     return total
#
# def quote(weights, member=False):
#     print("quote", len(weights))
#     total = 0
#     for w in weights:
#         total += fee(w)
#     if total > 15:
#         total = discount(total, member)
#     return total
#
# def main():
#     first = quote([3, 8], True)
#     second = quote([4])
#     print("result", first, second)
#
# main()
# ```
#
# ### U02 (a) Pass, 7 marks
#
# Write everything the program prints, in order.

# %%
# Your answer:


# ### U02 (b) Merit, 2 marks
#
# The line `total = total - 5` changes a variable called total. Does it change the total in quote? Explain.

# %%
# Your answer:


# ### U02 (c) Distinction, 4 marks
#
# Write `cheapest(options)`. It receives a list of lists of weights and returns the position of the list with the lowest total fee, using the same fee rule. Return the first position if there is a tie, and None if there are no options.

# %%
def cheapest(options):
    pass

# %%
check([
    ('cheapest([[8], [3], [1]])', 1),
    ('cheapest([[3, 3], [8]])', 1),
    ('cheapest([])', None),
    ('cheapest([[6], [5, 5]])', 0),
    ('cheapest([[1]])', 0),
])

# ## U03. References, copies and mutation
# 12 marks / about 15 minutes / Mutability and immutability
#
# Four names are created with this code.
#
# ```python
# inner = ["x"]
# a = [1, inner, 2]
# b = a
# c = a[:]
# ```
#
# ### U03 (a) Merit, 5 marks
#
# The statements below then run in order. After all of them, write the values of a, b and c, each on its own line: `a.pop()`, `b[0] = 9`, `c.append(5)`, `inner.append("y")`, `a = [0]`.

# %%
# Your answer:


# ### U03 (b) Pass, 2 marks
#
# Immediately after the four names are created, what do `a is b` and `a is c` give? Write one value on each line.

# %%
# Your answer:


# ### U03 (c) Distinction, 5 marks
#
# Write `independent(grid)`. It receives a list of lists of numbers and returns a copy in which changing any row does not affect the original. Do not import anything.
#
# The next cell contains supporting code for the tests. Run it before your answer.

# %%
def changed(grid):
    copy = independent(grid)
    if copy != grid:
        return "not a copy"
    copy.append(["new"])
    if grid:
        copy[0].append("extra")
    return grid

# %%
def independent(grid):
    pass

# %%
check([
    ('independent([[1, 2], [3]])', [[1, 2], [3]]),
    ('changed([[1, 2], [3]])', [[1, 2], [3]]),
    ('changed([[]])', [[]]),
    ('changed([])', []),
])

# ## U04. Classes and inheritance
# 15 marks / about 18 minutes / Attributes and methods
#
# Read the program before you answer.
#
# ```python
# class Vehicle:
#     count = 0
#
#     def __init__(self, name, fuel):
#         self.name = name
#         self.fuel = fuel
#         Vehicle.count += 1
#
#     def cost(self):
#         return 2
#
#     def drive(self, km):
#         used = km * self.cost()
#         if used > self.fuel:
#             return self.name + " stops"
#         self.fuel -= used
#         return self.name + " " + str(self.fuel)
#
# class Truck(Vehicle):
#     def __init__(self, name, fuel, load):
#         super().__init__(name, fuel)
#         self.load = load
#
#     def cost(self):
#         return 3 + self.load
#
# v = Vehicle("van", 30)
# t = Truck("lorry", 30, 1)
# print(v.drive(10))
# print(t.drive(5))
# print(t.drive(5))
# print(Vehicle.count, t.fuel)
# ```
#
# ### U04 (a) Merit, 6 marks
#
# Write the output of the program.

# %%
# Your answer:


# ### U04 (b) Pass, 4 marks
#
# Name one example of each from the program: a class attribute, an instance attribute, an inherited method and an overridden method.

# %%
# Your answer:


# ### U04 (c) Distinction, 5 marks
#
# Add a class `Taxi` that inherits from Vehicle. It is created with a name, fuel and price per km. Its method `trip(km)` drives the distance and returns the fare, or 0 if the taxi cannot complete the trip. Reuse the inherited code. The Vehicle class is supplied to the tests, so write only Taxi.
#
# The next cell contains supporting code for the tests. Run it before your answer.

# %%
class Vehicle:
    count = 0

    def __init__(self, name, fuel):
        self.name = name
        self.fuel = fuel
        Vehicle.count += 1

    def cost(self):
        return 2

    def drive(self, km):
        used = km * self.cost()
        if used > self.fuel:
            return self.name + " stops"
        self.fuel -= used
        return self.name + " " + str(self.fuel)

def day(fuel, price, trips):
    already = Vehicle.count
    taxi = Taxi("T1", fuel, price)
    fares = [taxi.trip(km) for km in trips]
    return fares, taxi.fuel, Vehicle.count - already, isinstance(taxi, Vehicle)

# %%
class Taxi(Vehicle):
    pass

# %%
check([
    ('day(20, 3, [5, 4])', ([15, 12], 2, 1, True)),
    ('day(20, 3, [5, 6, 1])', ([15, 0, 3], 8, 1, True)),
    ('day(0, 4, [2])', ([0], 0, 1, True)),
])

# ## U05. Completing a timetable program
# 13 marks / about 15 minutes / Nested loops
#
# A program should print a bus timetable. Buses leave every 20 minutes from 6:00 up to, but not including, a closing hour. Times are written as hours and two-digit minutes, such as 6:00 and 6:20.
#
# ### U05 (a) Pass, 6 marks
#
# Fill the four blanks marked `____` so that `timetable(close)` returns the list of times.
#
# ```python
# def timetable(close):
#     times = []
#     for hour in range(____, ____):
#         for minute in range(0, 60, ____):
#             times.append(f"{hour}:{minute:____}")
#     return times
# ```

# %%
# Write the completed function here.


# %%
check([
    ('timetable(7)', ['6:00', '6:20', '6:40']),
    ('timetable(8)', ['6:00', '6:20', '6:40', '7:00', '7:20', '7:40']),
    ('timetable(6)', []),
])

# ### U05 (b) Merit, 2 marks
#
# How many times does the body of the inner loop run for `timetable(22)`? Show your working.

# %%
# Your answer:


# ### U05 (c) Distinction, 5 marks
#
# Write `next_bus(hour, minute, close)`. It returns the time of the first bus at or after the given time, in the same format, or None if there are no more buses that day. Times before 6:00 give the first bus.

# %%
def next_bus(hour, minute, close):
    pass

# %%
check([
    ('next_bus(7, 5, 22)', '7:20'),
    ('next_bus(7, 20, 22)', '7:20'),
    ('next_bus(7, 41, 22)', '8:00'),
    ('next_bus(5, 30, 22)', '6:00'),
    ('next_bus(21, 41, 22)', None),
])

# ## U06. Reading a traceback and planning tests
# 15 marks / about 15 minutes / Debugging
#
# A program stops with this message.
#
# ```python
# Traceback (most recent call last):
#   File "marks.py", line 11, in <module>
#     print(report(["80", "", "65"]))
#   File "marks.py", line 7, in report
#     values = [to_mark(t) for t in texts]
#   File "marks.py", line 2, in to_mark
#     return int(text)
# ValueError: invalid literal for int() with base 10: ''
# ```
#
# ### U06 (a) Pass, 4 marks
#
# State the type of exception, the line where it was raised, the function that was running, and the value that caused it.

# %%
# Your answer:


# ### U06 (b) Merit, 3 marks
#
# Which line would you change, and why might line 2 not be the best place?

# %%
# Your answer:


# ### U06 (c) Distinction, 5 marks
#
# Write `report(texts)`. It returns a tuple: the average of the valid marks rounded to 1 decimal, and the number of entries refused. A valid mark is a whole number from 0 to 100. The average is None when there are no valid marks.

# %%
def report(texts):
    pass

# %%
check([
    ('report(["80", "", "65"])', (72.5, 1)),
    ('report(["0", "100", "101", "-1"])', (50.0, 2)),
    ('report([])', (None, 0)),
    ('report(["x"])', (None, 1)),
    ('report(["70", "70", "71"])', (70.3, 0)),
])

# ### U06 (d) Distinction, 3 marks
#
# Give three test inputs for report that check different rules, and say what each one checks.

# %%
# Your answer:


# ## U07. A function that is almost right
# 11 marks / about 15 minutes / Identifying and correcting errors
#
# This function should return the largest rise between two neighbouring temperatures. A fall counts as a negative rise. For a list with fewer than two values it should return None.
#
# ```python
# def largest_rise(temps):
#     best = 0
#     for i in range(len(temps)):
#         rise = temps[i + 1] - temps[i]
#         if rise > best:
#             best = rise
#     return best
# ```
#
# ### U07 (a) Pass, 3 marks
#
# What happens when the function is called with `[10, 14, 11]`? Name the cause.

# %%
# Your answer:


# ### U07 (b) Merit, 3 marks
#
# Suppose that error is repaired. Give an input for which the function still returns a wrong answer, and state the correct answer.

# %%
# Your answer:


# ### U07 (c) Distinction, 5 marks
#
# Write the corrected function.

# %%
def largest_rise(temps):
    best = 0
    for i in range(len(temps)):
        rise = temps[i + 1] - temps[i]
        if rise > best:
            best = rise
    return best

# %%
check([
    ('largest_rise([10, 14, 11])', 4),
    ('largest_rise([9, 7, 4])', -2),
    ('largest_rise([5])', None),
    ('largest_rise([])', None),
    ('largest_rise([3, 3])', 0),
    ('largest_rise([1, 2, 9])', 7),
])

# ## U08. Processing text to a specification
# 13 marks / about 18 minutes / Strings and string manipulation
#
# Messages contain order codes in square brackets, for example `Send [A12] and [B7] today`. A code is the text between an opening bracket and the next closing bracket.
#
# ### U08 (a) Pass, 4 marks
#
# Write `first_code(text)`. It returns the first code, or an empty string if there is none. You may assume that every opening bracket has a closing bracket after it.

# %%
def first_code(text):
    pass

# %%
check([
    ('first_code("Send [A12] today")', 'A12'),
    ('first_code("nothing here")', ''),
    ('first_code("[Z]")', 'Z'),
    ('first_code("")', ''),
    ('first_code("a] then [B2]")', 'B2'),
])

# ### U08 (b) Distinction, 7 marks
#
# Write `all_codes(text)`. It returns a list of the different codes in order of first appearance. Ignore empty brackets, and ignore an opening bracket that is never closed.

# %%
def all_codes(text):
    pass

# %%
check([
    ('all_codes("Send [A12] and [B7] today")', ['A12', 'B7']),
    ('all_codes("[A][B][A]")', ['A', 'B']),
    ('all_codes("[] [C]")', ['C']),
    ('all_codes("ok [D] then [E")', ['D']),
    ('all_codes("none")', []),
])

# ### U08 (c) Merit, 2 marks
#
# Why is `text.split("[")` followed by removing items from the resulting list inside a for loop a risky approach?

# %%
# Your answer:


# ## U09. Thinking recursively
# 16 marks / about 18 minutes / Recursion
#
#
#
# ```python
# def f(n):
#     if n < 2:
#         return n
#     return f(n // 2) + n % 2
# ```
#
# ### U09 (a) Pass, 3 marks
#
# What are the values of `f(1)`, `f(6)` and `f(7)`? Write one on each line.

# %%
# Your answer:


# ### U09 (b) Merit, 3 marks
#
# Identify the base case and explain why the function always reaches it for a positive integer.

# %%
# Your answer:


# ### U09 (c) Merit, 4 marks
#
# Write a recursive function `power(base, n)` for a whole number n of 0 or more. Do not use `**` or a loop.

# %%
def power(base, n):
    pass

# %%
check([
    ('power(2, 5)', 32),
    ('power(7, 0)', 1),
    ('power(-3, 3)', -27),
    ('power(0, 4)', 0),
])

# ### U09 (d) Distinction, 6 marks
#
# A folder is a dictionary. Each value is either a number, the size of a file, or another folder. Write `size(folder)`, which returns the total size of all the files.

# %%
def size(folder):
    pass

# %%
check([
    ('size({"a": 3, "docs": {"b": 4, "old": {"c": 5}}})', 12),
    ('size({})', 0),
    ('size({"x": {}})', 0),
    ('size({"a": 1, "b": 2})', 3),
])

# ## U10. Nested dictionaries
# 14 marks / about 18 minutes / Dictionaries
#
# A library stores loans like this. The number is the count of days late.
#
# ```python
# loans = {
#     "Mona": {"Atlas": 0, "Poems": 3},
#     "Omar": {"Atlas": 5},
#     "Lina": {},
# }
# ```
#
# ### U10 (a) Pass, 3 marks
#
# Write the output of these three statements: `print(loans["Mona"]["Poems"])`, `print(len(loans["Lina"]))`, `print("Atlas" in loans)`.

# %%
# Your answer:


# ### U10 (b) Merit, 5 marks
#
# Write `fines(loans, rate)`. It returns a dictionary with the total fine of each person who has something to pay. The fine is the number of days late multiplied by the rate. Leave out everybody else.

# %%
def fines(loans, rate):
    pass

# %%
check([
    ('fines({"Mona": {"Atlas": 0, "Poems": 3}, "Omar": {"Atlas": 5}, "Lina": {}}, 2)', {'Mona': 6, 'Omar': 10}),
    ('fines({}, 2)', {}),
    ('fines({"A": {"x": 1, "y": 2}}, 1)', {'A': 3}),
    ('fines({"A": {"x": 0}}, 3)', {}),
])

# ### U10 (c) Distinction, 6 marks
#
# Write `borrowers(loans)`. It turns the structure round: a dictionary from each book to a sorted list of the people who have it.

# %%
def borrowers(loans):
    pass

# %%
check([
    ('borrowers({"Omar": {"Atlas": 5}, "Mona": {"Atlas": 0, "Poems": 3}})', {'Atlas': ['Mona', 'Omar'], 'Poems': ['Mona']}),
    ('borrowers({"Lina": {}})', {}),
    ('borrowers({})', {}),
])

# ## U11. Working with a grid
# 17 marks / about 18 minutes / Nested loops
#
# A cinema is a list of rows. Each seat is `"."` when it is free or `"#"` when it is taken.
#
# ### U11 (a) Pass, 4 marks
#
# Write `free_seats(room)`, which returns the number of free seats.

# %%
def free_seats(room):
    pass

# %%
check([
    ('free_seats([[".", "#"], [".", "."]])', 3),
    ('free_seats([])', 0),
    ('free_seats([["#"]])', 0),
])

# ### U11 (b) Merit, 6 marks
#
# Write `find_pair(room)`. It returns the row and seat of the first two free seats next to each other in the same row, as a tuple with the position of the left seat. Return None if there is no such pair.

# %%
def find_pair(room):
    pass

# %%
check([
    ('find_pair([["#", ".", "#"], [".", "#", ".", "."]])', (1, 2)),
    ('find_pair([[".", "."]])', (0, 0)),
    ('find_pair([["."], ["."]])', None),
    ('find_pair([])', None),
])

# ### U11 (c) Distinction, 7 marks
#
# Write `neighbours(room, r, c)`. It returns the number of taken seats directly in front, behind, to the left and to the right of seat r, c. Seats outside the room do not count.

# %%
def neighbours(room, r, c):
    pass

# %%
check([
    ('neighbours([["#", "#"], [".", "#"]], 1, 0)', 2),
    ('neighbours([["#", "#"], [".", "#"]], 0, 0)', 1),
    ('neighbours([["."]], 0, 0)', 0),
    ('neighbours([[".", "#", "."], ["#", "#", "#"], [".", "#", "."]], 1, 1)', 4),
])

# ## U12. Designing a small class
# 16 marks / about 20 minutes / Constructors
#
# A class `Account` stores an owner and a balance that starts at 0. `deposit(amount)` and `withdraw(amount)` change the balance. Both raise ValueError for an amount that is not above 0. A withdrawal larger than the balance also raises ValueError. `history` is a list with every accepted change, with withdrawals as negative numbers.
#
# ### U12 (a) Merit, 8 marks
#
# Write the class.
#
# The next cell contains supporting code for the tests. Run it before your answer.

# %%
def session(*steps):
    account = Account("Mona")
    refused = 0
    for step in steps:
        try:
            if step[0] == "in":
                account.deposit(step[1])
            else:
                account.withdraw(step[1])
        except ValueError:
            refused += 1
    return account.owner, account.balance, account.history, refused

def separate():
    first, second = Account("A"), Account("B")
    first.deposit(5)
    return second.history

# %%
class Account:
    pass

# %%
check([
    ('session(("in", 50), ("out", 20))', ('Mona', 30, [50, -20], 0)),
    ('session(("in", 50), ("out", 60), ("in", -5), ("out", 0))', ('Mona', 50, [50], 3)),
    ('session(("in", 10), ("out", 10))', ('Mona', 0, [10, -10], 0)),
    ('session()', ('Mona', 0, [], 0)),
    ('separate()', []),
])

# ### U12 (b) Pass, 2 marks
#
# A student writes `history = []` in the class body instead of in `__init__`. What goes wrong?

# %%
# Your answer:


# ### U12 (c) Distinction, 6 marks
#
# Write a subclass `Savings`. It is created with an owner and a minimum balance. A withdrawal that would leave less than the minimum raises ValueError. Every other rule stays the same. Reuse the code in Account, which is supplied to the tests.
#
# The next cell contains supporting code for the tests. Run it before your answer.

# %%
class Account:
    def __init__(self, owner):
        self.owner = owner
        self.balance = 0
        self.history = []

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Amount must be positive")
        self.balance += amount
        self.history.append(amount)

    def withdraw(self, amount):
        if amount <= 0 or amount > self.balance:
            raise ValueError("Amount not available")
        self.balance -= amount
        self.history.append(-amount)

def attempt(minimum, deposit, *amounts):
    account = Savings("Omar", minimum)
    account.deposit(deposit)
    refused = 0
    for amount in amounts:
        try:
            account.withdraw(amount)
        except ValueError:
            refused += 1
    return account.owner, account.balance, account.history, refused

# %%
class Savings(Account):
    pass

# %%
check([
    ('attempt(20, 100, 80)', ('Omar', 20, [100, -80], 0)),
    ('attempt(20, 100, 81)', ('Omar', 100, [100], 1)),
    ('attempt(0, 10, -5, 10)', ('Omar', 0, [10, -10], 1)),
])

# ## U13. Two classes that work together
# 15 marks / about 20 minutes / Classes and objects
#
# A `Course` has a name and a limit on the number of places. A `Student` has a name.
#
# ```python
# class Student:
#     def __init__(self, name):
#         self.name = name
#         self.courses = []
# ```
#
# ### U13 (a) Merit, 8 marks
#
# Write `Course(name, limit)` with the method `enrol(student)`. It returns False if the course is full or the student is already enrolled. Otherwise it adds the student to `self.students`, adds the course to `student.courses`, and returns True. Student is supplied to the tests.
#
# The next cell contains supporting code for the tests. Run it before your answer.

# %%
class Student:
    def __init__(self, name):
        self.name = name
        self.courses = []

def try_enrol(limit, order):
    people = {name: Student(name) for name in order}
    course = Course("Python", limit)
    answers = [course.enrol(people[name]) for name in order]
    return answers, [s.name for s in course.students], [c.name for c in people[order[0]].courses]

# %%
class Course:
    pass

# %%
check([
    ('try_enrol(2, ["Mona", "Omar", "Lina"])', ([True, True, False], ['Mona', 'Omar'], ['Python'])),
    ('try_enrol(3, ["Mona", "Mona"])', ([True, False], ['Mona'], ['Python'])),
    ('try_enrol(0, ["Mona"])', ([False], [], [])),
])

# ### U13 (b) Distinction, 3 marks
#
# Two students are both called Omar. Does your class treat them as the same person? Explain how Python decides.

# %%
# Your answer:


# ### U13 (c) Pass, 4 marks
#
# Write a function `names(course)` that returns the names of the enrolled students in alphabetical order. The object it receives has an attribute `students`, and each student has an attribute `name`.
#
# The next cell contains supporting code for the tests. Run it before your answer.

# %%
class _Thing:
    pass

def sample(*people):
    course = _Thing()
    course.students = []
    for name in people:
        student = _Thing()
        student.name = name
        course.students.append(student)
    return names(course)

# %%
def names(course):
    pass

# %%
check([
    ('sample("Omar", "Mona")', ['Mona', 'Omar']),
    ('sample()', []),
])

# ## U14. Reading a damaged data file
# 14 marks / about 18 minutes / Reading and writing files
#
# A file has a header and one sale on each line.
#
# ```python
# item,qty,price
# pen,3,1.5
# ink,two,12
# cup,1
# bag,2,20
# ```
#
# ### U14 (a) Pass, 3 marks
#
# Which lines are damaged, and what is wrong with each? Count the header as line 1.

# %%
# Your answer:


# ### U14 (b) Merit, 7 marks
#
# Write `load(text)`. It receives the text of such a file and returns a tuple with the total value of the valid sales and a list of the damaged line numbers.

# %%
def load(text):
    pass

# %%
check([
    ('load("item,qty,price\\npen,3,1.5\\nink,two,12\\ncup,1\\nbag,2,20\\n")', (44.5, [3, 4])),
    ('load("item,qty,price\\n")', (0.0, [])),
    ('load("")', (0.0, [])),
    ('load("item,qty,price\\na,1,2\\nb,1,2,9")', (2.0, [3])),
])

# ### U14 (c) Distinction, 4 marks
#
# The program must save a cleaned file under the same name. Describe a safe method and explain what could go wrong with opening the original in mode w.

# %%
# Your answer:


# ## U15. Loops and their equivalents
# 14 marks / about 15 minutes / While loops
#
#
#
# ```python
# n = 45
# steps = 0
# while n % 7 != 0:
#     if n % 2 == 0:
#         n += 3
#     else:
#         n -= 1
#     steps += 1
# print(n, steps)
# ```
#
# ### U15 (a) Merit, 4 marks
#
# Write the output.

# %%
# Your answer:


# ### U15 (b) Pass, 4 marks
#
# Rewrite this program as a function `total(items)` that uses a while loop and returns the result: `s = 0`, then `for x in items: s += x`.

# %%
def total(items):
    pass

# %%
check([
    ('total([4, 5])', 9),
    ('total([])', 0),
    ('total([-1, 1, 3])', 3),
])

# ### U15 (c) Distinction, 6 marks
#
# Write `weeks_to_goal(goal, start, growth)`. Savings begin at start. At the end of each week, growth is added, and growth itself then increases by 1. Return the number of weeks until the savings reach the goal, or None if growth is negative and the goal has not been reached.

# %%
def weeks_to_goal(goal, start, growth):
    pass

# %%
check([
    ('weeks_to_goal(10, 0, 3)', 3),
    ('weeks_to_goal(5, 5, 1)', 0),
    ('weeks_to_goal(6, 0, 0)', 4),
    ('weeks_to_goal(5, 0, -1)', None),
    ('weeks_to_goal(5, 9, -1)', 0),
])

# ## U16. Comparing two solutions
# 12 marks / about 15 minutes / Solving programming problems
#
# Both functions report whether a list contains a repeated value.
#
# ```python
# def repeated_a(items):
#     for i in range(len(items)):
#         for j in range(i + 1, len(items)):
#             if items[i] == items[j]:
#                 return True
#     return False
#
# def repeated_b(items):
#     seen = set()
#     for item in items:
#         if item in seen:
#             return True
#         seen.add(item)
#     return False
# ```
#
# ### U16 (a) Pass, 3 marks
#
# For a list of 5 different values, how many comparisons with == does repeated_a make? Show your working.

# %%
# Your answer:


# ### U16 (b) Distinction, 4 marks
#
# Which function would you choose for a list of 100,000 values? Justify your choice, and give one situation in which the other is necessary.

# %%
# Your answer:


# ### U16 (c) Merit, 5 marks
#
# Write `first_repeat(items)`. It returns the first value that has already appeared earlier in the list, or None. Pass through the list only once.

# %%
def first_repeat(items):
    pass

# %%
check([
    ('first_repeat([3, 5, 2, 5, 3])', 5),
    ('first_repeat(["a", "b"])', None),
    ('first_repeat([])', None),
    ('first_repeat([1, 1])', 1),
])

# ## Self-assessment
# - Which task took the longest, and which rule would have helped?
# - Repeat every task you could not finish without looking at the solution, on a different day.
# - Move on when you can solve four out of five tasks unaided.

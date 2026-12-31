# # Structured university-style questions
# **Ahmed Salama | Python Fundamentals & Applied Projects**
#
# Solution notebook. Try the student notebook first.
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
#
# **Answer**
#
# ```text
# float
# str
# bool
# list
# ```
#
# Division gives a float even when the result is whole. Repeating a string gives a string. A comparison gives a bool. A slice of a list is a list.
#
# ### U01 (b) Merit, 3 marks
#
# Each of these is evaluated separately: `items[0] + items[1]`, `int("4.0")`, `items[3]`. Write the name of the exception each one raises, one on each line.
#
# **Answer**
#
# ```text
# TypeError
# ValueError
# IndexError
# ```
#
# A number and a string cannot be added. The text 4.0 has the right type but is not written as a whole number. Position 3 is outside a list of three members.
#
# ### U01 (c) Distinction, 3 marks
#
# Explain why `items.count(4)` returns 2 and not 3.
#
# **Model answer.** count uses equality. The int 4 and the float 4.0 are equal, so both are counted. The string "4" is not equal to any number, so it is not.
#
# **Marks**
# - count compares members with == (1)
# - 4 == 4.0 is True, because the values are equal although the types differ (1)
# - "4" == 4 is False, because a string is never equal to a number (1)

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
#
# **Answer**
#
# ```text
# quote 2
# fee 3
# fee 8
# discount 19 True
# quote 1
# fee 4
# result 14 7
# ```
#
# The first quote collects 7 and 12, which is 19, so discount is called and removes 5. The second total is 7, which is not above 15, so discount is never called.
#
# ### U02 (b) Merit, 2 marks
#
# The line `total = total - 5` changes a variable called total. Does it change the total in quote? Explain.
#
# **Model answer.** No. Each function has its own total. The value reaches quote through the return statement and the assignment on the calling line.
#
# **Marks**
# - No. The total in discount is a separate local variable (1)
# - quote receives the new value only because discount returns it and quote assigns it (1)
#
# ### U02 (c) Distinction, 4 marks
#
# Write `cheapest(options)`. It receives a list of lists of weights and returns the position of the list with the lowest total fee, using the same fee rule. Return the first position if there is a tie, and None if there are no options.

# %%
def cheapest(options):
    def cost(weights):
        return sum(12 if w > 5 else 7 for w in weights)
    best = None
    for i, weights in enumerate(options):
        if best is None or cost(weights) < cost(options[best]):
            best = i
    return best

# %%
assert cheapest([[8], [3], [1]]) == 1
assert cheapest([[3, 3], [8]]) == 1
assert cheapest([]) == None
assert cheapest([[6], [5, 5]]) == 0
assert cheapest([[1]]) == 0
print('All 5 tests passed')

# **Why.** Keep the position of the best list so far. The strict comparison keeps the earlier one when two totals are equal.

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
#
# **Answer**
#
# ```text
# [0]
# [9, ['x', 'y']]
# [1, ['x', 'y'], 2, 5]
# ```
#
# a and b name one list until the last statement. c is a separate outer list, but it holds a reference to the same inner list. The final assignment binds a to a new list and leaves b alone.
#
# ### U03 (b) Pass, 2 marks
#
# Immediately after the four names are created, what do `a is b` and `a is c` give? Write one value on each line.
#
# **Answer**
#
# ```text
# True
# False
# ```
#
# Assignment never copies. A slice creates a new outer list.
#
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
    return [row[:] for row in grid]

# %%
assert independent([[1, 2], [3]]) == [[1, 2], [3]]
assert changed([[1, 2], [3]]) == [[1, 2], [3]]
assert changed([[]]) == [[]]
assert changed([]) == []
print('All 4 tests passed')

# **Why.** Copy every row as well as the outer list. One level of slicing would still share the rows.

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
#
# **Answer**
#
# ```text
# van 10
# lorry 10
# lorry stops
# 2 10
# ```
#
# drive is inherited, but self.cost() finds the version in Truck for a lorry. That costs 4 for each km. The second trip needs 20 and only 10 remain, so the fuel does not change. Both constructors increase the shared count.
#
# ### U04 (b) Pass, 4 marks
#
# Name one example of each from the program: a class attribute, an instance attribute, an inherited method and an overridden method.
#
# **Model answer.** count belongs to the class. name, fuel and load belong to each object. Truck inherits drive and overrides cost and __init__.
#
# **Marks**
# - Class attribute: count (1)
# - Instance attribute: name, fuel or load (1)
# - Inherited method: drive, used by Truck (1)
# - Overridden method: cost, or __init__, in Truck (1)
#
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
    def __init__(self, name, fuel, price):
        super().__init__(name, fuel)
        self.price = price

    def trip(self, km):
        before = self.fuel
        self.drive(km)
        if km > 0 and self.fuel == before:
            return 0
        return km * self.price

# %%
assert day(20, 3, [5, 4]) == ([15, 12], 2, 1, True)
assert day(20, 3, [5, 6, 1]) == ([15, 0, 3], 8, 1, True)
assert day(0, 4, [2]) == ([0], 0, 1, True)
print('All 3 tests passed')

# **Why.** super().__init__ sets the shared attributes and keeps the count correct. The fuel level shows whether the inherited method completed the trip.

# ## U05. Completing a timetable program
# 13 marks / about 15 minutes / Nested loops
#
# A program should print a bus timetable. Buses leave every 20 minutes from 6:00 up to, but not including, a closing hour. Times are written as hours and two-digit minutes, such as 6:00 and 6:20.
#
# ### U05 (a) Pass, 6 marks
#
# Fill the four blanks marked `____` so that `timetable(close)` returns the list of times.

# %%
def timetable(close):
    times = []
    for hour in range(6, close):
        for minute in range(0, 60, 20):
            times.append(f"{hour}:{minute:02d}")
    return times

# %%
assert timetable(7) == ['6:00', '6:20', '6:40']
assert timetable(8) == ['6:00', '6:20', '6:40', '7:00', '7:20', '7:40']
assert timetable(6) == []
print('All 3 tests passed')

# **Why.** The hours start at 6 and stop before close. The step is 20. The format 02d writes at least two digits, adding a zero in front.
#
# ### U05 (b) Merit, 2 marks
#
# How many times does the body of the inner loop run for `timetable(22)`? Show your working.
#
# **Model answer.** range(6, 22) has 16 members. The inner loop runs 3 times for each of them, so the body runs 48 times.
#
# **Marks**
# - 16 hours, from 6 to 21 (1)
# - 16 times 3 is 48 (1)
#
# ### U05 (c) Distinction, 5 marks
#
# Write `next_bus(hour, minute, close)`. It returns the time of the first bus at or after the given time, in the same format, or None if there are no more buses that day. Times before 6:00 give the first bus.

# %%
def next_bus(hour, minute, close):
    for h in range(6, close):
        for m in range(0, 60, 20):
            if (h, m) >= (hour, minute):
                return f"{h}:{m:02d}"
    return None

# %%
assert next_bus(7, 5, 22) == '7:20'
assert next_bus(7, 20, 22) == '7:20'
assert next_bus(7, 41, 22) == '8:00'
assert next_bus(5, 30, 22) == '6:00'
assert next_bus(21, 41, 22) == None
print('All 5 tests passed')

# **Why.** Tuples compare hours first and then minutes. Returning from inside both loops gives the first match. After 21:40 the loops finish and None is returned.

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
#
# **Model answer.** A ValueError was raised on line 2 in to_mark, because int received an empty string.
#
# **Marks**
# - ValueError (1)
# - Line 2 (1)
# - to_mark (1)
# - An empty string (1)
#
# ### U06 (b) Merit, 3 marks
#
# Which line would you change, and why might line 2 not be the best place?
#
# **Model answer.** to_mark cannot give a sensible mark for an empty string. The function report decides what a missing entry means, so it should skip or report it on line 7.
#
# **Marks**
# - Names line 7 or line 11, where the empty text enters (1)
# - to_mark is correct to refuse text that is not a mark (1)
# - The caller knows whether an empty entry should be skipped, reported or refused (1)
#
# ### U06 (c) Distinction, 5 marks
#
# Write `report(texts)`. It returns a tuple: the average of the valid marks rounded to 1 decimal, and the number of entries refused. A valid mark is a whole number from 0 to 100. The average is None when there are no valid marks.

# %%
def report(texts):
    good, refused = [], 0
    for text in texts:
        try:
            mark = int(text)
            if not 0 <= mark <= 100:
                raise ValueError
        except ValueError:
            refused += 1
        else:
            good.append(mark)
    return (round(sum(good) / len(good), 1) if good else None), refused

# %%
assert report(["80", "", "65"]) == (72.5, 1)
assert report(["0", "100", "101", "-1"]) == (50.0, 2)
assert report([]) == (None, 0)
assert report(["x"]) == (None, 1)
assert report(["70", "70", "71"]) == (70.3, 0)
print('All 5 tests passed')

# **Why.** Keep the try block inside the loop so that one bad entry costs one entry. Test for an empty list before dividing.
#
# ### U06 (d) Distinction, 3 marks
#
# Give three test inputs for report that check different rules, and say what each one checks.
#
# **Model answer.** For example: ["0", "100"] checks that both limits are accepted, [] checks that there is no division by zero, and ["70", "x"] checks that a bad entry is counted and the rest is still averaged.
#
# **Marks**
# - A boundary such as "0", "100", "-1" or "101" (1)
# - An empty list or a list with no valid marks (1)
# - An ordinary mixture, or text that is not a number (1)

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
#
# **Model answer.** It raises IndexError. The range includes the last position, and i + 1 then points past the end.
#
# **Marks**
# - IndexError (1)
# - i reaches 2, the last position (1)
# - temps[i + 1] is then outside the list (1)
#
# ### U07 (b) Merit, 3 marks
#
# Suppose that error is repaired. Give an input for which the function still returns a wrong answer, and state the correct answer.
#
# **Model answer.** For [9, 7, 4] the rises are -2 and -3. The answer should be -2, but best starts at 0 and no rise is greater than that.
#
# **Marks**
# - A list in which every value falls, such as [9, 7, 4] (1)
# - The function returns 0 (1)
# - The correct answer is the smallest fall, here -2 (1)
#
# ### U07 (c) Distinction, 5 marks
#
# Write the corrected function.

# %%
def largest_rise(temps):
    if len(temps) < 2:
        return None
    best = temps[1] - temps[0]
    for i in range(1, len(temps) - 1):
        rise = temps[i + 1] - temps[i]
        if rise > best:
            best = rise
    return best

# %%
assert largest_rise([10, 14, 11]) == 4
assert largest_rise([9, 7, 4]) == -2
assert largest_rise([5]) == None
assert largest_rise([]) == None
assert largest_rise([3, 3]) == 0
assert largest_rise([1, 2, 9]) == 7
print('All 6 tests passed')

# **Why.** Start with a real rise from the data instead of 0, stop one position earlier, and deal with short lists first.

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
    start = text.find("[")
    if start == -1:
        return ""
    return text[start + 1:text.find("]", start)]

# %%
assert first_code("Send [A12] today") == 'A12'
assert first_code("nothing here") == ''
assert first_code("[Z]") == 'Z'
assert first_code("") == ''
assert first_code("a] then [B2]") == 'B2'
print('All 5 tests passed')

# **Why.** find returns -1 when there is no bracket. Search for the closing bracket from the opening one, so that an earlier closing bracket is ignored.
#
# ### U08 (b) Distinction, 7 marks
#
# Write `all_codes(text)`. It returns a list of the different codes in order of first appearance. Ignore empty brackets, and ignore an opening bracket that is never closed.

# %%
def all_codes(text):
    codes = []
    start = text.find("[")
    while start != -1:
        end = text.find("]", start)
        if end == -1:
            break
        code = text[start + 1:end]
        if code and code not in codes:
            codes.append(code)
        start = text.find("[", end)
    return codes

# %%
assert all_codes("Send [A12] and [B7] today") == ['A12', 'B7']
assert all_codes("[A][B][A]") == ['A', 'B']
assert all_codes("[] [C]") == ['C']
assert all_codes("ok [D] then [E") == ['D']
assert all_codes("none") == []
print('All 5 tests passed')

# **Why.** Move the starting point past each code that has been read. The loop ends when there is no further opening bracket or no closing one.
#
# ### U08 (c) Merit, 2 marks
#
# Why is `text.split("[")` followed by removing items from the resulting list inside a for loop a risky approach?
#
# **Model answer.** The loop keeps its own position. After a removal the next item moves into the position just visited, so the loop never sees it.
#
# **Marks**
# - Removing an item shifts the later items to the left (1)
# - The loop then skips the item that moved into the current position (1)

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
#
# **Answer**
#
# ```text
# 1
# 2
# 3
# ```
#
# f(6) is f(3) + 0, and f(3) is f(1) + 1, which gives 2. f(7) is f(3) + 1, which gives 3. The function counts the ones in the binary form of n.
#
# ### U09 (b) Merit, 3 marks
#
# Identify the base case and explain why the function always reaches it for a positive integer.
#
# **Model answer.** The base case is n < 2. The argument is halved on each call, and half of a number that is at least 2 is always smaller, so the calls must end.
#
# **Marks**
# - The base case is n < 2 (1)
# - Each call passes n // 2 (1)
# - That is smaller than n for every n of 2 or more, so n falls below 2 (1)
#
# ### U09 (c) Merit, 4 marks
#
# Write a recursive function `power(base, n)` for a whole number n of 0 or more. Do not use `**` or a loop.

# %%
def power(base, n):
    if n == 0:
        return 1
    return base * power(base, n - 1)

# %%
assert power(2, 5) == 32
assert power(7, 0) == 1
assert power(-3, 3) == -27
assert power(0, 4) == 0
print('All 4 tests passed')

# **Why.** Anything to the power 0 is 1. Each call multiplies once and reduces n by 1.
#
# ### U09 (d) Distinction, 6 marks
#
# A folder is a dictionary. Each value is either a number, the size of a file, or another folder. Write `size(folder)`, which returns the total size of all the files.

# %%
def size(folder):
    total = 0
    for item in folder.values():
        if isinstance(item, dict):
            total += size(item)
        else:
            total += item
    return total

# %%
assert size({"a": 3, "docs": {"b": 4, "old": {"c": 5}}}) == 12
assert size({}) == 0
assert size({"x": {}}) == 0
assert size({"a": 1, "b": 2}) == 3
print('All 4 tests passed')

# **Why.** A folder is handled by the same function. The recursion ends at folders that contain no further folders.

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
#
# **Answer**
#
# ```text
# 3
# 0
# False
# ```
#
# in checks the outer keys, which are names of people. Atlas is a key of the inner dictionaries only.
#
# ### U10 (b) Merit, 5 marks
#
# Write `fines(loans, rate)`. It returns a dictionary with the total fine of each person who has something to pay. The fine is the number of days late multiplied by the rate. Leave out everybody else.

# %%
def fines(loans, rate):
    result = {}
    for name, books in loans.items():
        days = sum(books.values())
        if days > 0:
            result[name] = days * rate
    return result

# %%
assert fines({"Mona": {"Atlas": 0, "Poems": 3}, "Omar": {"Atlas": 5}, "Lina": {}}, 2) == {'Mona': 6, 'Omar': 10}
assert fines({}, 2) == {}
assert fines({"A": {"x": 1, "y": 2}}, 1) == {'A': 3}
assert fines({"A": {"x": 0}}, 3) == {}
print('All 4 tests passed')

# **Why.** Add the days first and then decide whether the person belongs in the result.
#
# ### U10 (c) Distinction, 6 marks
#
# Write `borrowers(loans)`. It turns the structure round: a dictionary from each book to a sorted list of the people who have it.

# %%
def borrowers(loans):
    result = {}
    for name, books in loans.items():
        for title in books:
            result.setdefault(title, []).append(name)
    for names in result.values():
        names.sort()
    return result

# %%
assert borrowers({"Omar": {"Atlas": 5}, "Mona": {"Atlas": 0, "Poems": 3}}) == {'Atlas': ['Mona', 'Omar'], 'Poems': ['Mona']}
assert borrowers({"Lina": {}}) == {}
assert borrowers({}) == {}
print('All 3 tests passed')

# **Why.** The outer loop visits people and the inner loop visits their books. setdefault starts a new list the first time a title appears.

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
    count = 0
    for row in room:
        for seat in row:
            if seat == ".":
                count += 1
    return count

# %%
assert free_seats([[".", "#"], [".", "."]]) == 3
assert free_seats([]) == 0
assert free_seats([["#"]]) == 0
print('All 3 tests passed')

# **Why.** The outer loop takes a row and the inner loop takes a seat from it.
#
# ### U11 (b) Merit, 6 marks
#
# Write `find_pair(room)`. It returns the row and seat of the first two free seats next to each other in the same row, as a tuple with the position of the left seat. Return None if there is no such pair.

# %%
def find_pair(room):
    for r, row in enumerate(room):
        for c in range(len(row) - 1):
            if row[c] == "." and row[c + 1] == ".":
                return r, c
    return None

# %%
assert find_pair([["#", ".", "#"], [".", "#", ".", "."]]) == (1, 2)
assert find_pair([[".", "."]]) == (0, 0)
assert find_pair([["."], ["."]]) == None
assert find_pair([]) == None
print('All 4 tests passed')

# **Why.** Stop one seat before the end, so that c + 1 always exists. return leaves both loops at once.
#
# ### U11 (c) Distinction, 7 marks
#
# Write `neighbours(room, r, c)`. It returns the number of taken seats directly in front, behind, to the left and to the right of seat r, c. Seats outside the room do not count.

# %%
def neighbours(room, r, c):
    count = 0
    for dr, dc in ((-1, 0), (1, 0), (0, -1), (0, 1)):
        row, seat = r + dr, c + dc
        if 0 <= row < len(room) and 0 <= seat < len(room[row]):
            if room[row][seat] == "#":
                count += 1
    return count

# %%
assert neighbours([["#", "#"], [".", "#"]], 1, 0) == 2
assert neighbours([["#", "#"], [".", "#"]], 0, 0) == 1
assert neighbours([["."]], 0, 0) == 0
assert neighbours([[".", "#", "."], ["#", "#", "#"], [".", "#", "."]], 1, 1) == 4
print('All 4 tests passed')

# **Why.** Check both limits before using an index. A negative index is legal in Python and would silently read the opposite side of the room.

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

# %%
assert session(("in", 50), ("out", 20)) == ('Mona', 30, [50, -20], 0)
assert session(("in", 50), ("out", 60), ("in", -5), ("out", 0)) == ('Mona', 50, [50], 3)
assert session(("in", 10), ("out", 10)) == ('Mona', 0, [10, -10], 0)
assert session() == ('Mona', 0, [], 0)
assert separate() == []
print('All 5 tests passed')

# **Why.** Check first and change afterwards, so a refused request leaves the object as it was. Create the list in __init__, so that each account has its own.
#
# ### U12 (b) Pass, 2 marks
#
# A student writes `history = []` in the class body instead of in `__init__`. What goes wrong?
#
# **Model answer.** The list is created once, for the class. append changes that one list, so every account shows the same history.
#
# **Marks**
# - All accounts share one list (1)
# - A deposit to one account appears in the history of the others (1)
#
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
    def __init__(self, owner, minimum):
        super().__init__(owner)
        self.minimum = minimum

    def withdraw(self, amount):
        if self.balance - amount < self.minimum:
            raise ValueError("Minimum balance")
        super().withdraw(amount)

# %%
assert attempt(20, 100, 80) == ('Omar', 20, [100, -80], 0)
assert attempt(20, 100, 81) == ('Omar', 100, [100], 1)
assert attempt(0, 10, -5, 10) == ('Omar', 0, [10, -10], 1)
print('All 3 tests passed')

# **Why.** The subclass adds one test and leaves the rest to the parent through super(). The parent still refuses amounts that are not above 0.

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
    def __init__(self, name, limit):
        self.name = name
        self.limit = limit
        self.students = []

    def enrol(self, student):
        if len(self.students) >= self.limit or student in self.students:
            return False
        self.students.append(student)
        student.courses.append(self)
        return True

# %%
assert try_enrol(2, ["Mona", "Omar", "Lina"]) == ([True, True, False], ['Mona', 'Omar'], ['Python'])
assert try_enrol(3, ["Mona", "Mona"]) == ([True, False], ['Mona'], ['Python'])
assert try_enrol(0, ["Mona"]) == ([False], [], [])
print('All 3 tests passed')

# **Why.** Test both reasons for refusal before changing anything. self is the course object itself, so it can be stored in the student's list.
#
# ### U13 (b) Distinction, 3 marks
#
# Two students are both called Omar. Does your class treat them as the same person? Explain how Python decides.
#
# **Model answer.** They are different. Student does not define its own equality, so two objects are equal only if they are the same object. Having equal names makes no difference.
#
# **Marks**
# - They are different students (1)
# - in compares objects with ==, and by default that is true only for the same object (1)
# - Comparing the names instead would refuse the second Omar (1)
#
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
    return sorted(student.name for student in course.students)

# %%
assert sample("Omar", "Mona") == ['Mona', 'Omar']
assert sample() == []
print('All 2 tests passed')

# **Why.** Collect the name attribute of each object and sort the names. Sorting the objects themselves would fail, because Python cannot compare them.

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
#
# **Model answer.** On line 3 the quantity is the word two. On line 4 there is no price.
#
# **Marks**
# - Line 3 and line 4 are named (1)
# - Line 3: the quantity is a word, not a number (1)
# - Line 4: the price is missing (1)
#
# ### U14 (b) Merit, 7 marks
#
# Write `load(text)`. It receives the text of such a file and returns a tuple with the total value of the valid sales and a list of the damaged line numbers.

# %%
def load(text):
    total, damaged = 0.0, []
    for number, line in enumerate(text.splitlines()[1:], start=2):
        try:
            item, qty, price = line.split(",")
            total += int(qty) * float(price)
        except ValueError:
            damaged.append(number)
    return total, damaged

# %%
assert load("item,qty,price\npen,3,1.5\nink,two,12\ncup,1\nbag,2,20\n") == (44.5, [3, 4])
assert load("item,qty,price\n") == (0.0, [])
assert load("") == (0.0, [])
assert load("item,qty,price\na,1,2\nb,1,2,9") == (2.0, [3])
print('All 4 tests passed')

# **Why.** Unpacking the wrong number of fields and converting bad text both raise ValueError, so one handler covers both. Numbering starts at 2 because the header is skipped.
#
# ### U14 (c) Distinction, 4 marks
#
# The program must save a cleaned file under the same name. Describe a safe method and explain what could go wrong with opening the original in mode w.
#
# **Model answer.** Opening in mode w erases the file immediately, so an error halfway leaves neither version. Write to a temporary file, close it, and then rename it over the original.
#
# **Marks**
# - Mode w empties the file as soon as it is opened (1)
# - A failure while writing would lose the original data (1)
# - Write the cleaned data to a second file first (1)
# - Replace the original only after the new file is complete, or keep a backup (1)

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
#
# **Answer**
#
# ```text
# 49 4
# ```
#
# n takes the values 45, 44, 47, 46, 49. 49 is a multiple of 7, so the loop ends after four passes.
#
# ### U15 (b) Pass, 4 marks
#
# Rewrite this program as a function `total(items)` that uses a while loop and returns the result: `s = 0`, then `for x in items: s += x`.

# %%
def total(items):
    s = 0
    i = 0
    while i < len(items):
        s += items[i]
        i += 1
    return s

# %%
assert total([4, 5]) == 9
assert total([]) == 0
assert total([-1, 1, 3]) == 3
print('All 3 tests passed')

# **Why.** A while loop needs its own index, a test against the length and an update. The for loop supplies all three for you.
#
# ### U15 (c) Distinction, 6 marks
#
# Write `weeks_to_goal(goal, start, growth)`. Savings begin at start. At the end of each week, growth is added, and growth itself then increases by 1. Return the number of weeks until the savings reach the goal, or None if growth is negative and the goal has not been reached.

# %%
def weeks_to_goal(goal, start, growth):
    weeks = 0
    if start < goal and growth < 0:
        return None
    while start < goal:
        start += growth
        growth += 1
        weeks += 1
    return weeks

# %%
assert weeks_to_goal(10, 0, 3) == 3
assert weeks_to_goal(5, 5, 1) == 0
assert weeks_to_goal(6, 0, 0) == 4
assert weeks_to_goal(5, 0, -1) == None
assert weeks_to_goal(5, 9, -1) == 0
print('All 5 tests passed')

# **Why.** Test the impossible case before the loop. Add the current growth first and increase it afterwards.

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
#
# **Model answer.** There is no repeat, so every pair is compared: 4 + 3 + 2 + 1 = 10.
#
# **Marks**
# - The inner loop runs 4, 3, 2, 1 and 0 times (2)
# - The total is 10 (1)
#
# ### U16 (b) Distinction, 4 marks
#
# Which function would you choose for a list of 100,000 values? Justify your choice, and give one situation in which the other is necessary.
#
# **Model answer.** Choose repeated_b. It visits each value once, while repeated_a compares every pair. repeated_a is needed when the members are lists or dictionaries, because those are not hashable.
#
# **Marks**
# - repeated_b (1)
# - It passes through the list once, and looking in a set does not depend much on its size (1)
# - repeated_a compares about 5,000 million pairs when there is no repeat (1)
# - repeated_a also works for values that cannot be stored in a set, such as lists (1)
#
# ### U16 (c) Merit, 5 marks
#
# Write `first_repeat(items)`. It returns the first value that has already appeared earlier in the list, or None. Pass through the list only once.

# %%
def first_repeat(items):
    seen = set()
    for item in items:
        if item in seen:
            return item
        seen.add(item)
    return None

# %%
assert first_repeat([3, 5, 2, 5, 3]) == 5
assert first_repeat(["a", "b"]) == None
assert first_repeat([]) == None
assert first_repeat([1, 1]) == 1
print('All 4 tests passed')

# **Why.** Test for membership before adding the value. The result is the repeat that is completed first, which here is 5 and not 3.

# ## Self-assessment
# - Which task took the longest, and which rule would have helped?
# - Repeat every task you could not finish without looking at the solution, on a different day.
# - Move on when you can solve four out of five tasks unaided.

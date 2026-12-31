=== U01 | Types, values and errors | 7 | 12
A student writes these expressions in a Python session. `items = [4, "4", 4.0]` has already run.
-- print | 4 | Pass | Write the type name of each expression on its own line, in this order: `items[0] / 2`, `items[1] * 2`, `items[0] == items[2]`, `items[1:]`. Use names such as int, float, str, bool and list.
```answer
items = [4, "4", 4.0]
for value in (items[0] / 2, items[1] * 2, items[0] == items[2], items[1:]):
    print(type(value).__name__)
```
? Division gives a float even when the result is whole. Repeating a string gives a string. A comparison gives a bool. A slice of a list is a list.
-- print | 3 | Merit | Each of these is evaluated separately: `items[0] + items[1]`, `int("4.0")`, `items[3]`. Write the name of the exception each one raises, one on each line.
```answer
items = [4, "4", 4.0]
for test in (lambda: items[0] + items[1], lambda: int("4.0"), lambda: items[3]):
    try:
        test()
    except Exception as error:
        print(type(error).__name__)
```
? A number and a string cannot be added. The text 4.0 has the right type but is not written as a whole number. Position 3 is outside a list of three members.
-- written | 3 | Distinction | Explain why `items.count(4)` returns 2 and not 3.
- count compares members with == (1 mark)
- 4 == 4.0 is True, because the values are equal although the types differ (1 mark)
- "4" == 4 is False, because a string is never equal to a number (1 mark)
= count uses equality. The int 4 and the float 4.0 are equal, so both are counted. The string "4" is not equal to any number, so it is not.

=== U02 | Following calls through a program | 23 | 15
The program below is run once.
```show
def fee(weight):
    print("fee", weight)
    if weight > 5:
        return 12
    return 7

def discount(total, member):
    print("discount", total, member)
    if member:
        total = total - 5
    return total

def quote(weights, member=False):
    print("quote", len(weights))
    total = 0
    for w in weights:
        total += fee(w)
    if total > 15:
        total = discount(total, member)
    return total

def main():
    first = quote([3, 8], True)
    second = quote([4])
    print("result", first, second)

main()
```
-- print | 7 | Pass | Write everything the program prints, in order.
```answer
def fee(weight):
    print("fee", weight)
    if weight > 5:
        return 12
    return 7

def discount(total, member):
    print("discount", total, member)
    if member:
        total = total - 5
    return total

def quote(weights, member=False):
    print("quote", len(weights))
    total = 0
    for w in weights:
        total += fee(w)
    if total > 15:
        total = discount(total, member)
    return total

def main():
    first = quote([3, 8], True)
    second = quote([4])
    print("result", first, second)

main()
```
? The first quote collects 7 and 12, which is 19, so discount is called and removes 5. The second total is 7, which is not above 15, so discount is never called.
-- written | 2 | Merit | The line `total = total - 5` changes a variable called total. Does it change the total in quote? Explain.
- No. The total in discount is a separate local variable (1 mark)
- quote receives the new value only because discount returns it and quote assigns it (1 mark)
= No. Each function has its own total. The value reaches quote through the return statement and the assignment on the calling line.
-- code | 4 | Distinction | Write `cheapest(options)`. It receives a list of lists of weights and returns the position of the list with the lowest total fee, using the same fee rule. Return the first position if there is a tie, and None if there are no options.
```starter
def cheapest(options):
    pass
```
```solution
def cheapest(options):
    def cost(weights):
        return sum(12 if w > 5 else 7 for w in weights)
    best = None
    for i, weights in enumerate(options):
        if best is None or cost(weights) < cost(options[best]):
            best = i
    return best
```
```tests
cheapest([[8], [3], [1]]) => 1
cheapest([[3, 3], [8]]) => 1
cheapest([]) => None
cheapest([[6], [5, 5]]) => 0
cheapest([[1]]) => 0
```
? Keep the position of the best list so far. The strict comparison keeps the earlier one when two totals are equal.

=== U03 | References, copies and mutation | 20 | 15
Four names are created with this code.
```show
inner = ["x"]
a = [1, inner, 2]
b = a
c = a[:]
```
-- print | 5 | Merit | The statements below then run in order. After all of them, write the values of a, b and c, each on its own line: `a.pop()`, `b[0] = 9`, `c.append(5)`, `inner.append("y")`, `a = [0]`.
```answer
inner = ["x"]
a = [1, inner, 2]
b = a
c = a[:]
a.pop()
b[0] = 9
c.append(5)
inner.append("y")
a = [0]
print(a)
print(b)
print(c)
```
? a and b name one list until the last statement. c is a separate outer list, but it holds a reference to the same inner list. The final assignment binds a to a new list and leaves b alone.
-- print | 2 | Pass | Immediately after the four names are created, what do `a is b` and `a is c` give? Write one value on each line.
```answer
a = [1, ["x"], 2]
b = a
c = a[:]
print(a is b)
print(a is c)
```
? Assignment never copies. A slice creates a new outer list.
-- code | 5 | Distinction | Write `independent(grid)`. It receives a list of lists of numbers and returns a copy in which changing any row does not affect the original. Do not import anything.
```starter
def independent(grid):
    pass
```
```solution
def independent(grid):
    return [row[:] for row in grid]
```
```driver
def changed(grid):
    copy = independent(grid)
    if copy != grid:
        return "not a copy"
    copy.append(["new"])
    if grid:
        copy[0].append("extra")
    return grid
```
```tests
independent([[1, 2], [3]]) => [[1, 2], [3]]
changed([[1, 2], [3]]) => [[1, 2], [3]]
changed([[]]) => [[]]
changed([]) => []
```
? Copy every row as well as the outer list. One level of slicing would still share the rows.

=== U04 | Classes and inheritance | 32 | 18
Read the program before you answer.
```show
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

class Truck(Vehicle):
    def __init__(self, name, fuel, load):
        super().__init__(name, fuel)
        self.load = load

    def cost(self):
        return 3 + self.load

v = Vehicle("van", 30)
t = Truck("lorry", 30, 1)
print(v.drive(10))
print(t.drive(5))
print(t.drive(5))
print(Vehicle.count, t.fuel)
```
-- print | 6 | Merit | Write the output of the program.
```answer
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

class Truck(Vehicle):
    def __init__(self, name, fuel, load):
        super().__init__(name, fuel)
        self.load = load

    def cost(self):
        return 3 + self.load

v = Vehicle("van", 30)
t = Truck("lorry", 30, 1)
print(v.drive(10))
print(t.drive(5))
print(t.drive(5))
print(Vehicle.count, t.fuel)
```
? drive is inherited, but self.cost() finds the version in Truck for a lorry. That costs 4 for each km. The second trip needs 20 and only 10 remain, so the fuel does not change. Both constructors increase the shared count.
-- written | 4 | Pass | Name one example of each from the program: a class attribute, an instance attribute, an inherited method and an overridden method.
- Class attribute: count (1 mark)
- Instance attribute: name, fuel or load (1 mark)
- Inherited method: drive, used by Truck (1 mark)
- Overridden method: cost, or __init__, in Truck (1 mark)
= count belongs to the class. name, fuel and load belong to each object. Truck inherits drive and overrides cost and __init__.
-- code | 5 | Distinction | Add a class `Taxi` that inherits from Vehicle. It is created with a name, fuel and price per km. Its method `trip(km)` drives the distance and returns the fare, or 0 if the taxi cannot complete the trip. Reuse the inherited code. The Vehicle class is supplied to the tests, so write only Taxi.
```starter
class Taxi(Vehicle):
    pass
```
```before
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
```
```solution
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
```
```driver
def day(fuel, price, trips):
    already = Vehicle.count
    taxi = Taxi("T1", fuel, price)
    fares = [taxi.trip(km) for km in trips]
    return fares, taxi.fuel, Vehicle.count - already, isinstance(taxi, Vehicle)
```
```tests
day(20, 3, [5, 4]) => ([15, 12], 2, 1, True)
day(20, 3, [5, 6, 1]) => ([15, 0, 3], 8, 1, True)
day(0, 4, [2]) => ([0], 0, 1, True)
```
? super().__init__ sets the shared attributes and keeps the count correct. The fuel level shows whether the inherited method completed the trip.

=== U05 | Completing a timetable program | 11 | 15
A program should print a bus timetable. Buses leave every 20 minutes from 6:00 up to, but not including, a closing hour. Times are written as hours and two-digit minutes, such as 6:00 and 6:20.
-- code | 6 | Pass | Fill the four blanks marked `____` so that `timetable(close)` returns the list of times.
```starter
def timetable(close):
    times = []
    for hour in range(____, ____):
        for minute in range(0, 60, ____):
            times.append(f"{hour}:{minute:____}")
    return times
```
```solution
def timetable(close):
    times = []
    for hour in range(6, close):
        for minute in range(0, 60, 20):
            times.append(f"{hour}:{minute:02d}")
    return times
```
```tests
timetable(7) => ['6:00', '6:20', '6:40']
timetable(8) => ['6:00', '6:20', '6:40', '7:00', '7:20', '7:40']
timetable(6) => []
```
? The hours start at 6 and stop before close. The step is 20. The format 02d writes at least two digits, adding a zero in front.
-- written | 2 | Merit | How many times does the body of the inner loop run for `timetable(22)`? Show your working.
- 16 hours, from 6 to 21 (1 mark)
- 16 times 3 is 48 (1 mark)
= range(6, 22) has 16 members. The inner loop runs 3 times for each of them, so the body runs 48 times.
-- code | 5 | Distinction | Write `next_bus(hour, minute, close)`. It returns the time of the first bus at or after the given time, in the same format, or None if there are no more buses that day. Times before 6:00 give the first bus.
```starter
def next_bus(hour, minute, close):
    pass
```
```solution
def next_bus(hour, minute, close):
    for h in range(6, close):
        for m in range(0, 60, 20):
            if (h, m) >= (hour, minute):
                return f"{h}:{m:02d}"
    return None
```
```tests
next_bus(7, 5, 22) => '7:20'
next_bus(7, 20, 22) => '7:20'
next_bus(7, 41, 22) => '8:00'
next_bus(5, 30, 22) => '6:00'
next_bus(21, 41, 22) => None
```
? Tuples compare hours first and then minutes. Returning from inside both loops gives the first match. After 21:40 the loops finish and None is returned.

=== U06 | Reading a traceback and planning tests | 29 | 15
A program stops with this message.
```show
Traceback (most recent call last):
  File "marks.py", line 11, in <module>
    print(report(["80", "", "65"]))
  File "marks.py", line 7, in report
    values = [to_mark(t) for t in texts]
  File "marks.py", line 2, in to_mark
    return int(text)
ValueError: invalid literal for int() with base 10: ''
```
-- written | 4 | Pass | State the type of exception, the line where it was raised, the function that was running, and the value that caused it.
- ValueError (1 mark)
- Line 2 (1 mark)
- to_mark (1 mark)
- An empty string (1 mark)
= A ValueError was raised on line 2 in to_mark, because int received an empty string.
-- written | 3 | Merit | Which line would you change, and why might line 2 not be the best place?
- Names line 7 or line 11, where the empty text enters (1 mark)
- to_mark is correct to refuse text that is not a mark (1 mark)
- The caller knows whether an empty entry should be skipped, reported or refused (1 mark)
= to_mark cannot give a sensible mark for an empty string. The function report decides what a missing entry means, so it should skip or report it on line 7.
-- code | 5 | Distinction | Write `report(texts)`. It returns a tuple: the average of the valid marks rounded to 1 decimal, and the number of entries refused. A valid mark is a whole number from 0 to 100. The average is None when there are no valid marks.
```starter
def report(texts):
    pass
```
```solution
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
```
```tests
report(["80", "", "65"]) => (72.5, 1)
report(["0", "100", "101", "-1"]) => (50.0, 2)
report([]) => (None, 0)
report(["x"]) => (None, 1)
report(["70", "70", "71"]) => (70.3, 0)
```
? Keep the try block inside the loop so that one bad entry costs one entry. Test for an empty list before dividing.
-- written | 3 | Distinction | Give three test inputs for report that check different rules, and say what each one checks.
- A boundary such as "0", "100", "-1" or "101" (1 mark)
- An empty list or a list with no valid marks (1 mark)
- An ordinary mixture, or text that is not a number (1 mark)
= For example: ["0", "100"] checks that both limits are accepted, [] checks that there is no division by zero, and ["70", "x"] checks that a bad entry is counted and the rest is still averaged.

=== U07 | A function that is almost right | 36 | 15
This function should return the largest rise between two neighbouring temperatures. A fall counts as a negative rise. For a list with fewer than two values it should return None.
```show
def largest_rise(temps):
    best = 0
    for i in range(len(temps)):
        rise = temps[i + 1] - temps[i]
        if rise > best:
            best = rise
    return best
```
-- written | 3 | Pass | What happens when the function is called with `[10, 14, 11]`? Name the cause.
- IndexError (1 mark)
- i reaches 2, the last position (1 mark)
- temps[i + 1] is then outside the list (1 mark)
= It raises IndexError. The range includes the last position, and i + 1 then points past the end.
-- written | 3 | Merit | Suppose that error is repaired. Give an input for which the function still returns a wrong answer, and state the correct answer.
- A list in which every value falls, such as [9, 7, 4] (1 mark)
- The function returns 0 (1 mark)
- The correct answer is the smallest fall, here -2 (1 mark)
= For [9, 7, 4] the rises are -2 and -3. The answer should be -2, but best starts at 0 and no rise is greater than that.
-- code | 5 | Distinction | Write the corrected function.
```starter
def largest_rise(temps):
    best = 0
    for i in range(len(temps)):
        rise = temps[i + 1] - temps[i]
        if rise > best:
            best = rise
    return best
```
```solution
def largest_rise(temps):
    if len(temps) < 2:
        return None
    best = temps[1] - temps[0]
    for i in range(1, len(temps) - 1):
        rise = temps[i + 1] - temps[i]
        if rise > best:
            best = rise
    return best
```
```tests
largest_rise([10, 14, 11]) => 4
largest_rise([9, 7, 4]) => -2
largest_rise([5]) => None
largest_rise([]) => None
largest_rise([3, 3]) => 0
largest_rise([1, 2, 9]) => 7
```
? Start with a real rise from the data instead of 0, stop one position earlier, and deal with short lists first.

=== U08 | Processing text to a specification | 5 | 18
Messages contain order codes in square brackets, for example `Send [A12] and [B7] today`. A code is the text between an opening bracket and the next closing bracket.
-- code | 4 | Pass | Write `first_code(text)`. It returns the first code, or an empty string if there is none. You may assume that every opening bracket has a closing bracket after it.
```starter
def first_code(text):
    pass
```
```solution
def first_code(text):
    start = text.find("[")
    if start == -1:
        return ""
    return text[start + 1:text.find("]", start)]
```
```tests
first_code("Send [A12] today") => 'A12'
first_code("nothing here") => ''
first_code("[Z]") => 'Z'
first_code("") => ''
first_code("a] then [B2]") => 'B2'
```
? find returns -1 when there is no bracket. Search for the closing bracket from the opening one, so that an earlier closing bracket is ignored.
-- code | 7 | Distinction | Write `all_codes(text)`. It returns a list of the different codes in order of first appearance. Ignore empty brackets, and ignore an opening bracket that is never closed.
```starter
def all_codes(text):
    pass
```
```solution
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
```
```tests
all_codes("Send [A12] and [B7] today") => ['A12', 'B7']
all_codes("[A][B][A]") => ['A', 'B']
all_codes("[] [C]") => ['C']
all_codes("ok [D] then [E") => ['D']
all_codes("none") => []
```
? Move the starting point past each code that has been read. The loop ends when there is no further opening bracket or no closing one.
-- written | 2 | Merit | Why is `text.split("[")` followed by removing items from the resulting list inside a for loop a risky approach?
- Removing an item shifts the later items to the left (1 mark)
- The loop then skips the item that moved into the current position (1 mark)
= The loop keeps its own position. After a removal the next item moves into the position just visited, so the loop never sees it.

=== U09 | Thinking recursively | 25 | 18
```show
def f(n):
    if n < 2:
        return n
    return f(n // 2) + n % 2
```
-- print | 3 | Pass | What are the values of `f(1)`, `f(6)` and `f(7)`? Write one on each line.
```answer
def f(n):
    if n < 2:
        return n
    return f(n // 2) + n % 2
print(f(1))
print(f(6))
print(f(7))
```
? f(6) is f(3) + 0, and f(3) is f(1) + 1, which gives 2. f(7) is f(3) + 1, which gives 3. The function counts the ones in the binary form of n.
-- written | 3 | Merit | Identify the base case and explain why the function always reaches it for a positive integer.
- The base case is n < 2 (1 mark)
- Each call passes n // 2 (1 mark)
- That is smaller than n for every n of 2 or more, so n falls below 2 (1 mark)
= The base case is n < 2. The argument is halved on each call, and half of a number that is at least 2 is always smaller, so the calls must end.
-- code | 4 | Merit | Write a recursive function `power(base, n)` for a whole number n of 0 or more. Do not use `**` or a loop.
```starter
def power(base, n):
    pass
```
```solution
def power(base, n):
    if n == 0:
        return 1
    return base * power(base, n - 1)
```
```tests
power(2, 5) => 32
power(7, 0) => 1
power(-3, 3) => -27
power(0, 4) => 0
```
? Anything to the power 0 is 1. Each call multiplies once and reduces n by 1.
-- code | 6 | Distinction | A folder is a dictionary. Each value is either a number, the size of a file, or another folder. Write `size(folder)`, which returns the total size of all the files.
```starter
def size(folder):
    pass
```
```solution
def size(folder):
    total = 0
    for item in folder.values():
        if isinstance(item, dict):
            total += size(item)
        else:
            total += item
    return total
```
```tests
size({"a": 3, "docs": {"b": 4, "old": {"c": 5}}}) => 12
size({}) => 0
size({"x": {}}) => 0
size({"a": 1, "b": 2}) => 3
```
? A folder is handled by the same function. The recursion ends at folders that contain no further folders.

=== U10 | Nested dictionaries | 17 | 18
A library stores loans like this. The number is the count of days late.
```show
loans = {
    "Mona": {"Atlas": 0, "Poems": 3},
    "Omar": {"Atlas": 5},
    "Lina": {},
}
```
-- print | 3 | Pass | Write the output of these three statements: `print(loans["Mona"]["Poems"])`, `print(len(loans["Lina"]))`, `print("Atlas" in loans)`.
```answer
loans = {"Mona": {"Atlas": 0, "Poems": 3}, "Omar": {"Atlas": 5}, "Lina": {}}
print(loans["Mona"]["Poems"])
print(len(loans["Lina"]))
print("Atlas" in loans)
```
? in checks the outer keys, which are names of people. Atlas is a key of the inner dictionaries only.
-- code | 5 | Merit | Write `fines(loans, rate)`. It returns a dictionary with the total fine of each person who has something to pay. The fine is the number of days late multiplied by the rate. Leave out everybody else.
```starter
def fines(loans, rate):
    pass
```
```solution
def fines(loans, rate):
    result = {}
    for name, books in loans.items():
        days = sum(books.values())
        if days > 0:
            result[name] = days * rate
    return result
```
```tests
fines({"Mona": {"Atlas": 0, "Poems": 3}, "Omar": {"Atlas": 5}, "Lina": {}}, 2) => {'Mona': 6, 'Omar': 10}
fines({}, 2) => {}
fines({"A": {"x": 1, "y": 2}}, 1) => {'A': 3}
fines({"A": {"x": 0}}, 3) => {}
```
? Add the days first and then decide whether the person belongs in the result.
-- code | 6 | Distinction | Write `borrowers(loans)`. It turns the structure round: a dictionary from each book to a sorted list of the people who have it.
```starter
def borrowers(loans):
    pass
```
```solution
def borrowers(loans):
    result = {}
    for name, books in loans.items():
        for title in books:
            result.setdefault(title, []).append(name)
    for names in result.values():
        names.sort()
    return result
```
```tests
borrowers({"Omar": {"Atlas": 5}, "Mona": {"Atlas": 0, "Poems": 3}}) => {'Atlas': ['Mona', 'Omar'], 'Poems': ['Mona']}
borrowers({"Lina": {}}) => {}
borrowers({}) => {}
```
? The outer loop visits people and the inner loop visits their books. setdefault starts a new list the first time a title appears.

=== U11 | Working with a grid | 11 | 18
A cinema is a list of rows. Each seat is `"."` when it is free or `"#"` when it is taken.
-- code | 4 | Pass | Write `free_seats(room)`, which returns the number of free seats.
```starter
def free_seats(room):
    pass
```
```solution
def free_seats(room):
    count = 0
    for row in room:
        for seat in row:
            if seat == ".":
                count += 1
    return count
```
```tests
free_seats([[".", "#"], [".", "."]]) => 3
free_seats([]) => 0
free_seats([["#"]]) => 0
```
? The outer loop takes a row and the inner loop takes a seat from it.
-- code | 6 | Merit | Write `find_pair(room)`. It returns the row and seat of the first two free seats next to each other in the same row, as a tuple with the position of the left seat. Return None if there is no such pair.
```starter
def find_pair(room):
    pass
```
```solution
def find_pair(room):
    for r, row in enumerate(room):
        for c in range(len(row) - 1):
            if row[c] == "." and row[c + 1] == ".":
                return r, c
    return None
```
```tests
find_pair([["#", ".", "#"], [".", "#", ".", "."]]) => (1, 2)
find_pair([[".", "."]]) => (0, 0)
find_pair([["."], ["."]]) => None
find_pair([]) => None
```
? Stop one seat before the end, so that c + 1 always exists. return leaves both loops at once.
-- code | 7 | Distinction | Write `neighbours(room, r, c)`. It returns the number of taken seats directly in front, behind, to the left and to the right of seat r, c. Seats outside the room do not count.
```starter
def neighbours(room, r, c):
    pass
```
```solution
def neighbours(room, r, c):
    count = 0
    for dr, dc in ((-1, 0), (1, 0), (0, -1), (0, 1)):
        row, seat = r + dr, c + dc
        if 0 <= row < len(room) and 0 <= seat < len(room[row]):
            if room[row][seat] == "#":
                count += 1
    return count
```
```tests
neighbours([["#", "#"], [".", "#"]], 1, 0) => 2
neighbours([["#", "#"], [".", "#"]], 0, 0) => 1
neighbours([["."]], 0, 0) => 0
neighbours([[".", "#", "."], ["#", "#", "#"], [".", "#", "."]], 1, 1) => 4
```
? Check both limits before using an index. A negative index is legal in Python and would silently read the opposite side of the room.

=== U12 | Designing a small class | 33 | 20
A class `Account` stores an owner and a balance that starts at 0. `deposit(amount)` and `withdraw(amount)` change the balance. Both raise ValueError for an amount that is not above 0. A withdrawal larger than the balance also raises ValueError. `history` is a list with every accepted change, with withdrawals as negative numbers.
-- code | 8 | Merit | Write the class.
```starter
class Account:
    pass
```
```solution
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
```
```driver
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
```
```tests
session(("in", 50), ("out", 20)) => ('Mona', 30, [50, -20], 0)
session(("in", 50), ("out", 60), ("in", -5), ("out", 0)) => ('Mona', 50, [50], 3)
session(("in", 10), ("out", 10)) => ('Mona', 0, [10, -10], 0)
session() => ('Mona', 0, [], 0)
separate() => []
```
? Check first and change afterwards, so a refused request leaves the object as it was. Create the list in __init__, so that each account has its own.
-- written | 2 | Pass | A student writes `history = []` in the class body instead of in `__init__`. What goes wrong?
- All accounts share one list (1 mark)
- A deposit to one account appears in the history of the others (1 mark)
= The list is created once, for the class. append changes that one list, so every account shows the same history.
-- code | 6 | Distinction | Write a subclass `Savings`. It is created with an owner and a minimum balance. A withdrawal that would leave less than the minimum raises ValueError. Every other rule stays the same. Reuse the code in Account, which is supplied to the tests.
```starter
class Savings(Account):
    pass
```
```before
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
```
```solution
class Savings(Account):
    def __init__(self, owner, minimum):
        super().__init__(owner)
        self.minimum = minimum

    def withdraw(self, amount):
        if self.balance - amount < self.minimum:
            raise ValueError("Minimum balance")
        super().withdraw(amount)
```
```driver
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
```
```tests
attempt(20, 100, 80) => ('Omar', 20, [100, -80], 0)
attempt(20, 100, 81) => ('Omar', 100, [100], 1)
attempt(0, 10, -5, 10) => ('Omar', 0, [10, -10], 1)
```
? The subclass adds one test and leaves the rest to the parent through super(). The parent still refuses amounts that are not above 0.

=== U13 | Two classes that work together | 31 | 20
A `Course` has a name and a limit on the number of places. A `Student` has a name.
```show
class Student:
    def __init__(self, name):
        self.name = name
        self.courses = []
```
-- code | 8 | Merit | Write `Course(name, limit)` with the method `enrol(student)`. It returns False if the course is full or the student is already enrolled. Otherwise it adds the student to `self.students`, adds the course to `student.courses`, and returns True. Student is supplied to the tests.
```starter
class Course:
    pass
```
```before
class Student:
    def __init__(self, name):
        self.name = name
        self.courses = []
```
```solution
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
```
```driver
def try_enrol(limit, order):
    people = {name: Student(name) for name in order}
    course = Course("Python", limit)
    answers = [course.enrol(people[name]) for name in order]
    return answers, [s.name for s in course.students], [c.name for c in people[order[0]].courses]
```
```tests
try_enrol(2, ["Mona", "Omar", "Lina"]) => ([True, True, False], ['Mona', 'Omar'], ['Python'])
try_enrol(3, ["Mona", "Mona"]) => ([True, False], ['Mona'], ['Python'])
try_enrol(0, ["Mona"]) => ([False], [], [])
```
? Test both reasons for refusal before changing anything. self is the course object itself, so it can be stored in the student's list.
-- written | 3 | Distinction | Two students are both called Omar. Does your class treat them as the same person? Explain how Python decides.
- They are different students (1 mark)
- in compares objects with ==, and by default that is true only for the same object (1 mark)
- Comparing the names instead would refuse the second Omar (1 mark)
= They are different. Student does not define its own equality, so two objects are equal only if they are the same object. Having equal names makes no difference.
-- code | 4 | Pass | Write a function `names(course)` that returns the names of the enrolled students in alphabetical order. The object it receives has an attribute `students`, and each student has an attribute `name`.
```starter
def names(course):
    pass
```
```solution
def names(course):
    return sorted(student.name for student in course.students)
```
```driver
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
```
```tests
sample("Omar", "Mona") => ['Mona', 'Omar']
sample() => []
```
? Collect the name attribute of each object and sort the names. Sorting the objects themselves would fail, because Python cannot compare them.

=== U14 | Reading a damaged data file | 26 | 18
A file has a header and one sale on each line.
```show
item,qty,price
pen,3,1.5
ink,two,12
cup,1
bag,2,20
```
-- written | 3 | Pass | Which lines are damaged, and what is wrong with each? Count the header as line 1.
- Line 3 and line 4 are named (1 mark)
- Line 3: the quantity is a word, not a number (1 mark)
- Line 4: the price is missing (1 mark)
= On line 3 the quantity is the word two. On line 4 there is no price.
-- code | 7 | Merit | Write `load(text)`. It receives the text of such a file and returns a tuple with the total value of the valid sales and a list of the damaged line numbers.
```starter
def load(text):
    pass
```
```solution
def load(text):
    total, damaged = 0.0, []
    for number, line in enumerate(text.splitlines()[1:], start=2):
        try:
            item, qty, price = line.split(",")
            total += int(qty) * float(price)
        except ValueError:
            damaged.append(number)
    return total, damaged
```
```tests
load("item,qty,price\npen,3,1.5\nink,two,12\ncup,1\nbag,2,20\n") => (44.5, [3, 4])
load("item,qty,price\n") => (0.0, [])
load("") => (0.0, [])
load("item,qty,price\na,1,2\nb,1,2,9") => (2.0, [3])
```
? Unpacking the wrong number of fields and converting bad text both raise ValueError, so one handler covers both. Numbering starts at 2 because the header is skipped.
-- written | 4 | Distinction | The program must save a cleaned file under the same name. Describe a safe method and explain what could go wrong with opening the original in mode w.
- Mode w empties the file as soon as it is opened (1 mark)
- A failure while writing would lose the original data (1 mark)
- Write the cleaned data to a second file first (1 mark)
- Replace the original only after the new file is complete, or keep a backup (1 mark)
= Opening in mode w erases the file immediately, so an error halfway leaves neither version. Write to a temporary file, close it, and then rename it over the original.

=== U15 | Loops and their equivalents | 10 | 15
```show
n = 45
steps = 0
while n % 7 != 0:
    if n % 2 == 0:
        n += 3
    else:
        n -= 1
    steps += 1
print(n, steps)
```
-- print | 4 | Merit | Write the output.
```answer
n = 45
steps = 0
while n % 7 != 0:
    if n % 2 == 0:
        n += 3
    else:
        n -= 1
    steps += 1
print(n, steps)
```
? n takes the values 45, 44, 47, 46, 49. 49 is a multiple of 7, so the loop ends after four passes.
-- code | 4 | Pass | Rewrite this program as a function `total(items)` that uses a while loop and returns the result: `s = 0`, then `for x in items: s += x`.
```starter
def total(items):
    pass
```
```solution
def total(items):
    s = 0
    i = 0
    while i < len(items):
        s += items[i]
        i += 1
    return s
```
```tests
total([4, 5]) => 9
total([]) => 0
total([-1, 1, 3]) => 3
```
? A while loop needs its own index, a test against the length and an update. The for loop supplies all three for you.
-- code | 6 | Distinction | Write `weeks_to_goal(goal, start, growth)`. Savings begin at start. At the end of each week, growth is added, and growth itself then increases by 1. Return the number of weeks until the savings reach the goal, or None if growth is negative and the goal has not been reached.
```starter
def weeks_to_goal(goal, start, growth):
    pass
```
```solution
def weeks_to_goal(goal, start, growth):
    weeks = 0
    if start < goal and growth < 0:
        return None
    while start < goal:
        start += growth
        growth += 1
        weeks += 1
    return weeks
```
```tests
weeks_to_goal(10, 0, 3) => 3
weeks_to_goal(5, 5, 1) => 0
weeks_to_goal(6, 0, 0) => 4
weeks_to_goal(5, 0, -1) => None
weeks_to_goal(5, 9, -1) => 0
```
? Test the impossible case before the loop. Add the current growth first and increase it afterwards.

=== U16 | Comparing two solutions | 39 | 15
Both functions report whether a list contains a repeated value.
```show
def repeated_a(items):
    for i in range(len(items)):
        for j in range(i + 1, len(items)):
            if items[i] == items[j]:
                return True
    return False

def repeated_b(items):
    seen = set()
    for item in items:
        if item in seen:
            return True
        seen.add(item)
    return False
```
-- written | 3 | Pass | For a list of 5 different values, how many comparisons with == does repeated_a make? Show your working.
- The inner loop runs 4, 3, 2, 1 and 0 times (2 marks)
- The total is 10 (1 mark)
= There is no repeat, so every pair is compared: 4 + 3 + 2 + 1 = 10.
-- written | 4 | Distinction | Which function would you choose for a list of 100,000 values? Justify your choice, and give one situation in which the other is necessary.
- repeated_b (1 mark)
- It passes through the list once, and looking in a set does not depend much on its size (1 mark)
- repeated_a compares about 5,000 million pairs when there is no repeat (1 mark)
- repeated_a also works for values that cannot be stored in a set, such as lists (1 mark)
= Choose repeated_b. It visits each value once, while repeated_a compares every pair. repeated_a is needed when the members are lists or dictionaries, because those are not hashable.
-- code | 5 | Merit | Write `first_repeat(items)`. It returns the first value that has already appeared earlier in the list, or None. Pass through the list only once.
```starter
def first_repeat(items):
    pass
```
```solution
def first_repeat(items):
    seen = set()
    for item in items:
        if item in seen:
            return item
        seen.add(item)
    return None
```
```tests
first_repeat([3, 5, 2, 5, 3]) => 5
first_repeat(["a", "b"]) => None
first_repeat([]) => None
first_repeat([1, 1]) => 1
```
? Test for membership before adding the value. The result is the repeat that is completed first, which here is 5 and not 3.

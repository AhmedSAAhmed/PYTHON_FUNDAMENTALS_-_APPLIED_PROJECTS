=== 1 | Programming as a way of thinking
## In a nutshell
A program is a list of small, exact steps. Python follows them in order and never guesses what you meant.

## Think of it like this
Tell a friend to make tea and they manage. Tell a robot and you must say: fill the kettle, switch it on, wait, pour. Programming is learning to think in robot steps.

## Worked example: a restaurant bill
```run
meal = 80
drink = 15
people = 4
total = meal + drink
print("Total:", total)
print("Each pays:", total / people)
```

Each name holds one fact. The last line uses the answer of an earlier step.

## Worked example: hours and minutes
```run
minutes = 200
print(minutes // 60, "hours and", minutes % 60, "minutes")
```

`//` counts the full hours and `%` gives what is left over.

## Worked example: what type is it?
```run
print(type(5).__name__, type(5.0).__name__, type("5").__name__)
print(5 + 5, "5" + "5")
```

The plus sign adds numbers but joins text.

! Expecting `10 / 2` to give 5. The `/` operator always gives a decimal number, so you see 5.0.
? What is `17 % 5`?
= 2. Five goes into 17 three times, which is 15, and 2 is left.

=== 2 | Variables and statements
## In a nutshell
A variable is a name for a value. The equals sign means: work out the right side, then give it this name.

## Think of it like this
A variable is a label on a box, not the box itself. You can move the label to another box at any time.

## Worked example: a name moves
```run
price = 50
print(price)
price = price - 10
print(price)
```

Python reads the right side first, using the old value. Then the name moves to the new one.

## Worked example: names that explain themselves
```run
hours = 6
rate = 45
pay = hours * rate
print("Pay:", pay)
```

Compare this with `x = 6`, `y = 45` and `z = x * y`. Both work. Only one can be read a month later.

## Worked example: borrowing a tool
```run
import math

radius = 3
print(round(math.pi * radius ** 2, 1))
```

`import` makes a module available. The dot reaches inside it.

! Writing the assignment backwards. `50 = price` is a SyntaxError, because the name must be on the left.
? After `a = 3`, `b = a` and `a = 7`, what is `b`?
= 3. `b` was given the value that `a` had at that moment.

=== 3 | Functions
## In a nutshell
A function is a group of steps with a name. Write it once and use it as often as you like.

## Think of it like this
A coffee machine is a function. You put in a cup and choose a size. You do not need to know what happens inside.

## Worked example: one recipe, many uses
```run
def greet(name):
    print("Hello,", name)

greet("Mona")
greet("Omar")
```

`name` is the parameter. "Mona" is the argument that fills it.

## Worked example: a function that uses another
```run
def line():
    print("-" * 12)

def title(text):
    line()
    print(text)
    line()

title("Receipt")
```

Python pauses `title`, runs `line`, and comes back to the same place.

## Worked example: repeating a call
```run
def cheer(times):
    for _ in range(times):
        print("Go!", end=" ")
    print()

cheer(3)
```

! Forgetting the brackets. `greet` is only the function's name. `greet("Mona")` runs it.
? Does the code inside a function run when Python reads the `def` line?
= No. Python only remembers it. The code runs when you call the function.

=== 4 | Functions and interfaces
## In a nutshell
A good function is easy to use without reading its code. Its name, parameters and docstring are its interface.

## Think of it like this
You can drive any car because the pedals are always in the same order. The engine may be completely different.

## Worked example: from one case to every case
```run
def square_edge(side):
    return 4 * side

def polygon_edge(sides, length):
    return sides * length

print(square_edge(5), polygon_edge(4, 5), polygon_edge(6, 2))
```

The second function replaces the number 4 with a parameter. That step is called generalization.

## Worked example: a sensible default
```run
def frame(text, symbol="*"):
    """Return text between two symbols."""
    return symbol + " " + text + " " + symbol

print(frame("Sale"))
print(frame("Sale", "#"))
```

## Worked example: tidy up without changing the result
```run
def shipping(weight):
    base = 10
    per_kilo = 3
    return base + per_kilo * weight

assert shipping(0) == 10
assert shipping(4) == 22
print("The results are the same")
```

Changing how code is written but not what it does is called refactoring. The two checks prove that nothing broke.

! Adding a parameter for every small thing. If the caller has to give seven values, the function probably does too much.
? What should a docstring describe: how the function works, or what it does for the caller?
= What it does for the caller, what it needs and what it returns.

=== 5 | Conditionals and recursion
## In a nutshell
`if` lets a program choose. Recursion is a function that solves a problem by calling itself on a smaller one.

## Think of it like this
A security guard at a door is an `if`. Recursion is a set of nested boxes: open one, find a smaller one inside, and repeat until there is no box left.

## Worked example: the first true branch wins
```run
temperature = 31
if temperature > 40:
    print("Stay inside")
elif temperature > 25:
    print("Take water")
else:
    print("Take a jacket")
```

## Worked example: two conditions together
```run
age = 20
has_ticket = True
if age >= 18 and has_ticket:
    print("Welcome")
if age < 5 or age > 65:
    print("Free entry")
print("Checked")
```

## Worked example: a countdown that calls itself
```run
def countdown(n):
    if n == 0:
        print("Lift off")
    else:
        print(n)
        countdown(n - 1)

countdown(3)
```

The test for 0 is the base case. Without it, the calls would never stop.

! Writing `if age = 18:`. One equals sign gives a value to a name. Two compare.
? In the first example, what is printed for exactly 25?
= Take a jacket. 25 is not greater than 25, so the second branch is skipped.

=== 6 | Return values
## In a nutshell
`print` shows a value to a person. `return` gives a value back to the program, so other code can use it.

## Think of it like this
Ask a shop assistant for a price. If they write it on a board, you can see it. If they hand you a note, you can take it to the till. `return` is the note.

## Worked example: use an answer again
```run
def with_tax(price):
    return price * 1.05

cart = with_tax(100) + with_tax(200)
print(round(cart, 2))
```

You could not add the two results if the function only printed them.

## Worked example: a function that answers yes or no
```run
def is_weekend(day):
    return day in ("Sat", "Sun")

print(is_weekend("Sat"), is_weekend("Mon"))
```

The comparison is already True or False. There is no need for an `if`.

## Worked example: build it in small steps
```run
def average(a, b, c):
    total = a + b + c
    # print("total is", total)   # a temporary check while writing
    return total / 3

print(average(60, 70, 80))
```

Write one line, check it, and then write the next.

! Putting code after `return`. The function has already ended, so that code never runs.
? What does a function without `return` give back?
= `None`.

=== 7 | Iteration and search
## In a nutshell
A loop repeats steps. Search is a loop that stops when it finds what it wants.

## Think of it like this
You are looking for your key on a ring of twenty keys. You try one, then the next. When the door opens, you stop trying.

## Worked example: count what matches
```run
word = "banana"
count = 0
for letter in word:
    if letter == "a":
        count += 1
print(count)
```

Start at zero, look at every item, and add one when it matches. This pattern is called a counter.

## Worked example: find the first match
```run
def first_long(words, size):
    for word in words:
        if len(word) >= size:
            return word
    return None

print(first_long(["sun", "cloud", "thunder"], 5))
```

`return` leaves the loop at once. `None` after the loop means that nothing was found.

## Worked example: keep the best so far
```run
marks = [72, 91, 65, 88]
best = marks[0]
for mark in marks:
    if mark > best:
        best = mark
print(best)
```

! Setting the counter to zero inside the loop. It then starts again for every item.
? Why does the last example start with `marks[0]` and not with 0?
= If every number were negative, 0 would win although it is not in the list.

=== 8 | Strings and regular expressions
## In a nutshell
A string is text made of numbered characters. A regular expression describes a pattern, such as three digits in a row.

## Think of it like this
Slicing is cutting a piece from a ruler: you say where to start and where to stop. A regular expression is a description for a lost child: about so tall, red jacket. You do not need the exact name.

## Worked example: cut out the parts
```run
code = "DXB-2026-014"
print(code[:3], code[4:8], code[-3:])
print(code.split("-"))
```

## Worked example: clean what people type
```run
raw = "  mOna ALI "
clean = raw.strip().title()
print(clean)
print("ali" in clean.lower())
```

String methods return a new string. The old one never changes.

## Worked example: find every price
```run
import re

text = "Pen 3 AED, ink 12 AED, room 7"
print(re.findall(r"(\d+) AED", text))
```

`\d+` means one or more digits. The brackets say which part to keep. The number 7 is not followed by AED, so it is left out.

! Writing `name.upper()` on its own line and expecting `name` to change. Store the result: `name = name.upper()`.
? What is `"python"[1:4]`?
= `yth`. The slice includes position 1 and stops before position 4.

=== 9 | Lists
## In a nutshell
A list keeps several values in order, and you can change it.

## Think of it like this
A list is a train. You can add a carriage at the end, take one off, or paint one a new colour. It is still the same train.

## Worked example: a shopping list
```run
items = ["milk", "bread"]
items.append("rice")
items[1] = "dates"
items.remove("milk")
print(items, len(items))
```

## Worked example: one list with two names
```run
a = [1, 2]
b = a
c = a[:]
b.append(3)
print(a, b, c)
```

`b` is a second name for the same list, so `a` shows the change. `c` is a copy and stays as it was.

## Worked example: a new list from an old one
```run
prices = [20, 5, 60]
cheap = []
for p in prices:
    if p < 50:
        cheap.append(p)
print(cheap, sorted(prices), prices)
```

`sorted` returns a new list and leaves the original alone.

! Writing `items = items.sort()`. `sort` changes the list and returns None, so you lose it.
? What is the last position in a list with 5 items?
= 4, because counting starts at 0. You can also write -1.

=== 10 | Dictionaries
## In a nutshell
A dictionary stores pairs: a key and its value. You look things up by key, not by position.

## Think of it like this
It is the contact list on your phone. You search for the name and get the number. You never ask for contact number 57.

## Worked example: look up and change
```run
stock = {"pen": 4, "ink": 0}
stock["pen"] -= 1
stock["cup"] = 7
print(stock)
print(stock.get("bag", 0))
```

`get` gives a default when the key is missing. `stock["bag"]` would raise a KeyError.

## Worked example: count anything
```run
orders = ["tea", "coffee", "tea"]
count = {}
for drink in orders:
    count[drink] = count.get(drink, 0) + 1
print(count)
```

Read the old number, or 0 if there is none, and add one.

## Worked example: key and value together
```run
marks = {"Mona": 82, "Omar": 47}
for name, mark in marks.items():
    print(name, "passed" if mark >= 50 else "should try again")
```

! Expecting `in` to look at the values. `82 in marks` is False, because `in` checks the keys.
? Can a list be used as a key?
= No. A key must not be able to change. Use a tuple.

=== 11 | Tuples
## In a nutshell
A tuple is a small group of values that belong together and cannot be changed.

## Think of it like this
A tuple is a printed train ticket: from, to, seat. A list is a pencil and paper. If the trip changes, you do not edit the ticket. You print a new one.

## Worked example: unpack in one line
```run
point = (4, 9)
x, y = point
print(x + y)
x, y = y, x
print(x, y)
```

The swap needs no third variable, because the right side is read completely first.

## Worked example: a function with two answers
```run
def smallest_and_largest(numbers):
    return min(numbers), max(numbers)

low, high = smallest_and_largest([7, 2, 9])
print(low, high)
```

## Worked example: walk through two lists together
```run
names = ["Mona", "Omar"]
marks = [82, 75]
for name, mark in zip(names, marks):
    print(name, mark)
print(dict(zip(names, marks)))
```

! Writing `(5)` for a tuple with one member. It needs a comma: `(5,)`.
? Which comes first when Python sorts `(2, "b")` and `(2, "a")`?
= `(2, "a")`. The first members are equal, so the second ones decide.

=== 12 | Text analysis and generation
## In a nutshell
Break a text into words, count them, and look at which word follows which. That is enough to describe a text and even to imitate it.

## Think of it like this
You can often guess the end of a friend's sentence, because you have heard them speak so often. A program does the same by counting.

## Worked example: clean words
```run
text = "Rain, rain! Go away; rain."
words = [w.strip(",.;!").lower() for w in text.split()]
print(words)
print(len(words), len(set(words)))
```

Clean before you count. Otherwise `Rain,` and `rain` are two different words.

## Worked example: which words come next?
```run
words = "the cat saw the dog and the cat ran".split()
follows = {}
for a, b in zip(words, words[1:]):
    follows.setdefault(a, []).append(b)
print(follows["the"])
print(follows["cat"])
```

`cat` appears twice after `the`, so it is the more likely choice.

## Worked example: write a new sentence
```run
from random import Random

follows = {"the": ["cat", "dog"], "cat": ["ran"], "dog": ["slept"]}
chance = Random(1)
word, sentence = "the", ["the"]
while word in follows:
    word = chance.choice(follows[word])
    sentence.append(word)
print(" ".join(sentence))
```

The loop stops when a word has no known follower. The number 1 makes the choices the same each time.

! Splitting with `split(" ")`. Two spaces in a row then create an empty word. `split()` handles them.
? A text has 100 words and 60 different ones. What do the other 40 tell you?
= They are repeats of words that were already used.

=== 13 | Files and databases
## In a nutshell
Variables disappear when a program ends. Files keep the data for next time.

## Think of it like this
Variables are what you hold in your head. A file is your notebook. JSON and CSV are two tidy ways to write in it, so that other people can read it.

## Worked example: write, then read
```run
from pathlib import Path

path = Path("chapter13_notes.txt")
path.write_text("first line\nsecond line\n", encoding="utf-8")
for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
    print(number, line)
```

## Worked example: keep a dictionary
```run
import json
from pathlib import Path

path = Path("chapter13_budget.json")
path.write_text(json.dumps({"limit": 500, "spent": [35, 20]}), encoding="utf-8")
data = json.loads(path.read_text(encoding="utf-8"))
print(data["limit"] - sum(data["spent"]))
```

The numbers come back as numbers, ready to use.

## Worked example: a file that is not there yet
```run
from pathlib import Path

def load(name):
    try:
        return Path(name).read_text(encoding="utf-8")
    except FileNotFoundError:
        return ""

print(repr(load("chapter13_missing.txt")))
```

! Opening an important file with mode `w` to look at it. The mode empties the file at once.
? Why write `encoding="utf-8"` each time?
= So that names in Arabic and other alphabets are read correctly on every computer.

=== 14 | Classes and functions
## In a nutshell
A class is a design for your own kind of value. An object is one thing made from that design.

## Think of it like this
The class is the drawing of a house. Each house built from it is an object, with its own address and its own colour.

## Worked example: put related facts together
```run
class Book:
    """A book in a shop."""

def make_book(title, price):
    book = Book()
    book.title = title
    book.price = price
    return book

b = make_book("Atlas", 60)
print(b.title, b.price)
```

One object replaces two loose variables that you would have to keep together yourself.

## Worked example: change it, or make a new one
```run
from copy import copy

class Book:
    """A book in a shop."""

def discounted(book, amount):
    new = copy(book)
    new.price = book.price - amount
    return new

b = Book()
b.price = 60
sale = discounted(b, 15)
print(b.price, sale.price)
```

A function that leaves its input alone is called a pure function. It is easier to trust.

## Worked example: a function that changes its input
```run
class Clock:
    """A time in hours."""

def advance(clock, hours):
    clock.hour = (clock.hour + hours) % 24

c = Clock()
c.hour = 22
advance(c, 5)
print(c.hour)
```

! Setting an attribute on the class instead of the object. `Book.price = 60` changes the design, and every book is affected.
? Two objects have the same attributes. Is `a == b` true?
= Not by default. Python compares whether they are the same object.

=== 15 | Classes and methods
## In a nutshell
A method is a function that lives inside a class. The object before the dot becomes `self`.

## Think of it like this
A remote control belongs to one television. When you press volume up, you do not say which television. `self` is that television.

## Worked example: from function to method
```run
class Wallet:
    def __init__(self, amount=0):
        self.amount = amount

    def pay(self, price):
        self.amount -= price

w = Wallet(100)
w.pay(30)
print(w.amount)
```

`w.pay(30)` means the same as `Wallet.pay(w, 30)`. That is why the method needs `self`.

## Worked example: how it looks when printed
```run
class Song:
    def __init__(self, title, seconds):
        self.title = title
        self.seconds = seconds

    def __str__(self):
        return f"{self.title} ({self.seconds // 60}:{self.seconds % 60:02d})"

print(Song("Sunrise", 185))
```

## Worked example: teach it to use the plus sign
```run
class Money:
    def __init__(self, amount):
        self.amount = amount

    def __add__(self, other):
        return Money(self.amount + other.amount)

print((Money(5) + Money(7)).amount)
```

! Forgetting `self` in the method header. Python then complains that the method takes 0 positional arguments but 1 was given.
? When does `__init__` run?
= Each time you create an object, straight after it is made.

=== 16 | Classes and objects
## In a nutshell
Objects can hold other objects. Large things are built from small ones, and you must know whether two names share the same part.

## Think of it like this
A car has an engine, and the engine has a serial number. Two cars may have equal engines. They cannot have the same engine.

## Worked example: an object inside an object
```run
class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

class Room:
    def __init__(self, corner, width, height):
        self.corner = corner
        self.width = width
        self.height = height

    def center(self):
        return self.corner.x + self.width / 2, self.corner.y + self.height / 2

print(Room(Point(2, 1), 6, 4).center())
```

## Worked example: equal or the same?
```run
class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __eq__(self, other):
        return (self.x, self.y) == (other.x, other.y)

a = Point(1, 2)
b = Point(1, 2)
c = a
print(a == b, a is b, a is c)
```

`==` now asks whether the values match. `is` asks whether it is one and the same object.

## Worked example: the same call for different shapes
```run
class Square:
    def __init__(self, side):
        self.side = side

    def area(self):
        return self.side ** 2

class Strip:
    def __init__(self, length):
        self.length = length

    def area(self):
        return self.length

print(sum(shape.area() for shape in [Square(3), Strip(5)]))
```

The loop does not ask what each shape is. It only needs `area`.

! Copying a room with `copy` and then moving its corner. The copy is shallow, so both rooms share one corner. Use `deepcopy`.
? `a is b` is True. Can `a == b` be False?
= Normally no. If both names mean one object, it equals itself.

=== 17 | Inheritance
## In a nutshell
A class can be built on another class. It gets everything the parent has and changes only what is different.

## Think of it like this
Every phone can make calls. A smartphone is a phone that can also run apps. You do not explain calling again for each new model.

## Worked example: add something new
```run
class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def pay(self):
        return self.salary

class Manager(Employee):
    def __init__(self, name, salary, bonus):
        super().__init__(name, salary)
        self.bonus = bonus

    def pay(self):
        return super().pay() + self.bonus

for person in [Employee("Omar", 4000), Manager("Mona", 5000, 800)]:
    print(person.name, person.pay())
```

`super()` means: do what the parent does first.

## Worked example: a family of checks
```run
class Rule:
    def ok(self, text):
        return True

class MinLength(Rule):
    def __init__(self, size):
        self.size = size

    def ok(self, text):
        return len(text) >= self.size

class HasDigit(Rule):
    def ok(self, text):
        return any(ch.isdigit() for ch in text)

rules = [MinLength(8), HasDigit()]
print(all(r.ok("python2026") for r in rules), all(r.ok("python") for r in rules))
```

## Worked example: has a, or is a?
```run
class Engine:
    def start(self):
        return "Engine on"

class Car:
    def __init__(self):
        self.engine = Engine()

    def start(self):
        return self.engine.start() + ", ready to drive"

print(Car().start())
```

A car is not a kind of engine. It has one. In that case, store an object and do not inherit.

! Writing a new `__init__` in the child and forgetting `super().__init__(...)`. The parent's attributes are then missing.
? A class `Dog` inherits from `Animal`. Is every animal a dog?
= No. Every dog is an animal. It does not work the other way.

=== 18 | Python extras
## In a nutshell
Python has short forms for common jobs. They make code clearer once you already know the long form.

## Think of it like this
First you learn to walk to the station. Later you learn the shortcut through the park. The shortcut only helps if you know where the station is.

## Worked example: a loop in one line
```run
marks = [45, 82, 67]
long_way = []
for m in marks:
    if m >= 50:
        long_way.append(m + 5)
short_way = [m + 5 for m in marks if m >= 50]
print(long_way == short_way, short_way)
```

## Worked example: any and all
```run
form = {"name": "Mona", "email": "", "city": "Dubai"}
print(all(form.values()), any(form.values()))
print([field for field, value in form.items() if not value])
```

An empty string counts as false, so `all` finds that something is missing. The last line says what.

## Worked example: as many arguments as you like
```run
def total(*prices, discount=0):
    return sum(prices) - discount

print(total(10, 20, 30), total(10, 20, discount=5))
```

The star collects the values in a tuple. `discount` must then be given by name.

! Squeezing a whole program into one line. If you have to read it twice, write the loop.
? What does `[x for x in "a1b2" if x.isdigit()]` give?
= `['1', '2']`. The members are still text.

=== 19 | Final thoughts
## In a nutshell
You now know enough to build things. The next step is not another course. It is a small project that you care about.

## Think of it like this
Nobody learns to swim by reading about water. Choose a shallow pool: a project you can finish in a weekend.

## Worked example: start with the smallest useful version
```run
def add(tasks, text):
    return tasks + [{"text": text, "done": False}]

def finish(tasks, position):
    return [dict(t, done=True) if i == position else t for i, t in enumerate(tasks)]

def show(tasks):
    return ["[x] " + t["text"] if t["done"] else "[ ] " + t["text"] for t in tasks]

tasks = add(add([], "Learn functions"), "Build a project")
print("\n".join(show(finish(tasks, 0))))
```

It has no menu, no file and no colours. It works, and you can add one feature at a time.

## Worked example: protect what already works
```run
def split_bill(total, people):
    if people < 1:
        raise ValueError("At least one person")
    return round(total / people, 2)

assert split_bill(100, 4) == 25
assert split_bill(10, 3) == 3.33
print("Safe to change")
```

## Worked example: a plan you can follow
```run
plan = {"Week 1": "smallest version", "Week 2": "save to a file", "Week 3": "tests and README"}
for week, goal in plan.items():
    print(week + ":", goal)
```

! Starting with a huge idea. Most people stop before the first result. Finish something small, and then make it bigger.
? What should your first version be able to do?
= One useful thing, from start to finish.

=== P-1 | Sorting your way with key | 9 | Go further: Beginner+ | 15 | 14 | howto/sorting, https://www.fluentpython.com/ | go-further/01_sorting_with_key
## In a nutshell
`sorted` puts items in order. `key` tells it what to look at.

## Think of it like this
A teacher can line up the same class by height, by name or by birthday. The students do not change. Only the question does. `key` is that question.

```run
words = ["banana", "fig", "kiwi"]
print(sorted(words))
print(sorted(words, key=len))
print(sorted(words, key=len, reverse=True))
```

`key=len` means: for each word, use its length to decide the order. Write `len` without brackets, because you are handing over the function and not calling it.

## Sorting records
```run
marks = [("Mona", 82), ("Omar", 75), ("Lina", 91)]
print(sorted(marks, key=lambda row: row[1], reverse=True))
print(max(marks, key=lambda row: row[1]))
```

`lambda row: row[1]` is a tiny function without a name. It receives a row and gives back its second part. `min` and `max` accept `key` too.

## Two rules at once
```run
people = [("Omar", 20), ("Ana", 25), ("Mona", 20)]
print(sorted(people, key=lambda p: (p[1], p[0])))
```

The tuple says: compare ages first, and use the name if the ages are equal.

! Writing `key=len()`. The brackets call the function at once, without a word to measure, and raise a TypeError.
? How would you sort names without caring about capital letters?
= `sorted(names, key=str.lower)`. The names themselves are not changed.

=== P-2 | Unpacking and named tuples | 11 | Go further: Beginner+ | 15 | 15 | tutorial/datastructures, library/collections, https://www.fluentpython.com/ | go-further/02_unpacking
## In a nutshell
Unpacking puts the parts of a list or tuple into separate names. A star collects everything that is left over.

## Think of it like this
You open a shopping bag. The milk goes in the fridge, the bread goes in the box, and everything else goes on the table. The star is the table.

```run
first, *rest = [90, 75, 60, 40]
print(first, rest)

*early, last = ["Mon", "Tue", "Wed"]
print(early, last)
```

The starred name is always a list, and it may be empty.

## Ignoring parts you do not need
```run
name, _, city = ("Mona", 23, "Dubai")
print(name, city)
```

An underscore is a normal name. Programmers use it to say: I do not need this one.

## Tuples whose parts have names
What does `row[2]` mean? You have to remember. A named tuple lets you write the meaning.

```run
from collections import namedtuple

Student = namedtuple("Student", "name age city")
s = Student("Mona", 23, "Dubai")
print(s.city, s[2])
print(s)
```

It still works as an ordinary tuple, so it cannot be changed by accident.

! Having too few names. `a, b = [1, 2, 3]` raises a ValueError. Write `a, *b` if the length can vary.
? After `a, *b = [5]`, what is `b`?
= An empty list. There was nothing left to collect.

=== P-3 | Clear choices with match | 5 | Go further: Beginner+ | 15 | 8 | tutorial/controlflow, https://www.fluentpython.com/ | go-further/03_match
## In a nutshell
`match` compares one value with several patterns and runs the first that fits. It is a tidy replacement for a long chain of `elif`. It needs Python 3.10 or newer.

## Think of it like this
A post office sorts by the shape of the label: local letters here, parcels there, and anything unclear in the last tray.

```run
def reply(choice):
    match choice:
        case "a":
            return "Add an item"
        case "d" | "x":
            return "Delete an item"
        case _:
            return "Unknown choice"

print(reply("a"), reply("x"), reply("?"), sep=" / ")
```

- `|` means or.
- `_` matches anything, so put it last. It does the job of `else`.

## It can also look inside
This is where `match` is better than `elif`. It checks the shape of a list and names the parts in one step.

```run
def run(command):
    match command.split():
        case ["go", place]:
            return "Walking to " + place
        case ["take", *things]:
            return f"Taking {len(things)} things"
        case []:
            return "Say something"
        case _:
            return "I do not understand"

for text in ["go market", "take pen ink cup", "", "sing"]:
    print(run(text))
```

! Writing `case total:` in the hope of comparing with a variable called total. A plain name matches everything and stores the value. Compare with an `if` instead.
? What happens if no case matches and there is no `case _`?
= Nothing. Python moves on to the line after the match block.

=== P-4 | Smarter dictionaries | 10 | Go further: Beginner+ | 20 | 17 | tutorial/datastructures, library/collections, https://www.fluentpython.com/ | go-further/04_smarter_dictionaries
## In a nutshell
You can build a dictionary in one line, and you can let Python create missing entries for you.

## Think of it like this
You are sorting post into named trays. With a normal dictionary, you must check whether a tray exists before you use it. A `defaultdict` puts out a new tray whenever a new name appears.

## Build it in one line
```run
prices = {"pen": 2, "ink": 12, "cup": 8}
print({name: price * 2 for name, price in prices.items()})
print({name: price for name, price in prices.items() if price > 5})
```

Read it as: this key and this value, for every pair, if the test is true.

## Grouping, three ways
```run
from collections import defaultdict

words = ["ant", "bee", "ape", "bat"]

plain = {}
for w in words:
    if w[0] not in plain:
        plain[w[0]] = []
    plain[w[0]].append(w)

short = {}
for w in words:
    short.setdefault(w[0], []).append(w)

auto = defaultdict(list)
for w in words:
    auto[w[0]].append(w)

print(plain)
print(plain == short == auto)
```

All three do the same job. Start with the first until it feels natural, then use `defaultdict` when you group a lot.

## Counting
```run
from collections import Counter

votes = Counter(["tea", "coffee", "tea", "tea"])
print(votes["tea"], votes["water"])
print(votes.most_common(1))
```

! Looking up a missing key in a `defaultdict` just to check it. The lookup itself creates the entry. Use `in` to check.
? What does `defaultdict(int)` give for a key it has not seen?
= 0, because `int()` returns 0. That makes it handy for counting.

=== P-5 | Type hints: labels for your functions | 6 | Go further: Beginner+ | 15 | 22 | library/typing, https://www.fluentpython.com/ | go-further/05_type_hints
## In a nutshell
A type hint is a note that says what kind of value a function expects and what it gives back. Python does not enforce it.

## Think of it like this
A label on a jar says sugar. It helps everyone in the kitchen, but it cannot stop you from putting salt in the jar.

```run
def total(price: float, count: int = 1) -> float:
    return price * count

print(total(2.5, 4))
```

- `price: float` means that price should be a decimal number.
- `-> float` means that the function returns one.

## Hints for collections
```run
def longest(names: list[str]) -> str | None:
    if not names:
        return None
    return max(names, key=len)

print(longest(["Mona", "Al"]), longest([]))
```

`list[str]` is a list of text. `str | None` means text or nothing, which warns the reader to handle the empty case.

## They really are only notes
```run
def double(n: int) -> int:
    return n * 2

print(double("ha"))
```

Python ran it without complaint. Your editor is what reads the hints. VS Code uses them to suggest methods and can warn you about a mismatch before you run the program.

! Expecting a hint to convert or check a value. `age: int` does not turn text from `input()` into a number.
? When are hints worth adding?
= On functions that other people, or you in six months, will call. A ten-line practice script does not need them.

=== P-6 | Generators: one item at a time | 7 | Go further: Intermediate | 20 | 9 | tutorial/classes, https://www.fluentpython.com/ | go-further/06_generators
## In a nutshell
A generator produces values one by one, only when you ask. It does not build the whole list first.

## Think of it like this
You can cook fifty pancakes and then serve them, or you can make each one when somebody asks. The second way needs only one plate.

```run
def countdown(n):
    while n > 0:
        yield n
        n -= 1

for number in countdown(3):
    print(number)
```

`yield` hands over a value and pauses the function. The next request continues from the same place, with the variables as they were.

## Watch it pause
```run
def steps():
    print("start")
    yield 1
    print("middle")
    yield 2

s = steps()
print("nothing has run yet")
print(next(s))
print(next(s))
```

## The short form
```run
prices = [3, 8, 12]
print(sum(p * 2 for p in prices))
print(next((p for p in prices if p > 5), None))
```

The first line adds the numbers without storing a second list. The second finds the first match and stops looking.

## When it helps
Use a generator to read a very large file line by line, or when you may not need all the results. For a short list that you use several times, a normal list is simpler.

! Using a generator twice. Once it is finished, it is empty, and a second loop does nothing.
? What does `list(countdown(3))` give?
= `[3, 2, 1]`. `list` keeps asking until the generator ends.

=== P-7 | Text and bytes, with Arabic examples | 13 | Go further: Intermediate | 15 | 5 | howto/unicode, https://www.fluentpython.com/ | go-further/07_text_and_bytes
## In a nutshell
People read characters. Computers store bytes, which are numbers from 0 to 255. An encoding is the dictionary that translates between them. Use UTF-8.

## Think of it like this
A message in Morse code only makes sense if both people use the same code book. Use the wrong book and you get nonsense, even though the message arrived perfectly.

```run
word = "منى"
data = word.encode("utf-8")
print(len(word), len(data))
print(data.decode("utf-8") == word)
print("cat".encode("utf-8"))
```

Three Arabic letters need six bytes. English letters need one each. The `b` in front of the last result tells you that it is bytes and not text.

## Using the wrong code book
```run
data = "café".encode("utf-8")
print(data.decode("latin-1"))
```

If you have ever seen a name such as "JosÃ©" on a website, this is what happened.

## When decoding is impossible
```error
b"\xff\xfe".decode("utf-8")
```

## What to do in practice
- Write `encoding="utf-8"` every time you open a text file.
- If an Excel file shows strange Arabic letters, save the CSV with `encoding="utf-8-sig"`. Excel then recognises it.
- Convert to text as soon as data arrives, work with text, and convert back only when you save.

! Repairing broken text by deleting the strange characters. The file is usually fine. It was read with the wrong encoding.
? Why can `len(text)` differ from the size of the file?
= `len` counts characters. The file size counts bytes, and many characters need more than one.

=== P-8 | Dataclasses and friendlier objects | 15 | Go further: Intermediate | 25 | 33 | library/dataclasses, https://www.fluentpython.com/ | go-further/08_dataclasses
## In a nutshell
Most small classes just hold a few values. `@dataclass` writes the boring parts for you.

## Think of it like this
You can draw a registration form by hand each time, or you can list the fields and have the form printed. The result is the same.

## By hand
```run
class Item:
    def __init__(self, name, price):
        self.name = name
        self.price = price

print(Item("pen", 2) == Item("pen", 2))
```

Two pens with the same details are not equal, because Python compares the objects and not their contents.

## With a dataclass
```run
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
```

You listed the fields once. Python supplied the constructor, a readable display and a sensible comparison.

## What it wrote for you
You can write these yourself in any class:

```run
class Coin:
    def __init__(self, value):
        self.value = value

    def __repr__(self):
        return f"Coin({self.value})"

    def __eq__(self, other):
        return isinstance(other, Coin) and self.value == other.value

print([Coin(1), Coin(5)], Coin(1) == Coin(1))
```

`__repr__` decides how the object is shown. `__eq__` decides what equal means.

## A value that is worked out: property
```run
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
```

You read `r.area` without brackets, like a stored value. It is calculated each time, so it is never out of date.

! Writing `items: list = []` in a dataclass. Python refuses it, because all objects would share one list. Use `field(default_factory=list)`.
? When is a normal class better than a dataclass?
= When the object is mostly about behaviour, or when creating it needs real work.

=== P-9 | Make your objects work with len and for | 16 | Go further: Intermediate | 20 | 32 | tutorial/classes, https://www.fluentpython.com/ | go-further/09_python_friendly_objects
## In a nutshell
When you write `len(x)`, Python looks for a method called `__len__` in the object. Write that method, and `len` works with your class too.

## Think of it like this
Any lamp works in your house if it has the right plug. The socket does not care who made it. `len()`, `x[0]` and `for` are sockets. The special methods are plugs.

```run
class Playlist:
    def __init__(self, songs):
        self.songs = list(songs)

    def __len__(self):
        return len(self.songs)

    def __getitem__(self, position):
        return self.songs[position]

mix = Playlist(["One", "Two", "Three"])
print(len(mix))
print(mix[0], mix[-1])
for song in mix:
    print(song)
print("Two" in mix)
```

You wrote two methods and got five features: length, positions, negative positions, `for` loops and `in`. This idea is at the heart of *Fluent Python*: follow Python's rules and your objects feel built in.

## Other useful plugs
- `__str__` is used by `print`.
- `__eq__` is used by `==`.
- `__add__` is used by `+`.
- `__contains__` is used by `in`, if you want a faster check.

## Do not call them yourself
Write `len(mix)`, not `mix.__len__()`. Python calls the special method for you.

! Inventing your own names with double underscores. They are reserved for Python. Use ordinary names for your own methods.
? Why does `for` work here although you did not write a method for looping?
= Python asks for `mix[0]`, `mix[1]` and so on, until it gets an IndexError.

=== P-10 | Decorators: wrap a function | 18 | Go further: Intermediate | 25 | 21 | glossary, https://www.fluentpython.com/ | go-further/10_decorators
## In a nutshell
A decorator adds something before or after a function without changing the function itself.

## Think of it like this
Gift wrapping does not change the present. It adds a layer around it. You can wrap any present in the same paper.

## Step 1: functions can be passed around
```run
def greet(name):
    return "Hello " + name

say = greet
print(say("Mona"))
```

There are no brackets after `greet`. `say` is now another name for the same function.

## Step 2: build the wrapping
```run
def loud(function):
    def wrapper(name):
        return function(name).upper() + "!"
    return wrapper

def greet(name):
    return "Hello " + name

greet = loud(greet)
print(greet("Mona"))
```

`loud` receives a function and returns a new one that calls it. The new one remembers the original. That is the closure from the scope module.

## Step 3: the @ sign is a shortcut
```run
def loud(function):
    def wrapper(name):
        return function(name).upper() + "!"
    return wrapper

@loud
def greet(name):
    return "Hello " + name

print(greet("Mona"))
```

`@loud` means exactly the same as `greet = loud(greet)`.

## A useful one: remember past answers
```run
from functools import cache

@cache
def slow_square(n):
    print("working on", n)
    return n * n

print(slow_square(4))
print(slow_square(4))
```

The second call does not run the function again. Python remembered the answer.

## Working with any function
```run
from functools import wraps

def announce(function):
    @wraps(function)
    def wrapper(*args, **kwargs):
        print("calling", function.__name__)
        return function(*args, **kwargs)
    return wrapper

@announce
def add(a, b):
    return a + b

print(add(2, 3))
```

`*args` and `**kwargs` pass on whatever was given. `@wraps` keeps the original name of the function.

! Forgetting to return the wrapper. The decorated name then becomes `None`, and calling it raises a TypeError.
? Where have you already seen the @ sign in this course?
= In `@dataclass` and `@property`. Both are decorators that come with Python.

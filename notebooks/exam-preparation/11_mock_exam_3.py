# # Mock examination 3: Comprehensive Python Final Examination
# **Ahmed Salama | Python Fundamentals & Applied Projects**
#
# Student notebook. Save a copy in Drive before you start.
#
# Files created here are temporary. Download anything you want to keep. Use invented data only.

# ## Learning objectives
# - Complete the paper in 120 minutes.
# - Total: 100 marks.
# - This is an original practice paper. It is not an official university paper.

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

# ## Multiple choice (10 marks)
#
# ### M3-01. What is printed?
# Challenging / 1 marks / about 1 minutes / Variables and assignment
#
# ```python
# a = 3
# b = a
# a = a + 1
# print(a, b)
# ```
#
# A. `4 4`  
# B. `4 3`  
# C. `3 3`  
# D. `3 4`  

# %%
answer = ''  # A, B, C or D

# ### M3-02. What is printed?
# Challenging / 1 marks / about 1 minutes / Strings and string manipulation
#
# ```python
# print("-".join("a b c".split()))
# ```
#
# A. `a b c`  
# B. `a-b-c`  
# C. `-a-b-c`  
# D. `abc`  

# %%
answer = ''  # A, B, C or D

# ### M3-03. Which exception does int("3.0") raise?
# Challenging / 1 marks / about 1 minutes / Exceptions
#
# A. `TypeError`  
# B. `ValueError`  
# C. `SyntaxError`  
# D. `No exception`  

# %%
answer = ''  # A, B, C or D

# ### M3-04. When does the else block of a try statement run?
# Challenging / 1 marks / about 1 minutes / Try and except
#
# A. `After every exception`  
# B. `Only when no exception occurred`  
# C. `Only when an exception was handled`  
# D. `Always`  

# %%
answer = ''  # A, B, C or D

# ### M3-05. A file already holds data and must be kept. Which mode adds new lines at the end?
# Challenging / 1 marks / about 1 minutes / Reading and writing files
#
# A. `w`  
# B. `r`  
# C. `a`  
# D. `x`  

# %%
answer = ''  # A, B, C or D

# ### M3-06. What happens when an assert condition is true?
# Challenging / 1 marks / about 1 minutes / Testing and assertions
#
# A. `True is printed`  
# B. `Nothing, and the program continues`  
# C. `The program ends`  
# D. `An AssertionError is raised`  

# %%
answer = ''  # A, B, C or D

# ### M3-07. A program runs without an error message and prints the wrong total. What kind of error is it?
# Challenging / 1 marks / about 1 minutes / Debugging
#
# A. `Syntax error`  
# B. `Runtime error`  
# C. `Logical error`  
# D. `NameError`  

# %%
answer = ''  # A, B, C or D

# ### M3-08. Inside a method, what does self refer to?
# Challenging / 1 marks / about 1 minutes / Self
#
# A. `The class`  
# B. `The object the method was called on`  
# C. `The module`  
# D. `The first argument written in the call`  

# %%
answer = ''  # A, B, C or D

# ### M3-09. When does __init__ run?
# Challenging / 1 marks / about 1 minutes / Constructors
#
# A. `When the class is defined`  
# B. `Each time an object is created`  
# C. `When an attribute is read`  
# D. `When the program ends`  

# %%
answer = ''  # A, B, C or D

# ### M3-10. What must every recursive function have to finish?
# Challenging / 1 marks / about 1 minutes / Recursion
#
# A. `A loop`  
# B. `A global variable`  
# C. `A base case that is reached`  
# D. `Two parameters`  

# %%
answer = ''  # A, B, C or D

# ## Predict the output (15 marks)
#
# ### M3-11. Search with a flag
# Challenging / 3 marks / about 4 minutes / Break and continue
#
# Write exactly what this program prints.
#
# ```python
# rows = [[4, 7], [9, 2], [6, 6]]
# for r, row in enumerate(rows):
#     for n in row:
#         if n > 8:
#             print('row', r)
#             break
#     else:
#         print('none in', r)
# ```

# %%
# Write your prediction as comments first.
# Then paste the program below and compare.


# ### M3-12. A path through try
# Challenging / 3 marks / about 4 minutes / Try and except
#
# Write exactly what this program prints.
#
# ```python
# def test(x):
#     try:
#         value = 12 // x
#     except ZeroDivisionError:
#         return 'zero'
#     else:
#         return value
#     finally:
#         print('done', x)
# print(test(5))
# print(test(0))
# ```

# %%
# Write your prediction as comments first.
# Then paste the program below and compare.


# ### M3-13. Class and instance data
# Challenging / 3 marks / about 4 minutes / Attributes and methods
#
# Write exactly what this program prints.
#
# ```python
# class Lamp:
#     count = 0
#
#     def __init__(self, room):
#         self.room = room
#         self.on = False
#         Lamp.count += 1
#
#     def press(self):
#         self.on = not self.on
#         return self.on
# a = Lamp('hall')
# b = Lamp('study')
# a.press()
# print(a.on, b.on, a.press(), Lamp.count)
# ```

# %%
# Write your prediction as comments first.
# Then paste the program below and compare.


# ### M3-14. Unwinding the calls
# Challenging / 3 marks / about 4 minutes / Recursion
#
# Write exactly what this program prints.
#
# ```python
# def show(s):
#     if len(s) > 1:
#         show(s[1:])
#     print(s[0], end='')
# show('abc')
# print()
# ```

# %%
# Write your prediction as comments first.
# Then paste the program below and compare.


# ### M3-15. Copies and references
# Challenging / 3 marks / about 4 minutes / Mutability and immutability
#
# Write exactly what this program prints.
#
# ```python
# grid = [[1], [2]]
# copy = grid[:]
# copy[0].append(5)
# copy[1] = [7]
# print(grid)
# print(copy)
# ```

# %%
# Write your prediction as comments first.
# Then paste the program below and compare.


# ## Error identification and correction (15 marks)
#
# ### M3-16. Print the area of a room
# Challenging / 3 marks / about 4 minutes / Self
#
# Name the faulty line and the kind of error, then correct the program. Goal: print the area of a room.
#
# ```python
# class Room:
#     def __init__(self, w, h):
#         w = w
#         self.h = h
#     def area(self):
#         return self.w * self.h
# print(Room(3, 4).area())
# ```
#
# Expected output:
#
# ```text
# 12
# ```

# %%
# Line number:
# Kind of error (syntax, runtime or logical):
# Cause:

# Corrected program:


# ### M3-17. Print 5, 4, 3, 2, 1
# Challenging / 3 marks / about 4 minutes / While loops
#
# Name the faulty line and the kind of error, then correct the program. Goal: print 5, 4, 3, 2, 1.
#
# ```python
# n = 5
# while n > 0:
#     print(n)
#     n = -1
# ```
#
# Expected output:
#
# ```text
# 5
# 4
# 3
# 2
# 1
# ```

# %%
# Line number:
# Kind of error (syntax, runtime or logical):
# Cause:

# Corrected program:


# ### M3-18. Save two names on separate lines
# Challenging / 3 marks / about 4 minutes / Reading and writing files
#
# Name the faulty line and the kind of error, then correct the program. Goal: save two names on separate lines.
#
# ```python
# names = ["Ali", "Sara"]
# with open("n.txt", "w", encoding="utf-8") as f:
#     for name in names:
#         f.write(name)
# with open("n.txt", encoding="utf-8") as f:
#     print(len(f.readlines()))
# ```
#
# Expected output:
#
# ```text
# 2
# ```

# %%
# Line number:
# Kind of error (syntax, runtime or logical):
# Cause:

# Corrected program:


# ### M3-19. Add bonus points to a score
# Challenging / 3 marks / about 4 minutes / Local and global scope
#
# Name the faulty line and the kind of error, then correct the program. Goal: add bonus points to a score.
#
# ```python
# score = 10
# def bonus(points):
#     return scores + points
# print(bonus(5))
# ```
#
# Expected output:
#
# ```text
# 15
# ```

# %%
# Line number:
# Kind of error (syntax, runtime or logical):
# Cause:

# Corrected program:


# ### M3-20. Print the last three letters
# Challenging / 3 marks / about 4 minutes / Indexing and slicing
#
# Name the faulty line and the kind of error, then correct the program. Goal: print the last three letters.
#
# ```python
# word = "picture"
# print(word[3:])
# ```
#
# Expected output:
#
# ```text
# ure
# ```

# %%
# Line number:
# Kind of error (syntax, runtime or logical):
# Cause:

# Corrected program:


# ## Complete the code (10 marks)
#
# ### M3-21. Report a missing key without stopping
# Challenging / 2 marks / about 2 minutes / Try and except
#
# Replace the blank so that the program does this: report a missing key without stopping.
#
# ```python
# marks = {"Ali": 70}
# try:
#     print(marks["Sara"])
# ____
#     print("absent")
# ```
#
# Expected output:
#
# ```text
# absent
# ```

# %%
# Completed program:


# ### M3-22. Build a list of the names in capitals, leaving out empty strings
# Challenging / 2 marks / about 2 minutes / List comprehensions
#
# Replace the blank so that the program does this: build a list of the names in capitals, leaving out empty strings.
#
# ```python
# names = ["ali", "", "sara"]
# print([____])
# ```
#
# Expected output:
#
# ```text
# ['ALI', 'SARA']
# ```

# %%
# Completed program:


# ### M3-23. Give every account a starting balance of 0 unless another is supplied
# Challenging / 2 marks / about 2 minutes / Constructors
#
# Replace the blank so that the program does this: give every account a starting balance of 0 unless another is supplied.
#
# ```python
# class Account:
#     ____
#         self.balance = balance
# print(Account().balance, Account(50).balance)
# ```
#
# Expected output:
#
# ```text
# 0 50
# ```

# %%
# Completed program:


# ### M3-24. Read a file and count its lines
# Challenging / 2 marks / about 2 minutes / Reading and writing files
#
# Replace the blank so that the program does this: read a file and count its lines.
#
# ```python
# with open("log.txt", "w", encoding="utf-8") as f:
#     f.write("a\nb\nc\n")
# with open("log.txt", encoding="utf-8") as f:
#     print(____)
# ```
#
# Expected output:
#
# ```text
# 3
# ```

# %%
# Completed program:


# ### M3-25. Return the number of digits recursively
# Challenging / 2 marks / about 2 minutes / Recursion
#
# Replace the blank so that the program does this: return the number of digits recursively.
#
# ```python
# def digits(n):
#     if n < 10:
#         return 1
#     return ____
# print(digits(5072))
# ```
#
# Expected output:
#
# ```text
# 4
# ```

# %%
# Completed program:


# ## Independent function writing (15 marks)
#
# ### M3-26. Return the median of a list of numbers without changing the list
# Challenging / 5 marks / about 6 minutes / Lists
#
# Return the median of a list of numbers without changing the list. For an even number of values, return the mean of the two middle ones. Return None for an empty list.
#
# Signature: `median(values)`
#
# Argument types in the tests: list. Return the result and do not print it.
#
# Sample results:
# - `median([5, 1, 3])` returns `3`
# - `median([4, 1, 3, 2])` returns `2.5`

# %%
def median(values):
    pass

# %%
check([
    ('median([5, 1, 3])', 3),
    ('median([4, 1, 3, 2])', 2.5),
    ('median([])', None),
    ('median([7])', 7),
])

# ### M3-27. A dictionary maps students to lists of marks
# Challenging / 5 marks / about 6 minutes / Dictionaries
#
# A dictionary maps students to lists of marks. Return a dictionary with the average of each student, rounded to 1 decimal. Leave out students with no marks.
#
# Signature: `averages(marks)`
#
# Argument types in the tests: dict. Return the result and do not print it.
#
# Sample results:
# - `averages({'Ali': [70, 81], 'Sara': []})` returns `{'Ali': 75.5}`
# - `averages({})` returns `{}`

# %%
def averages(marks):
    pass

# %%
check([
    ("averages({'Ali': [70, 81], 'Sara': []})", {'Ali': 75.5}),
    ('averages({})', {}),
    ("averages({'B': [100]})", {'B': 100.0}),
    ("averages({'C': [1, 1, 2]})", {'C': 1.3}),
])

# ### M3-28. A valid password has at least 8 characters, a digit, a capital letter and no spaces
# Challenging / 5 marks / about 6 minutes / Strings and string manipulation
#
# A valid password has at least 8 characters, a digit, a capital letter and no spaces. Return a list of the broken rules in this order, using the words length, digit, capital and space.
#
# Signature: `check_password(text)`
#
# Argument types in the tests: str. Return the result and do not print it.
#
# Sample results:
# - `check_password('Secret99')` returns `[]`
# - `check_password('short')` returns `['length', 'digit', 'capital']`

# %%
def check_password(text):
    pass

# %%
check([
    ("check_password('Secret99')", []),
    ("check_password('short')", ['length', 'digit', 'capital']),
    ("check_password('long enough 1')", ['capital', 'space']),
    ("check_password('')", ['length', 'digit', 'capital']),
    ("check_password('ALLCAPS123')", []),
])

# ## Files and exceptions (10 marks)
#
# ### M3-29. The text of a file has one record on each line in the form name,amount
# Challenging / 5 marks / about 6 minutes / Reading and writing files
#
# The text of a file has one record on each line in the form name,amount. Return a tuple with the total of the valid amounts and a list of the line numbers that could not be read. Ignore blank lines but count them in the numbering.
#
# Signature: `load_amounts(text)`
#
# Argument types in the tests: str. Return the result and do not print it.
#
# Sample results:
# - `load_amounts('bus,3.5\ntea,2')` returns `(5.5, [])`
# - `load_amounts('a,1\n\nbad\nb,x\nc,2')` returns `(3.0, [3, 4])`

# %%
def load_amounts(text):
    pass

# %%
check([
    ("load_amounts('bus,3.5\\ntea,2')", (5.5, [])),
    ("load_amounts('a,1\\n\\nbad\\nb,x\\nc,2')", (3.0, [3, 4])),
    ("load_amounts('')", (0.0, [])),
    ("load_amounts('a,b,c')", (0.0, [1])),
])

# ### M3-30. Return the setting "volume" from JSON text as an int from 0 to 10
# Challenging / 5 marks / about 6 minutes / Exceptions
#
# Return the setting "volume" from JSON text as an int from 0 to 10. Return 5 if the text is not valid JSON, is not an object, has no volume, or the value is outside the range or not an int.
#
# Signature: `volume(text)`
#
# Argument types in the tests: str. Return the result and do not print it.
#
# Sample results:
# - `volume('{"volume": 8}')` returns `8`
# - `volume('{"volume": 11}')` returns `5`

# %%
def volume(text):
    pass

# %%
check([
    ('volume(\'{"volume": 8}\')', 8),
    ('volume(\'{"volume": 11}\')', 5),
    ("volume('oops')", 5),
    ("volume('[1]')", 5),
    ("volume('{}')", 5),
    ('volume(\'{"volume": "3"}\')', 5),
    ('volume(\'{"volume": 0}\')', 0),
])

# ## Object-oriented programming (15 marks)
#
# ### M3-31. Write a class Playlist that starts empty
# Challenging / 5 marks / about 6 minutes / Classes and objects
#
# Write a class Playlist that starts empty. add(title, seconds) stores a song and returns the number of songs. The test calls add once.
#
# Signature: `Playlist().add(title, seconds)`
#
# Argument types in the tests: str, int. Return the result and do not print it.
#
# Sample results:
# - `Playlist().add('One', 200)` returns `1`
# - `Playlist().add('Two', 0)` returns `1`

# %%
class Playlist:
    pass

# %%
check([
    ("Playlist().add('One', 200)", 1),
    ("Playlist().add('Two', 0)", 1),
])

# ### M3-32. Write a class Temperature that is created with degrees Celsius
# Challenging / 5 marks / about 6 minutes / Constructors
#
# Write a class Temperature that is created with degrees Celsius. Values below -273.15 must be stored as -273.15. The method fahrenheit returns the value converted and rounded to 1 decimal.
#
# Signature: `Temperature(celsius).fahrenheit()`
#
# Argument types in the tests: float or int. Return the result and do not print it.
#
# Sample results:
# - `Temperature(0).fahrenheit()` returns `32.0`
# - `Temperature(100).fahrenheit()` returns `212.0`

# %%
class Temperature:
    pass

# %%
check([
    ('Temperature(0).fahrenheit()', 32.0),
    ('Temperature(100).fahrenheit()', 212.0),
    ('Temperature(-300).fahrenheit()', -459.7),
    ('Temperature(21.5).fahrenheit()', 70.7),
])

# ### M3-33. Write a class Library created with a list of titles
# Challenging / 5 marks / about 6 minutes / Attributes and methods
#
# Write a class Library created with a list of titles. borrow(title) removes the title and returns True if it is available, and returns False otherwise. The list supplied by the caller must not change.
#
# Signature: `Library(titles).borrow(title)`
#
# Argument types in the tests: list, str. Return the result and do not print it.
#
# Sample results:
# - `Library(['A', 'B']).borrow('A')` returns `True`
# - `Library(['A']).borrow('C')` returns `False`

# %%
class Library:
    pass

# %%
check([
    ("Library(['A', 'B']).borrow('A')", True),
    ("Library(['A']).borrow('C')", False),
    ("Library([]).borrow('A')", False),
    ("Library(['A', 'A']).borrow('A')", True),
])

# ## Integrated programming problem (10 marks)
#
# ### M3-34. A shop processes a list of commands and returns a tuple with the final stock dictionary and a list of error messages
# Challenging / 10 marks / about 12 minutes / Solving programming problems
#
# A shop processes a list of commands and returns a tuple with the final stock dictionary and a list of error messages. Stock starts empty. "add NAME N" increases the stock and "sell NAME N" reduces it. Use these messages: "bad command" for a wrong word or number of parts, "bad number" when N is not a whole number above 0, and "not enough NAME" when a sale is larger than the stock. A failed command changes nothing.
#
# Signature: `shop(commands)`
#
# Argument types in the tests: list. Return the result and do not print it.
#
# Sample results:
# - `shop(['add pen 5', 'sell pen 2'])` returns `({'pen': 3}, [])`
# - `shop(['sell ink 1'])` returns `({}, ['not enough ink'])`

# %%
def shop(commands):
    pass

# %%
check([
    ("shop(['add pen 5', 'sell pen 2'])", ({'pen': 3}, [])),
    ("shop(['sell ink 1'])", ({}, ['not enough ink'])),
    ("shop(['add pen x', 'add pen -2', 'add pen 0'])", ({}, ['bad number', 'bad number', 'bad number'])),
    ("shop(['open', 'add pen', 'lend pen 1'])", ({}, ['bad command', 'bad command', 'bad command'])),
    ('shop([])', ({}, [])),
    ("shop(['add cup 1', 'sell cup 1', 'sell cup 1'])", ({'cup': 0}, ['not enough cup'])),
])

# ## Self-assessment
# - Which task took the longest, and which rule would have helped?
# - Repeat every task you could not finish without looking at the solution, on a different day.
# - Move on when you can solve four out of five tasks unaided.

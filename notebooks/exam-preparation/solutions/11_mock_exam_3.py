# # Mock examination 3: Comprehensive Python Final Examination
# **Ahmed Salama | Python Fundamentals & Applied Projects**
#
# Solution notebook. Try the student notebook first.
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
#
# **Answer: B.** b was bound to the value 3. Rebinding a does not affect b.
#
# **Watch out.** Thinking that b follows later changes to a.
#
# **Marking**
# - Full marks for the correct option.
# - No marks for more than one choice.
#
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
#
# **Answer: B.** split gives three strings and join puts the dash between them.
#
# **Watch out.** Expecting a dash before the first item.
#
# **Marking**
# - Full marks for the correct option.
# - No marks for more than one choice.
#
# ### M3-03. Which exception does int("3.0") raise?
# Challenging / 1 marks / about 1 minutes / Exceptions
#
# A. `TypeError`  
# B. `ValueError`  
# C. `SyntaxError`  
# D. `No exception`  
#
# **Answer: B.** The argument is text, which is the right type, but it is not written as a whole number.
#
# **Watch out.** Expecting int to accept a decimal string.
#
# **Marking**
# - Full marks for the correct option.
# - No marks for more than one choice.
#
# ### M3-04. When does the else block of a try statement run?
# Challenging / 1 marks / about 1 minutes / Try and except
#
# A. `After every exception`  
# B. `Only when no exception occurred`  
# C. `Only when an exception was handled`  
# D. `Always`  
#
# **Answer: B.** else belongs to the successful route. finally is the block that always runs.
#
# **Watch out.** Confusing else with finally.
#
# **Marking**
# - Full marks for the correct option.
# - No marks for more than one choice.
#
# ### M3-05. A file already holds data and must be kept. Which mode adds new lines at the end?
# Challenging / 1 marks / about 1 minutes / Reading and writing files
#
# A. `w`  
# B. `r`  
# C. `a`  
# D. `x`  
#
# **Answer: C.** a preserves the content and writes at the end. w empties the file.
#
# **Watch out.** Choosing w because it means write.
#
# **Marking**
# - Full marks for the correct option.
# - No marks for more than one choice.
#
# ### M3-06. What happens when an assert condition is true?
# Challenging / 1 marks / about 1 minutes / Testing and assertions
#
# A. `True is printed`  
# B. `Nothing, and the program continues`  
# C. `The program ends`  
# D. `An AssertionError is raised`  
#
# **Answer: B.** A passing assertion is silent.
#
# **Watch out.** Expecting a message for success.
#
# **Marking**
# - Full marks for the correct option.
# - No marks for more than one choice.
#
# ### M3-07. A program runs without an error message and prints the wrong total. What kind of error is it?
# Challenging / 1 marks / about 1 minutes / Debugging
#
# A. `Syntax error`  
# B. `Runtime error`  
# C. `Logical error`  
# D. `NameError`  
#
# **Answer: C.** The code is valid and nothing failed. The instructions do not match the intention.
#
# **Watch out.** Calling every mistake a runtime error.
#
# **Marking**
# - Full marks for the correct option.
# - No marks for more than one choice.
#
# ### M3-08. Inside a method, what does self refer to?
# Challenging / 1 marks / about 1 minutes / Self
#
# A. `The class`  
# B. `The object the method was called on`  
# C. `The module`  
# D. `The first argument written in the call`  
#
# **Answer: B.** Python passes the object before the dot as the first parameter.
#
# **Watch out.** Thinking that self is the class itself.
#
# **Marking**
# - Full marks for the correct option.
# - No marks for more than one choice.
#
# ### M3-09. When does __init__ run?
# Challenging / 1 marks / about 1 minutes / Constructors
#
# A. `When the class is defined`  
# B. `Each time an object is created`  
# C. `When an attribute is read`  
# D. `When the program ends`  
#
# **Answer: B.** Calling the class creates the object and then runs __init__ on it.
#
# **Watch out.** Expecting it to run once for the whole class.
#
# **Marking**
# - Full marks for the correct option.
# - No marks for more than one choice.
#
# ### M3-10. What must every recursive function have to finish?
# Challenging / 1 marks / about 1 minutes / Recursion
#
# A. `A loop`  
# B. `A global variable`  
# C. `A base case that is reached`  
# D. `Two parameters`  
#
# **Answer: C.** Without a reachable base case the calls never stop and Python raises RecursionError.
#
# **Watch out.** Adding a base case that the arguments jump over.
#
# **Marking**
# - Full marks for the correct option.
# - No marks for more than one choice.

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
#
# **Expected output**
#
# ```text
# none in 0
# row 1
# none in 2
# ```
#
# **Why.** The inner else runs when no break happened. Only row 1 contains a number above 8.
#
# **Step by step**
# - Line 1: rows becomes [[4, 7], [9, 2], [6, 6]].
# - Line 2: r becomes 0.
# - Line 2: row becomes [4, 7].
# - Line 3: n becomes 4.
# - Line 4: the condition is False.
# - Line 3: n becomes 7.
# - Line 4: the condition is False.
# - Line 8 prints 'none in 0'.
# - Line 2: r becomes 1.
# - Line 2: row becomes [9, 2].
# - Line 3: n becomes 9.
# - Line 4: the condition is True.
# - The same pattern continues for 5 more steps.
# - Line 8 prints 'none in 2'.
#
# **Watch out.** Attaching the else to the if.

# %%
rows = [[4, 7], [9, 2], [6, 6]]
for r, row in enumerate(rows):
    for n in row:
        if n > 8:
            print('row', r)
            break
    else:
        print('none in', r)

# **Marking**
# - Full marks for the exact output, including line breaks.
# - When marking by hand, allow half the marks if one line or one value is wrong and the working is correct.
#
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
#
# **Expected output**
#
# ```text
# done 5
# 2
# done 0
# zero
# ```
#
# **Why.** finally prints before the caller receives the returned value, in both calls.
#
# **Step by step**
# - Call test() with x = 5.
# - Line 3: value becomes 2.
# - Line 9 prints 'done 5'.
# - test() returns 2.
# - Call test() with x = 0.
# - Line 3 raises ZeroDivisionError: integer division or modulo by zero.
# - Line 9 prints 'done 0'.
# - test() returns 'zero'.
#
# **Watch out.** Printing the results before the done lines.

# %%
def test(x):
    try:
        value = 12 // x
    except ZeroDivisionError:
        return 'zero'
    else:
        return value
    finally:
        print('done', x)
print(test(5))
print(test(0))

# **Marking**
# - Full marks for the exact output, including line breaks.
# - When marking by hand, allow half the marks if one line or one value is wrong and the working is correct.
#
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
#
# **Expected output**
#
# ```text
# True False False 2
# ```
#
# **Why.** a is switched on by the first call. The arguments of print are evaluated in order, so a.on is read as True before the second press returns False.
#
# **Step by step**
# - Line 2: count becomes 0.
# - Call __init__() with self = Lamp(), room = 'hall'.
# - Line 5: self becomes Lamp(room='hall').
# - Line 6: self becomes Lamp(room='hall', on=False).
# - Call __init__() with self = Lamp(), room = 'study'.
# - Line 5: self becomes Lamp(room='study').
# - Line 6: self becomes Lamp(room='study', on=False).
# - Call press() with self = Lamp(room='hall', on=False).
# - Line 10: self becomes Lamp(room='hall', on=True).
# - press() returns True.
# - Call press() with self = Lamp(room='hall', on=True).
# - Line 10: self becomes Lamp(room='hall', on=False).
# - press() returns False.
#
# **Watch out.** Showing a.on as False because of the later press.

# %%
class Lamp:
    count = 0

    def __init__(self, room):
        self.room = room
        self.on = False
        Lamp.count += 1

    def press(self):
        self.on = not self.on
        return self.on
a = Lamp('hall')
b = Lamp('study')
a.press()
print(a.on, b.on, a.press(), Lamp.count)

# **Marking**
# - Full marks for the exact output, including line breaks.
# - When marking by hand, allow half the marks if one line or one value is wrong and the working is correct.
#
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
#
# **Expected output**
#
# ```text
# cba
# ```
#
# **Why.** Each call prints after the shorter call has finished, so the letters appear in reverse.
#
# **Step by step**
# - Call show() with s = 'abc'.
# - Line 2: the condition is True.
# - Call show() with s = 'bc'.
# - Line 2: the condition is True.
# - Call show() with s = 'c'.
# - Line 2: the condition is False.
# - Line 4 prints 'c'.
# - show() returns None.
# - Line 4 prints 'b'.
# - show() returns None.
# - Line 4 prints 'a'.
# - show() returns None.
#
# **Watch out.** Printing the letters in their original order.

# %%
def show(s):
    if len(s) > 1:
        show(s[1:])
    print(s[0], end='')
show('abc')
print()

# **Marking**
# - Full marks for the exact output, including line breaks.
# - When marking by hand, allow half the marks if one line or one value is wrong and the working is correct.
#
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
#
# **Expected output**
#
# ```text
# [[1, 5], [2]]
# [[1, 5], [7]]
# ```
#
# **Why.** The slice copies the outer list only. The first inner list is shared, but position 1 of the copy is replaced independently.
#
# **Step by step**
# - Line 1: grid becomes [[1], [2]].
# - Line 2: copy becomes [[1], [2]].
# - Line 3: grid becomes [[1, 5], [2]].
# - Line 3: copy becomes [[1, 5], [2]].
# - Line 4: copy becomes [[1, 5], [7]].
# - Line 5 prints '[[1, 5], [2]]'.
# - Line 6 prints '[[1, 5], [7]]'.
#
# **Watch out.** Treating the slice as a full copy.

# %%
grid = [[1], [2]]
copy = grid[:]
copy[0].append(5)
copy[1] = [7]
print(grid)
print(copy)

# **Marking**
# - Full marks for the exact output, including line breaks.
# - When marking by hand, allow half the marks if one line or one value is wrong and the working is correct.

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
#
# **Line 3. Runtime error.** Python reports AttributeError: 'Room' object has no attribute 'w'
#
# **Why.** The assignment only repeated a local name. The object never received the attribute w, so area raises AttributeError.
#
# **Step by step**
# - Python reports AttributeError: 'Room' object has no attribute 'w'
# - The cause is on line 3: 'w = w'.
# - Change it to 'self.w = w'.
# - Run the corrected program and compare it with the expected output '12'.
#
# **Watch out.** Correcting area, where the error appears, instead of __init__, where it starts.

# %%
class Room:
    def __init__(self, w, h):
        self.w = w
        self.h = h
    def area(self):
        return self.w * self.h
print(Room(3, 4).area())

# **Marking**
# - One third for the correct line number.
# - One third for the correct error category.
# - One third for a corrected program that prints the expected output.
#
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
#
# **Line 4. Logical error.** The program prints '5' and no error appears.
#
# **Why.** The line stores -1 instead of subtracting 1, so the loop ends after one pass.
#
# **Step by step**
# - The program prints '5' and no error appears.
# - The cause is on line 4: 'n = -1'.
# - Change it to 'n -= 1'.
# - Run the corrected program and compare it with the expected output '5\n4\n3\n2\n1'.
#
# **Watch out.** Reading =- as an operator.

# %%
n = 5
while n > 0:
    print(n)
    n -= 1

# **Marking**
# - One third for the correct line number.
# - One third for the correct error category.
# - One third for a corrected program that prints the expected output.
#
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
#
# **Line 4. Logical error.** The program prints '1' and no error appears.
#
# **Why.** write adds no newline, so both names were stored on one line.
#
# **Step by step**
# - The program prints '1' and no error appears.
# - The cause is on line 4: 'f.write(name)'.
# - Change it to 'f.write(name + "\\n")'.
# - Run the corrected program and compare it with the expected output '2'.
#
# **Watch out.** Opening the file again in w mode inside the loop.

# %%
names = ["Ali", "Sara"]
with open("n.txt", "w", encoding="utf-8") as f:
    for name in names:
        f.write(name + "\n")
with open("n.txt", encoding="utf-8") as f:
    print(len(f.readlines()))

# **Marking**
# - One third for the correct line number.
# - One third for the correct error category.
# - One third for a corrected program that prints the expected output.
#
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
#
# **Line 3. Runtime error.** Python reports NameError: name 'scores' is not defined
#
# **Why.** scores is not defined in any scope, so Python raises NameError. Reading the global score needs no declaration.
#
# **Step by step**
# - Python reports NameError: name 'scores' is not defined
# - The cause is on line 3: 'return scores + points'.
# - Change it to 'return score + points'.
# - Run the corrected program and compare it with the expected output '15'.
#
# **Watch out.** Adding a global statement, which does not repair a spelling mistake.

# %%
score = 10
def bonus(points):
    return score + points
print(bonus(5))

# **Marking**
# - One third for the correct line number.
# - One third for the correct error category.
# - One third for a corrected program that prints the expected output.
#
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
#
# **Line 2. Logical error.** The program prints 'ture' and no error appears.
#
# **Why.** The slice started three from the left. A negative start counts from the end.
#
# **Step by step**
# - The program prints 'ture' and no error appears.
# - The cause is on line 2: 'print(word[3:])'.
# - Change it to 'print(word[-3:])'.
# - Run the corrected program and compare it with the expected output 'ure'.
#
# **Watch out.** Using -3 alone, which gives one letter.

# %%
word = "picture"
print(word[-3:])

# **Marking**
# - One third for the correct line number.
# - One third for the correct error category.
# - One third for a corrected program that prints the expected output.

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
#
# **Missing part:** `except KeyError:`
#
# **Why.** A dictionary lookup raises KeyError, so the handler must name it.
#
# **Step by step**
# - Line 1: marks becomes {'Ali': 70}.
# - Line 3 raises KeyError: 'Sara'.
# - Line 5 prints 'absent'.
#
# **Watch out.** Naming IndexError, which belongs to lists.

# %%
marks = {"Ali": 70}
try:
    print(marks["Sara"])
except KeyError:
    print("absent")

# **Marking**
# - Full marks for any code that makes the program behave as described.
# - When marking by hand, allow half the marks for the right idea with one syntax slip.
#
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
#
# **Missing part:** `n.upper() for n in names if n`
#
# **Why.** An empty string is false, so the condition removes it before upper is used.
#
# **Step by step**
# - Line 1: names becomes ['ali', '', 'sara'].
# - Line 2: n becomes 'ali'.
# - Line 2: n becomes ''.
# - Line 2: n becomes 'sara'.
#
# **Watch out.** Placing the condition before the for.

# %%
names = ["ali", "", "sara"]
print([n.upper() for n in names if n])

# **Marking**
# - Full marks for any code that makes the program behave as described.
# - When marking by hand, allow half the marks for the right idea with one syntax slip.
#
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
#
# **Missing part:** `def __init__(self, balance=0):`
#
# **Why.** The default belongs in the parameter list of the constructor.
#
# **Step by step**
# - Call __init__() with self = Account(), balance = 0.
# - Line 3: self becomes Account(balance=0).
# - Call __init__() with self = Account(), balance = 50.
# - Line 3: self becomes Account(balance=50).
#
# **Watch out.** Setting self.balance = 0 inside, which ignores the argument.

# %%
class Account:
    def __init__(self, balance=0):
        self.balance = balance
print(Account().balance, Account(50).balance)

# **Marking**
# - Full marks for any code that makes the program behave as described.
# - When marking by hand, allow half the marks for the right idea with one syntax slip.
#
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
#
# **Missing part:** `len(f.readlines())`
#
# **Why.** readlines returns one string for each line, and len counts them.
#
# **Step by step**
# - Line 1: f becomes <_io.TextIOWrapper name='log.txt' mode='w' encoding='utf-8'>.
# - Line 3: f becomes <_io.TextIOWrapper name='log.txt' mode='r' encoding='utf-8'>.
# - Line 4 prints '3'.
#
# **Watch out.** Using len(f.read()), which counts characters.

# %%
with open("log.txt", "w", encoding="utf-8") as f:
    f.write("a\nb\nc\n")
with open("log.txt", encoding="utf-8") as f:
    print(len(f.readlines()))

# **Marking**
# - Full marks for any code that makes the program behave as described.
# - When marking by hand, allow half the marks for the right idea with one syntax slip.
#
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
#
# **Missing part:** `1 + digits(n // 10)`
#
# **Why.** Integer division removes the last digit, which is counted by the 1.
#
# **Step by step**
# - Call digits() with n = 5072.
# - Line 2: the condition is False.
# - Call digits() with n = 507.
# - Line 2: the condition is False.
# - Call digits() with n = 50.
# - Line 2: the condition is False.
# - Call digits() with n = 5.
# - Line 2: the condition is True.
# - digits() returns 1.
# - digits() returns 2.
# - digits() returns 3.
# - digits() returns 4.
#
# **Watch out.** Passing n % 10, which keeps only the last digit.

# %%
def digits(n):
    if n < 10:
        return 1
    return 1 + digits(n // 10)
print(digits(5072))

# **Marking**
# - Full marks for any code that makes the program behave as described.
# - When marking by hand, allow half the marks for the right idea with one syntax slip.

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
    if not values:
        return None
    s = sorted(values)
    m = len(s) // 2
    return s[m] if len(s) % 2 else (s[m - 1] + s[m]) / 2

# **Why it works.** Sorting a copy protects the caller's list. The two cases differ only in how many middle values there are.
#
# **Steps for the first case**
# - Check the first case: median([5, 1, 3]).
# - Call median() with values = [5, 1, 3].
# - Line 2: the condition is False.
# - Line 4: s becomes [1, 3, 5].
# - Line 5: m becomes 1.
# - Line 6: the condition is True.
# - median() returns 3.
#
# **Watch out.** Using the middle position before sorting.

# %%
assert median([5, 1, 3]) == 3
assert median([4, 1, 3, 2]) == 2.5
assert median([]) == None
assert median([7]) == 7
print('All 4 tests passed')

# **Marking**
# - Marks are shared equally between the test cases.
# - When marking by hand, allow up to a third for a correct plan that does not run.
# - Deduct one mark for printing the result instead of returning it.
#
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
    return {name: round(sum(m) / len(m), 1) for name, m in marks.items() if m}

# **Why it works.** The condition removes empty lists before the division takes place.
#
# **Steps for the first case**
# - Check the first case: averages({'Ali': [70, 81], 'Sara': []}).
# - Call averages() with marks = {'Ali': [70, 81], 'Sara': []}.
# - Call <dictcomp>().
# - Line 2: name becomes 'Ali'.
# - Line 2: m becomes [70, 81].
# - Line 2: name becomes 'Sara'.
# - Line 2: m becomes [].
# - averages() returns {'Ali': 75.5}.
#
# **Watch out.** Dividing first and testing afterwards.

# %%
assert averages({'Ali': [70, 81], 'Sara': []}) == {'Ali': 75.5}
assert averages({}) == {}
assert averages({'B': [100]}) == {'B': 100.0}
assert averages({'C': [1, 1, 2]}) == {'C': 1.3}
print('All 4 tests passed')

# **Marking**
# - Marks are shared equally between the test cases.
# - When marking by hand, allow up to a third for a correct plan that does not run.
# - Deduct one mark for printing the result instead of returning it.
#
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
    out = []
    if len(text) < 8:
        out.append('length')
    if not any((c.isdigit() for c in text)):
        out.append('digit')
    if not any((c.isupper() for c in text)):
        out.append('capital')
    if ' ' in text:
        out.append('space')
    return out

# **Why it works.** The rules are independent, so use separate if statements and collect every failure.
#
# **Steps for the first case**
# - Check the first case: check_password('Secret99').
# - Call check_password() with text = 'Secret99'.
# - Line 2: out becomes [].
# - Line 3: the condition is False.
# - Line 5: c becomes 'S'.
# - Line 5: c becomes 'e'.
# - Line 5: c becomes 'c'.
# - Line 5: c becomes 'r'.
# - Line 5: c becomes 'e'.
# - Line 5: c becomes 't'.
# - The same pattern continues for 7 more steps.
# - check_password() returns [].
#
# **Watch out.** Using elif, which reports only the first broken rule.

# %%
assert check_password('Secret99') == []
assert check_password('short') == ['length', 'digit', 'capital']
assert check_password('long enough 1') == ['capital', 'space']
assert check_password('') == ['length', 'digit', 'capital']
assert check_password('ALLCAPS123') == []
print('All 5 tests passed')

# **Marking**
# - Marks are shared equally between the test cases.
# - When marking by hand, allow up to a third for a correct plan that does not run.
# - Deduct one mark for printing the result instead of returning it.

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
    total, bad = (0.0, [])
    for number, line in enumerate(text.splitlines(), 1):
        if not line.strip():
            continue
        try:
            name, amount = line.split(',')
            total += float(amount)
        except ValueError:
            bad.append(number)
    return (total, bad)

# **Why it works.** Both a wrong number of fields and a failed conversion raise ValueError. The handler sits inside the loop, so reading continues.
#
# **Steps for the first case**
# - Check the first case: load_amounts('bus,3.5\ntea,2').
# - Call load_amounts() with text = 'bus,3.5\ntea,2'.
# - Line 2: total becomes 0.0.
# - Line 2: bad becomes [].
# - Line 3: number becomes 1.
# - Line 3: line becomes 'bus,3.5'.
# - Line 4: the condition is False.
# - Line 7: name becomes 'bus'.
# - Line 7: amount becomes '3.5'.
# - Line 8: total becomes 3.5.
# - The same pattern continues for 6 more steps.
# - load_amounts() returns (5.5, []).
#
# **Watch out.** Placing the try around the loop, which stops at the first bad line.

# %%
assert load_amounts('bus,3.5\ntea,2') == (5.5, [])
assert load_amounts('a,1\n\nbad\nb,x\nc,2') == (3.0, [3, 4])
assert load_amounts('') == (0.0, [])
assert load_amounts('a,b,c') == (0.0, [1])
print('All 4 tests passed')

# **Marking**
# - Marks are shared equally between the test cases.
# - When marking by hand, allow up to a third for a correct plan that does not run.
# - Deduct one mark for printing the result instead of returning it.
#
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
    import json
    try:
        value = json.loads(text)['volume']
    except (ValueError, KeyError, TypeError):
        return 5
    return value if type(value) is int and 0 <= value <= 10 else 5

# **Why it works.** Reading can fail in three ways, which share one response. A value that was read still has to be checked.
#
# **Steps for the first case**
# - Check the first case: volume('{"volume": 8}').
# - Call volume() with text = '{"volume": 8}'.
# - Line 4: value becomes 8.
# - Line 7: the condition is True.
# - volume() returns 8.
#
# **Watch out.** Testing only for invalid JSON and forgetting a list or a missing key.

# %%
assert volume('{"volume": 8}') == 8
assert volume('{"volume": 11}') == 5
assert volume('oops') == 5
assert volume('[1]') == 5
assert volume('{}') == 5
assert volume('{"volume": "3"}') == 5
assert volume('{"volume": 0}') == 0
print('All 7 tests passed')

# **Marking**
# - Marks are shared equally between the test cases.
# - When marking by hand, allow up to a third for a correct plan that does not run.
# - Deduct one mark for printing the result instead of returning it.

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

    def __init__(self):
        self.songs = []

    def add(self, title, seconds):
        self.songs.append((title, seconds))
        return len(self.songs)

# **Why it works.** The list is created in __init__, so each playlist has its own songs.
#
# **Steps for the first case**
# - Check the first case: Playlist().add('One', 200).
# - Call __init__() with self = Playlist().
# - Line 4: self becomes Playlist(songs=[]).
# - Call add() with self = Playlist(songs=[]), title = 'One', seconds = 200.
# - Line 7: self becomes Playlist(songs=[('One', 200)]).
# - add() returns 1.
#
# **Watch out.** Creating the list in the class body, where all playlists would share it.

# %%
assert Playlist().add('One', 200) == 1
assert Playlist().add('Two', 0) == 1
print('All 2 tests passed')

# **Marking**
# - Marks are shared equally between the test cases.
# - When marking by hand, allow up to a third for a correct plan that does not run.
# - Deduct one mark for printing the result instead of returning it.
#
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

    def __init__(self, celsius):
        self.celsius = max(celsius, -273.15)

    def fahrenheit(self):
        return round(self.celsius * 9 / 5 + 32, 1)

# **Why it works.** The constructor protects the rule once, so every method can trust the attribute.
#
# **Steps for the first case**
# - Check the first case: Temperature(0).fahrenheit().
# - Call __init__() with self = Temperature(), celsius = 0.
# - Line 4: self becomes Temperature(celsius=0).
# - Call fahrenheit() with self = Temperature(celsius=0).
# - fahrenheit() returns 32.0.
#
# **Watch out.** Checking the limit in fahrenheit only, which leaves an impossible value in the object.

# %%
assert Temperature(0).fahrenheit() == 32.0
assert Temperature(100).fahrenheit() == 212.0
assert Temperature(-300).fahrenheit() == -459.7
assert Temperature(21.5).fahrenheit() == 70.7
print('All 4 tests passed')

# **Marking**
# - Marks are shared equally between the test cases.
# - When marking by hand, allow up to a third for a correct plan that does not run.
# - Deduct one mark for printing the result instead of returning it.
#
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

    def __init__(self, titles):
        self.titles = list(titles)

    def borrow(self, title):
        if title in self.titles:
            self.titles.remove(title)
            return True
        return False

# **Why it works.** Copy the list in the constructor. Test for the title before removing it, because remove raises ValueError when it is missing.
#
# **Steps for the first case**
# - Check the first case: Library(['A', 'B']).borrow('A').
# - Call __init__() with self = Library(), titles = ['A', 'B'].
# - Line 4: self becomes Library(titles=['A', 'B']).
# - Call borrow() with self = Library(titles=['A', 'B']), title = 'A'.
# - Line 7: the condition is True.
# - Line 8: self becomes Library(titles=['B']).
# - borrow() returns True.
#
# **Watch out.** Storing the caller's list and removing from it.

# %%
assert Library(['A', 'B']).borrow('A') == True
assert Library(['A']).borrow('C') == False
assert Library([]).borrow('A') == False
assert Library(['A', 'A']).borrow('A') == True
print('All 4 tests passed')

# **Marking**
# - Marks are shared equally between the test cases.
# - When marking by hand, allow up to a third for a correct plan that does not run.
# - Deduct one mark for printing the result instead of returning it.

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
    stock, errors = ({}, [])
    for line in commands:
        parts = line.split()
        if len(parts) != 3 or parts[0] not in ('add', 'sell'):
            errors.append('bad command')
            continue
        action, name, text = parts
        try:
            count = int(text)
            if count <= 0:
                raise ValueError
        except ValueError:
            errors.append('bad number')
            continue
        if action == 'add':
            stock[name] = stock.get(name, 0) + count
        elif stock.get(name, 0) < count:
            errors.append('not enough ' + name)
        else:
            stock[name] -= count
    return (stock, errors)

# **Why it works.** Check the shape of the command, then the number, then the stock. Each check uses continue, so the later lines only see valid data.
#
# **Steps for the first case**
# - Check the first case: shop(['add pen 5', 'sell pen 2']).
# - Call shop() with commands = ['add pen 5', 'sell pen 2'].
# - Line 2: stock becomes {}.
# - Line 2: errors becomes [].
# - Line 3: line becomes 'add pen 5'.
# - Line 4: parts becomes ['add', 'pen', '5'].
# - Line 5: the condition is False.
# - Line 8: action becomes 'add'.
# - Line 8: name becomes 'pen'.
# - Line 8: text becomes '5'.
# - The same pattern continues for 14 more steps.
# - shop() returns ({'pen': 3}, []).
#
# **Watch out.** Changing the stock before the last check, or stopping at the first error.

# %%
assert shop(['add pen 5', 'sell pen 2']) == ({'pen': 3}, [])
assert shop(['sell ink 1']) == ({}, ['not enough ink'])
assert shop(['add pen x', 'add pen -2', 'add pen 0']) == ({}, ['bad number', 'bad number', 'bad number'])
assert shop(['open', 'add pen', 'lend pen 1']) == ({}, ['bad command', 'bad command', 'bad command'])
assert shop([]) == ({}, [])
assert shop(['add cup 1', 'sell cup 1', 'sell cup 1']) == ({'cup': 0}, ['not enough cup'])
print('All 6 tests passed')

# **Marking**
# - Marks are shared equally between the test cases.
# - When marking by hand, allow up to a third for a correct plan that does not run.
# - Deduct one mark for printing the result instead of returning it.

# ## Self-assessment
# - Which task took the longest, and which rule would have helped?
# - Repeat every task you could not finish without looking at the solution, on a different day.
# - Move on when you can solve four out of five tasks unaided.

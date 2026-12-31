# # Exception handling
# **Ahmed Salama | Python Fundamentals & Applied Projects**
#
# Student notebook. Save a copy in Drive before you start.
#
# Files created here are temporary. Download anything you want to keep. Use invented data only.

# ## Learning objectives
# - Read a traceback.
# - Handle expected failures with try, except, else and finally.
# - Raise clear exceptions.

# ## Four kinds of trouble
#
# The word error covers several different situations. Naming the right one tells you where to look.
#
# ### Syntax errors
#
# Python cannot understand the file, so nothing runs, not even the correct lines above the mistake.
#
# This program stops with an error:
#
# ```python
# print("start")
# if 5 > 3
#     print("yes")
# ```
#
# `SyntaxError: expected ':'`
#
# ### Runtime errors
#
# The program is valid Python and starts normally. Then one operation turns out to be impossible.
#
# This program stops with an error:
#
# ```python
# print("start")
# print(10 / 0)
# print("end")
# ```
#
# `ZeroDivisionError: division by zero`
#
# `start` was printed before the failure. That is how you tell a runtime error from a syntax error.
#
# ### Logical errors
#
# The program finishes without complaint and the answer is wrong. Python cannot help, because it does not know what you meant.

# %%
a = 60
b = 90
print("Average:", a + b / 2)

# The average of 60 and 90 is 75. The division happened before the addition. Only a test with a known answer reveals this.
#
# ### Exceptions
#
# An exception is the object Python creates when a runtime error occurs. It carries a type, such as ZeroDivisionError, and a message. If no code handles it, the program stops and prints a traceback. The rest of this module is about handling it.
#
# **Common mistake.** Calling every problem a syntax error. If any output appeared first, the syntax was fine.

# ## Reading a traceback
#
# A traceback looks alarming and is actually a map. Read it from the bottom up.
#
# Example:
#
# ```text
# Traceback (most recent call last):
#   File "shop.py", line 9, in <module>
#     print(average([]))
#   File "shop.py", line 2, in average
#     return sum(prices) / len(prices)
# ZeroDivisionError: division by zero
# ```
#
# - Exception type: the word at the start of the last line, ZeroDivisionError.
# - Error message: the rest of the last line, division by zero.
# - File name and line number: `shop.py`, line 2, in the last pair above the message.
# - Function name: `average`. The outermost level is shown as `<module>`.
# - The call that led there: line 9, one step up.
#
# ### The failing line is not always the cause
#
# Line 2 is where the division failed. The root cause is on line 9, which passed an empty list. Follow the values upwards until you reach the first one that should not have been there.
#
# This program stops with an error:
#
# ```python
# def average(prices):
#     return sum(prices) / len(prices)
#
# def report(prices):
#     return "Average " + str(average(prices))
#
# print(report([]))
# ```
#
# `ZeroDivisionError: division by zero`
#
# ### A reading routine
#
# - Read the last line. Say the type and message aloud.
# - Find the lowest line that is in your own file.
# - Ask what each name on that line holds.
# - Move up one level at a time if those values arrived from somewhere else.
#
# **Common mistake.** Reading only the first line and editing the code at random. The first line is the same in every traceback.

# ## try and except
#
# Some failures are expected. People type letters into number boxes and files go missing. An exception handler lets the program respond and carry on.

# %%
# Sample answers. Change ask( to input( to type your own.
answers = iter(['twelve'])
def ask(prompt=''):
    answer = next(answers)
    print(prompt + answer)
    return answer

try:
    number = int(ask("Enter a number: "))
    print(number)
except ValueError:
    print("Please enter a valid number.")

# ### Line by line
#
# - `try:` marks the protected block. Python runs it normally.
# - `number = int(input(...))` reads text and converts it. With `twelve`, `int` raises ValueError here.
# - `print(number)` is skipped. Python leaves the `try` block at the point of failure and does not come back.
# - `except ValueError:` is compared with the type of the exception. It matches, so its block runs.
# - The program then continues after the whole statement.
#
# With the input 12, the conversion succeeds, 12 is printed, and the `except` block is ignored.
#
# ### Only the matching type is caught
#
# This program stops with an error:
#
# ```python
# try:
#     print(10 / 0)
# except ValueError:
#     print("bad value")
# ```
#
# `ZeroDivisionError: division by zero`
#
# ZeroDivisionError is not a ValueError, so the handler does not apply and the exception continues outwards.
#
# ### Keep the protected block small

# %%
prices = ["12", "x", "30"]
total = 0
for text in prices:
    try:
        price = int(text)
    except ValueError:
        print("skipped", text)
        continue
    total += price
print(total)

# One line can fail, so one line is protected. The handler is inside the loop, so a bad entry costs one pass and not the whole total.
#
# **Common mistake.** Wrapping the whole program in one `try`. When something fails you no longer know which line it was.

# ## Common exceptions reference
#
# Fifteen exceptions cover almost everything an introductory course will meet. Search by name or by symptom. Each entry shows broken code, the message Python really printed when the entry was built, a correction and a short challenge you can run.
#
# **ValueError** - The value has the right type but its content is not acceptable. Converting text that does not look like a number, or unpacking the wrong number of items.
#
# ```python
# age = int("twenty")
# print(age)
# ```
# `ValueError: invalid literal for int() with base 10: 'twenty'`
#
# Corrected:
#
# ```python
# text = "twenty"
# try:
#     age = int(text)
# except ValueError:
#     age = None
# print(age)
# ```
# Validate or convert inside a try block, and test a bad value on purpose.
#
# **TypeError** - An operation was applied to a value of the wrong type. Adding text to a number, calling something that is not a function, or passing the wrong number of arguments.
#
# ```python
# total = "5" + 3
# print(total)
# ```
# `TypeError: can only concatenate str (not "int") to str`
#
# Corrected:
#
# ```python
# total = int("5") + 3
# print(total)
# ```
# Convert explicitly and check type() when a value came from input or a file.
#
# **ZeroDivisionError** - A division or remainder has zero on the right. Averaging an empty list, or dividing by a count that was never increased.
#
# ```python
# marks = []
# print(sum(marks) / len(marks))
# ```
# `ZeroDivisionError: division by zero`
#
# Corrected:
#
# ```python
# marks = []
# print(sum(marks) / len(marks) if marks else 0)
# ```
# Test the divisor first, or decide what an empty result should mean.
#
# **IndexError** - A position does not exist in the sequence. Using the length as an index, or reading from an empty list.
#
# ```python
# days = ["Mon", "Tue"]
# print(days[2])
# ```
# `IndexError: list index out of range`
#
# Corrected:
#
# ```python
# days = ["Mon", "Tue"]
# print(days[-1])
# ```
# Loop over the items themselves. The last position is len(items) - 1, or -1.
#
# **KeyError** - A dictionary does not contain the key. A spelling or capital letter differs, or the entry was never added.
#
# ```python
# stock = {"pen": 3}
# print(stock["Pen"])
# ```
# `KeyError: 'Pen'`
#
# Corrected:
#
# ```python
# stock = {"pen": 3}
# print(stock.get("Pen".lower(), 0))
# ```
# Use get with a default, or check with in, when a missing key is normal.
#
# **NameError** - Python cannot find the name in any scope. A spelling mistake, missing quotation marks, or using a variable before it is assigned.
#
# ```python
# colour = "blue"
# print(color)
# ```
# `NameError: name 'color' is not defined`
#
# Corrected:
#
# ```python
# colour = "blue"
# print(colour)
# ```
# Assign before use, copy long names instead of retyping them, and check for missing quotes.
#
# **UnboundLocalError** - A local variable is read before it has been given a value. Assigning to a name anywhere in a function makes it local in the whole function.
#
# ```python
# count = 0
# def add():
#     count += 1
# add()
# print(count)
# ```
# `UnboundLocalError: cannot access local variable 'count' where it is not associated with a value`
#
# Corrected:
#
# ```python
# count = 0
# def add(count):
#     return count + 1
# count = add(count)
# print(count)
# ```
# Pass the value as a parameter and return the result.
#
# **AttributeError** - The object has no attribute or method with that name. Calling a list method on a string, or using the None returned by a method such as sort.
#
# ```python
# names = ["Omar", "Lina"].sort()
# names.append("Mona")
# ```
# `AttributeError: 'NoneType' object has no attribute 'append'`
#
# Corrected:
#
# ```python
# names = ["Omar", "Lina"]
# names.sort()
# names.append("Mona")
# print(names)
# ```
# Check the type of the object to the left of the dot.
#
# **FileNotFoundError** - The file or folder to be opened does not exist. A wrong name, a missing extension, or a different working directory.
#
# ```python
# with open("report.txt", encoding="utf-8") as file:
#     print(file.read())
# ```
# `FileNotFoundError: [Errno 2] No such file or directory: 'report.txt'`
#
# Corrected:
#
# ```python
# try:
#     with open("report.txt", encoding="utf-8") as file:
#         print(file.read())
# except FileNotFoundError:
#     print("No report yet")
# ```
# Print Path.cwd(), use exists(), or handle the first run with try.
#
# **PermissionError** - The operating system refuses the operation. The file is read-only, is locked by another program, or belongs to another user.
#
# ```python
# from pathlib import Path
# path = Path("locked.txt")
# path.write_text("fixed")
# path.chmod(0o444)
# path.open("w")
# ```
# `PermissionError: [Errno 13] Permission denied: 'locked.txt'`
#
# Corrected:
#
# ```python
# from pathlib import Path
# path = Path("copy.txt")
# path.write_text("new version")
# print(path.read_text())
# ```
# Close the file elsewhere, choose a folder you own, and tell the user which file was refused.
#
# **ModuleNotFoundError** - An imported module is not installed or its name is wrong. A spelling mistake, or a package installed for a different Python interpreter.
#
# ```python
# import maths
# print(maths.sqrt(9))
# ```
# `ModuleNotFoundError: No module named 'maths'`
#
# Corrected:
#
# ```python
# import math
# print(math.sqrt(9))
# ```
# Check the spelling, then install with python -m pip using the same interpreter.
#
# **RecursionError** - Too many function calls are waiting to finish. A recursive function has no base case, or its argument never reaches it.
#
# ```python
# def down(n):
#     return down(n - 1)
# down(3)
# ```
# `RecursionError: maximum recursion depth exceeded`
#
# Corrected:
#
# ```python
# def down(n):
#     if n == 0:
#         return "done"
#     return down(n - 1)
# print(down(3))
# ```
# Write the base case first and check that each call moves towards it.
#
# **OverflowError** - A floating-point result is too large to be represented. Exponential growth in float arithmetic. Python integers do not have this limit.
#
# ```python
# import math
# print(math.exp(1000))
# ```
# `OverflowError: math range error`
#
# Corrected:
#
# ```python
# import math
# try:
#     print(math.exp(1000))
# except OverflowError:
#     print("too large")
# ```
# Keep whole numbers as int, or limit the input before calculating.
#
# **AssertionError** - A condition in an assert statement was false. A test found a wrong result, or an assumption in the program does not hold.
#
# ```python
# def double(n):
#     return n + 2
# assert double(5) == 10, "double(5) should be 10"
# ```
# `AssertionError: double(5) should be 10`
#
# Corrected:
#
# ```python
# def double(n):
#     return n * 2
# assert double(5) == 10
# print("passed")
# ```
# Read the assertion as a statement of what should be true, then correct the code and not the test.
#
# **EOFError** - input() reached the end of the available input. A program asks for more answers than it was given, often in an online editor.
#
# ```python
# name = input()
# print(name)
# ```
# `EOFError: EOF when reading a line`
#
# Corrected:
#
# ```python
# try:
#     name = input()
# except EOFError:
#     name = "guest"
# print(name)
# ```
# Provide one line for every input call, or stop the loop when the data ends.
#
# ### They form families
#
# IndexError and KeyError are both kinds of LookupError. ZeroDivisionError and OverflowError are kinds of ArithmeticError. FileNotFoundError and PermissionError are kinds of OSError. A handler for the family catches every member.

# %%
for source, key in (([1, 2], 5), ({"a": 1}, "z")):
    try:
        print(source[key])
    except LookupError as error:
        print(type(error).__name__)

# **Common mistake.** Memorising messages word for word. Wording changes between Python versions. The exception type is what your code relies on.

# ## Several except blocks
#
# Different failures deserve different answers. List one handler for each. Python checks them from top to bottom and runs the first that matches, and only that one.

# %%
def share(total, people):
    try:
        return int(total) / int(people)
    except ValueError:
        return "Use whole numbers."
    except ZeroDivisionError:
        return "At least one person is needed."

print(share("90", "3"))
print(share("90", "three"))
print(share("90", "0"))

# ### One response for several types

# %%
for value in ["8", "0", "x"]:
    try:
        print(24 / int(value))
    except (ValueError, ZeroDivisionError):
        print("cannot use", value)

# Write the types as a tuple in parentheses. It works in every version of Python 3.
#
# ### Order matters
#
# Put the most specific handler first. A parent class placed above its child catches everything, and the child's block can never run.

# %%
try:
    {"a": 1}["b"]
except LookupError:
    print("general")
except KeyError:
    print("never reached")

# ### Avoid catching everything

# %%
def area(w, h):
    try:
        return widht * h
    except:
        return 0

print(area(3, 4))

# The misspelled name raises NameError, and the bare `except` hides it. You now have a wrong answer and no clue. Name the exceptions you expect and let the others be seen.
#
# **Common mistake.** Writing `except Exception: pass`. The failure still happened. You have only removed the evidence.

# ## The else clause
#
# The `else` block runs only when the `try` block finished without an exception. It is the place for work that should follow a success but does not itself need protection.

# %%
for text in ["42", "4x"]:
    try:
        number = int(text)
    except ValueError:
        print(text, "is not a number")
    else:
        print("half is", number / 2)

# ### Why not put it all in try?
#
# Compare two versions of the same task.

# %%
settings = {"size": "10"}

def load(key):
    try:
        size = int(settings[key])
    except KeyError:
        return "no such setting"
    else:
        return size * 2

print(load("size"), load("colour"))

# If `size * 2` lived in the `try` block and raised a KeyError of its own, the handler would report a missing setting that is not missing. `else` keeps the net under one operation.
#
# ### When else does not run
#
# - An exception occurred, whether or not it was handled.
# - The `try` block left early with `return`, `break` or `continue`.
#
# **Common mistake.** Confusing this with the `else` of an `if`. Read it as if nothing went wrong.

# ## The finally clause
#
# `finally` holds work that must happen on every route out of the statement: success, handled failure, unhandled failure and even `return`.

# %%
def divide(a, b):
    try:
        result = a / b
    except ZeroDivisionError:
        print("no result")
    else:
        print("result", result)
    finally:
        print("finished")

divide(6, 2)
divide(6, 0)

# ### With an unhandled exception
#
# This program stops with an error:
#
# ```python
# try:
#     print("open")
#     int("x")
# finally:
#     print("close")
# ```
#
# `ValueError: invalid literal for int() with base 10: 'x'`
#
# `close` is printed first. Then the exception continues, because nobody handled it. `finally` tidies up. It does not rescue.
#
# ### With return

# %%
def fetch():
    try:
        return "data"
    finally:
        print("cleanup")

print(fetch())

# The return value is ready, the cleanup runs, and then the caller receives the value.
#
# ### Releasing a resource

# %%
file = open("notes.txt", "w", encoding="utf-8")
try:
    file.write("hello")
finally:
    file.close()
print(file.closed)

# For files, a `with` block does the same job in fewer lines. You will meet it in the files module.
#
# **Common mistake.** Putting `return` inside `finally`. It replaces the original return value and swallows the exception. Recent versions of Python warn about it.

# ## Raising exceptions
#
# Your own functions can refuse bad data. `raise` stops the function immediately and sends an exception to the caller.

# %%
def validate_age(age):
    if age < 0:
        raise ValueError("Age cannot be negative")
    return age

print(validate_age(30))
try:
    validate_age(-4)
except ValueError as error:
    print("Rejected:", error)

# ### Why not just print a message?
#
# A printed message goes to the screen and the program carries on with the bad value. An exception cannot be ignored by accident. The function reports the problem and the caller decides what to do about it.
#
# ### Choose a fitting type
#
# - The type is right but the value is not acceptable: ValueError.
# - The value is of the wrong type: TypeError.
# - A key or position does not exist: KeyError or IndexError.

# %%
def set_quantity(n):
    if not isinstance(n, int):
        raise TypeError("Quantity must be a whole number")
    if n < 0:
        raise ValueError(f"Quantity cannot be {n}")
    return n

for value in (3, -1, "3"):
    try:
        print(set_quantity(value))
    except (TypeError, ValueError) as error:
        print(type(error).__name__, "-", error)

# ### Check before you change anything

# %%
def withdraw(account, amount):
    if amount > account["balance"]:
        raise ValueError("Not enough money")
    account["balance"] -= amount

account = {"balance": 50}
try:
    withdraw(account, 80)
except ValueError:
    pass
print(account)

# The check comes first, so a refused withdrawal leaves the balance untouched.
#
# **Common mistake.** Writing `return ValueError("...")`. That hands back an exception object as if it were a normal answer. Use `raise`.

# ## Exception objects and logging
#
# `except ValueError as error` gives the exception a name. You can print it, inspect its type or record it.

# %%
try:
    int("7.5")
except ValueError as error:
    print("Message:", error)
    print("Type:", type(error).__name__)
    print("Arguments:", error.args)

# ### Write for the person using the program

# %%
def read_price(text):
    try:
        return float(text)
    except ValueError:
        raise ValueError(f"'{text}' is not a price. Try a number such as 12.50") from None

try:
    read_price("ten")
except ValueError as error:
    print(error)

# The new message says what was wrong and what to do next. `from None` hides the technical message that caused it.
#
# ### Keep a record for the programmer

# %%
import logging

logging.basicConfig(filename="errors.log", encoding="utf-8", format="%(levelname)s %(message)s", force=True)

for text in ["5", "five"]:
    try:
        int(text)
    except ValueError as error:
        logging.error("Row rejected: %s", error)
        print("One row was skipped.")

logging.shutdown()
print(open("errors.log", encoding="utf-8").read().strip())

# The user sees a calm sentence. The log keeps the detail.
#
# ### The name disappears
#
# The variable after `as` exists only inside the handler. If you need it later, copy it to another name.
#
# **Common mistake.** Comparing the message text to decide what to do, as in `if str(error) == "..."`. Use the exception type.

# ## Practical exception handling
#
# Eight small programs you can reuse. In each one, find the line that can fail before you read the handler.
#
# ### Safe division calculator

# %%
def divide(a, b):
    try:
        return float(a) / float(b)
    except ValueError:
        return "Enter numbers only"
    except ZeroDivisionError:
        return "Cannot divide by zero"

print(divide("9", "2"), divide("9", "0"), divide("nine", "2"), sep=" | ")

# ### Numeric input validator

# %%
# Sample answers. Change ask( to input( to type your own.
answers = iter(['ten', '10'])
def ask(prompt=''):
    answer = next(answers)
    print(prompt + answer)
    return answer

def ask_int(prompt, attempts=3):
    for _ in range(attempts):
        try:
            return int(ask(prompt))
        except ValueError:
            print("Whole numbers only.")
    raise ValueError("No valid number entered")

print(ask_int("Quantity: "))

# ### Student grade validator

# %%
def grade(text):
    mark = int(text)
    if not 0 <= mark <= 100:
        raise ValueError(f"{mark} is outside 0-100")
    return mark

for text in ["77", "140", "A"]:
    try:
        print(grade(text))
    except ValueError as error:
        print("Rejected:", error)

# ### Safe dictionary lookup

# %%
phones = {"Mona": "555-0101"}
try:
    print(phones["Omar"])
except KeyError as error:
    print("No entry for", error)
print(phones.get("Omar", "unknown"))

# When a missing key is normal, `get` is shorter. When it signals a mistake, let the exception speak.
#
# ### Safe list access

# %%
queue = ["first", "second"]
for position in (1, 5):
    try:
        print(queue[position])
    except IndexError:
        print("Only", len(queue), "in the queue")

# ### Missing file recovery

# %%
def load_names(path):
    try:
        with open(path, encoding="utf-8") as file:
            return file.read().splitlines()
    except FileNotFoundError:
        return []

print(load_names("class.txt"))

# ### Invalid expense amount recovery

# %%
total, rejected = 0.0, []
for number, text in enumerate(["12.50", "free", "-3", "8"], start=1):
    try:
        amount = float(text)
        if amount <= 0:
            raise ValueError("must be positive")
    except ValueError:
        rejected.append(number)
    else:
        total += amount
print(total, "rejected rows", rejected)

# ### Inventory quantity validation

# %%
def remove(stock, name, count):
    if count <= 0:
        raise ValueError("Count must be positive")
    if stock[name] < count:
        raise ValueError(f"Only {stock[name]} {name} left")
    stock[name] -= count

stock = {"pen": 3}
for name, count in [("pen", 2), ("pen", 5), ("ink", 1)]:
    try:
        remove(stock, name, count)
        print("ok", stock)
    except KeyError:
        print("Unknown item", name)
    except ValueError as error:
        print(error)

# **Common mistake.** Returning 0 when a conversion fails. A zero looks like real data and will quietly spoil a total or an average.

# ## Watch the path of an exception
#
# Type a value and run it. The chart lights up the route Python really took through the statement. The program is executed for you each time, so the path is a recording and not a guess.
#
# The course website has an interactive version of this step.
#
# ### Inputs worth trying
#
# - `2` succeeds and passes through `else`.
# - `0` causes a ZeroDivisionError.
# - `two` causes a ValueError.
# - `9` causes an IndexError that no handler matches. `finally` still runs, and then the exception leaves the program.
#
# ### Summary of the routes
#
# - No exception: `try`, `else`, `finally`, continue.
# - Handled exception: part of `try`, `except`, `finally`, continue.
# - Unhandled exception: part of `try`, `finally`, then outwards to the caller.
#
# **Common mistake.** Assuming that `finally` means the program recovered. Look for a matching `except` before you say execution continues.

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

# ### X01. Divide two text inputs or return invalid for bad text and zero for a zero divisor
# Foundational / 4 marks / about 6 minutes / Try and except
#
# Divide two text inputs or return invalid for bad text and zero for a zero divisor.
#
# Signature: `safe(a,b)`
#
# Argument types in the tests: str, str. Return the result and do not print it.
#
# Sample results:
# - `safe('6', '2')` returns `3.0`
# - `safe('x', '3')` returns `'invalid'`

# %%
def safe(a,b):
    pass

# %%
check([
    ("safe('6', '2')", 3.0),
    ("safe('x', '3')", 'invalid'),
    ("safe('2', '0')", 'zero'),
])

# ### X02. Return first valid floating-point entry or None
# Foundational / 4 marks / about 6 minutes / Try and except
#
# Return first valid floating-point entry or None.
#
# Signature: `first(seq)`
#
# Argument types in the tests: list. Return the result and do not print it.
#
# Sample results:
# - `first(['?', '2.3'])` returns `2.3`
# - `first([])` returns `None`

# %%
def first(seq):
    pass

# %%
check([
    ("first(['?', '2.3'])", 2.3),
    ('first([])', None),
    ("first(['bad'])", None),
])

# ### X03. Check grade text returning invalid for bad numbers, range for out-of-bounds or the mark
# Foundational / 4 marks / about 6 minutes / Exceptions
#
# Check grade text returning invalid for bad numbers, range for out-of-bounds or the mark.
#
# Signature: `mark(s)`
#
# Argument types in the tests: str. Return the result and do not print it.
#
# Sample results:
# - `mark('101')` returns `'range'`
# - `mark('90')` returns `90`

# %%
def mark(s):
    pass

# %%
check([
    ("mark('101')", 'range'),
    ("mark('90')", 90),
    ("mark('bad')", 'invalid'),
    ("mark('-1')", 'range'),
])

# ### X04. Return the stored value including None or absent for a missing key
# Foundational / 4 marks / about 6 minutes / Try and except
#
# Return the stored value including None or absent for a missing key.
#
# Signature: `lookup(d,k)`
#
# Argument types in the tests: dict, str. Return the result and do not print it.
#
# Sample results:
# - `lookup({'a': None}, 'a')` returns `None`
# - `lookup({}, 'b')` returns `'absent'`

# %%
def lookup(d,k):
    pass

# %%
check([
    ("lookup({'a': None}, 'a')", None),
    ("lookup({}, 'b')", 'absent'),
])

# ### X05. Return a list member using signed positions or outside for bad indices
# Foundational / 4 marks / about 6 minutes / Try and except
#
# Return a list member using signed positions or outside for bad indices.
#
# Signature: `member(a,i)`
#
# Argument types in the tests: list, int. Return the result and do not print it.
#
# Sample results:
# - `member([1], -1)` returns `1`
# - `member([], 0)` returns `'outside'`

# %%
def member(a,i):
    pass

# %%
check([
    ('member([1], -1)', 1),
    ('member([], 0)', 'outside'),
    ('member([2], 4)', 'outside'),
])

# ### X06. Return a new empty ledger if the supplied virtual file map has no ledger key
# Foundational / 4 marks / about 6 minutes / Reading and writing files
#
# Return a new empty ledger if the supplied virtual file map has no ledger key.
#
# Signature: `ledger(files)`
#
# Argument types in the tests: dict. Return the result and do not print it.
#
# Sample results:
# - `ledger({})` returns `''`
# - `ledger({'ledger': 'A'})` returns `'A'`

# %%
def ledger(files):
    pass

# %%
check([
    ('ledger({})', ''),
    ("ledger({'ledger': 'A'})", 'A'),
])

# ### X07. Accept finite positive decimal expenses as normalized strings or None
# Foundational / 4 marks / about 6 minutes / Exceptions
#
# Accept finite positive decimal expenses as normalized strings or None.
#
# Signature: `expense(s)`
#
# Argument types in the tests: str. Return the result and do not print it.
#
# Sample results:
# - `expense('7.5')` returns `'7.5'`
# - `expense('NaN')` returns `None`

# %%
def expense(s):
    pass

# %%
check([
    ("expense('7.5')", '7.5'),
    ("expense('NaN')", None),
    ("expense('bad')", None),
    ("expense('-2')", None),
])

# ### X08. Validate quantity accepting nonnegative integer text only
# Foundational / 4 marks / about 6 minutes / Try and except
#
# Validate quantity accepting nonnegative integer text only. Return None when the input is refused or there is no result.
#
# Signature: `quantity(s)`
#
# Argument types in the tests: str. Return the result and do not print it.
#
# Sample results:
# - `quantity('0')` returns `0`
# - `quantity('-1')` returns `None`

# %%
def quantity(s):
    pass

# %%
check([
    ("quantity('0')", 0),
    ("quantity('-1')", None),
    ("quantity('three')", None),
    ("quantity('3.5')", None),
])

# ### X09. Classify the failed operation when taking a reciprocal of an indexed number
# Foundational / 4 marks / about 6 minutes / Exceptions
#
# Classify the failed operation when taking a reciprocal of an indexed number.
#
# Signature: `reciprocal(a,i)`
#
# Argument types in the tests: list, int. Return the result and do not print it.
#
# Sample results:
# - `reciprocal([], 0)` returns `'IndexError'`
# - `reciprocal([0], 0)` returns `'ZeroDivisionError'`

# %%
def reciprocal(a,i):
    pass

# %%
check([
    ('reciprocal([], 0)', 'IndexError'),
    ('reciprocal([0], 0)', 'ZeroDivisionError'),
    ('reciprocal([2], 0)', 0.5),
])

# ### X10. Record parse success with else and cleanup with finally
# Foundational / 4 marks / about 6 minutes / Try and except
#
# Record parse success with else and cleanup with finally.
#
# Signature: `events(s)`
#
# Argument types in the tests: str. Return the result and do not print it.
#
# Sample results:
# - `events('1')` returns `['ok', 'closed']`
# - `events('?')` returns `['bad', 'closed']`

# %%
def events(s):
    pass

# %%
check([
    ("events('1')", ['ok', 'closed']),
    ("events('?')", ['bad', 'closed']),
])

# ### X11. Return a specific validation message for a negative age or the age
# Foundational / 4 marks / about 6 minutes / Exceptions
#
# Return a specific validation message for a negative age or the age.
#
# Signature: `age(n)`
#
# Argument types in the tests: int. Return the result and do not print it.
#
# Sample results:
# - `age(-1)` returns `'Negative age'`
# - `age(0)` returns `0`

# %%
def age(n):
    pass

# %%
check([
    ('age(-1)', 'Negative age'),
    ('age(0)', 0),
    ('age(80)', 80),
])

# ### X12. Find the number of accepted conversions versus rejections
# Foundational / 4 marks / about 6 minutes / Try and except
#
# Find the number of accepted conversions versus rejections.
#
# Signature: `counts(a)`
#
# Argument types in the tests: list. Return the result and do not print it.
#
# Sample results:
# - `counts(['3', 'bad', '7'])` returns `(2, 1)`
# - `counts([])` returns `(0, 0)`

# %%
def counts(a):
    pass

# %%
check([
    ("counts(['3', 'bad', '7'])", (2, 1)),
    ('counts([])', (0, 0)),
    ('counts([None])', (0, 1)),
])

# ### X13. Decode a missing optional attribute as unknown
# Foundational / 4 marks / about 6 minutes / Exceptions
#
# Decode a missing optional attribute as unknown.
#
# Signature: `upper(x)`
#
# Argument types in the tests: NoneType or int or str. Return the result and do not print it.
#
# Sample results:
# - `upper('ok')` returns `'OK'`
# - `upper(None)` returns `'unknown'`

# %%
def upper(x):
    pass

# %%
check([
    ("upper('ok')", 'OK'),
    ('upper(None)', 'unknown'),
    ('upper(5)', 'unknown'),
])

# ### X14. Read a numeric setting from a dictionary, missing defaults to 10 and invalid to None
# Foundational / 4 marks / about 6 minutes / Try and except
#
# Read a numeric setting from a dictionary, missing defaults to 10 and invalid to None.
#
# Signature: `setting(d)`
#
# Argument types in the tests: dict. Return the result and do not print it.
#
# Sample results:
# - `setting({})` returns `10`
# - `setting({'n': 'bad'})` returns `None`

# %%
def setting(d):
    pass

# %%
check([
    ('setting({})', 10),
    ("setting({'n': 'bad'})", None),
    ("setting({'n': '9'})", 9),
])

# ### X15. Report the first invalid input position starting at one or zero for success
# Foundational / 4 marks / about 6 minutes / Exceptions
#
# Report the first invalid input position starting at one or zero for success.
#
# Signature: `bad_position(rows)`
#
# Argument types in the tests: list. Return the result and do not print it.
#
# Sample results:
# - `bad_position(['2', 'a'])` returns `2`
# - `bad_position([])` returns `0`

# %%
def bad_position(rows):
    pass

# %%
check([
    ("bad_position(['2', 'a'])", 2),
    ('bad_position([])', 0),
    ("bad_position(['1'])", 0),
])

# ### X16. Skip malformed pairs and sum valid quotients
# Foundational / 4 marks / about 6 minutes / Try and except
#
# Skip malformed pairs and sum valid quotients.
#
# Signature: `ratios(pairs)`
#
# Argument types in the tests: list. Return the result and do not print it.
#
# Sample results:
# - `ratios([(2, 1), (3, 0), ('x', 4)])` returns `2.0`
# - `ratios([])` returns `0`

# %%
def ratios(pairs):
    pass

# %%
check([
    ("ratios([(2, 1), (3, 0), ('x', 4)])", 2.0),
    ('ratios([])', 0),
])

# ### X17. Turn missing item references into a readable order warning
# Foundational / 4 marks / about 6 minutes / Exceptions
#
# Turn missing item references into a readable order warning.
#
# Signature: `order(d,k)`
#
# Argument types in the tests: dict, str. Return the result and do not print it.
#
# Sample results:
# - `order({}, 'P')` returns `'Missing P'`
# - `order({'P': 4}, 'P')` returns `4`

# %%
def order(d,k):
    pass

# %%
check([
    ("order({}, 'P')", 'Missing P'),
    ("order({'P': 4}, 'P')", 4),
])

# ### X18. Use an assertion in a test to return whether a number is strictly positive
# Foundational / 4 marks / about 6 minutes / Testing and assertions
#
# Use an assertion in a test to return whether a number is strictly positive.
#
# Signature: `positive(n)`
#
# Argument types in the tests: int. Return the result and do not print it.
#
# Sample results:
# - `positive(1)` returns `True`
# - `positive(0)` returns `False`

# %%
def positive(n):
    pass

# %%
check([
    ('positive(1)', True),
    ('positive(0)', False),
    ('positive(-2)', False),
])

# ### X19. Report an absent optional module without failing the program
# Foundational / 4 marks / about 6 minutes / Exceptions
#
# Report an absent optional module without failing the program.
#
# Signature: `module(name)`
#
# Argument types in the tests: str. Return the result and do not print it.
#
# Sample results:
# - `module('math')` returns `True`
# - `module('missing_demo_47')` returns `False`

# %%
def module(name):
    pass

# %%
check([
    ("module('math')", True),
    ("module('missing_demo_47')", False),
])

# ### X20. Return a cleanup log even when parsing a list of bad values
# Foundational / 4 marks / about 6 minutes / Try and except
#
# Return a cleanup log even when parsing a list of bad values.
#
# Signature: `attempts(a)`
#
# Argument types in the tests: list. Return the result and do not print it.
#
# Sample results:
# - `attempts(['x', '3'])` returns `['tried', 'tried']`
# - `attempts([])` returns `[]`

# %%
def attempts(a):
    pass

# %%
check([
    ("attempts(['x', '3'])", ['tried', 'tried']),
    ('attempts([])', []),
])

# ### X21. Convert an invalid lookup into its nearest exception family
# Foundational / 4 marks / about 6 minutes / Exceptions
#
# Convert an invalid lookup into its nearest exception family.
#
# Signature: `family(a,i)`
#
# Argument types in the tests: list, int or list, str. Return the result and do not print it.
#
# Sample results:
# - `family([], 0)` returns `'lookup'`
# - `family([1], 'a')` returns `'type'`

# %%
def family(a,i):
    pass

# %%
check([
    ('family([], 0)', 'lookup'),
    ("family([1], 'a')", 'type'),
    ('family([2], 0)', 2),
])

# ### X22. Keep only the valid integer prefix before the first failed conversion
# Foundational / 4 marks / about 6 minutes / Try and except
#
# Keep only the valid integer prefix before the first failed conversion.
#
# Signature: `prefix_int(a)`
#
# Argument types in the tests: list. Return the result and do not print it.
#
# Sample results:
# - `prefix_int(['1', 'x', '2'])` returns `[1]`
# - `prefix_int([])` returns `[]`

# %%
def prefix_int(a):
    pass

# %%
check([
    ("prefix_int(['1', 'x', '2'])", [1]),
    ('prefix_int([])', []),
])

# ### X23. Classify invalid JSON separately from a non-list document
# Foundational / 4 marks / about 6 minutes / Exceptions
#
# Classify invalid JSON separately from a non-list document.
#
# Signature: `kind(s)`
#
# Argument types in the tests: str. Return the result and do not print it.
#
# Sample results:
# - `kind('[')` returns `'invalid'`
# - `kind('{}')` returns `'other'`

# %%
def kind(s):
    pass

# %%
check([
    ("kind('[')", 'invalid'),
    ("kind('{}')", 'other'),
    ("kind('[3]')", 'list'),
])

# ### X24. Compute a numeric remainder or return both exception type and attempted denominator
# Foundational / 4 marks / about 6 minutes / Try and except
#
# Compute a numeric remainder or return both exception type and attempted denominator.
#
# Signature: `remainder(a,b)`
#
# Argument types in the tests: int, int. Return the result and do not print it.
#
# Sample results:
# - `remainder(8, 0)` returns `('ZeroDivisionError', 0)`
# - `remainder(9, 4)` returns `1`

# %%
def remainder(a,b):
    pass

# %%
check([
    ('remainder(8, 0)', ('ZeroDivisionError', 0)),
    ('remainder(9, 4)', 1),
])

# ### X25. Return the original total unchanged when any transaction cannot be parsed
# Foundational / 4 marks / about 6 minutes / Exceptions
#
# Return the original total unchanged when any transaction cannot be parsed.
#
# Signature: `atomic(start,moves)`
#
# Argument types in the tests: int, list. Return the result and do not print it.
#
# Sample results:
# - `atomic(5, ['3', 'x'])` returns `5`
# - `atomic(5, ['3'])` returns `8`

# %%
def atomic(start,moves):
    pass

# %%
check([
    ("atomic(5, ['3', 'x'])", 5),
    ("atomic(5, ['3'])", 8),
    ('atomic(5, [])', 5),
])

# ## Quick checks
# - `int("12a")` stops a program. Which of the kinds is it?
# - A traceback mentions three lines of your file. Which one raised the exception?
# - In the first example, what is the value of `number` after the handler has run?
# - Which single handler would catch both a missing file and a file you may not open?
# - If the first matching handler raises a new exception, will a later handler of the same `try` catch it?
# - Does `else` run when an `except` block has handled the problem?
# - In what order do the clauses run after a handled exception?
# - What happens to the lines after a `raise` in the same block?
# - Why is `print("Error!")` a poor handler?
# - In the expense example, why is `total += amount` in the `else` block?
# - Which block appears in all three routes, apart from `try`?

# ## Self-assessment
# - Which task took the longest, and which rule would have helped?
# - Repeat every task you could not finish without looking at the solution, on a different day.
# - Move on when you can solve four out of five tasks unaided.

=== C-1 | Four kinds of trouble | 13 | Essential instructor-led content | 20 | 27 | tutorial/errors | 06_exception_handling
The word error covers several different situations. Naming the right one tells you where to look.

## Syntax errors
Python cannot understand the file, so nothing runs, not even the correct lines above the mistake.

```error
print("start")
if 5 > 3
    print("yes")
```

## Runtime errors
The program is valid Python and starts normally. Then one operation turns out to be impossible.

```error
print("start")
print(10 / 0)
print("end")
```

`start` was printed before the failure. That is how you tell a runtime error from a syntax error.

## Logical errors
The program finishes without complaint and the answer is wrong. Python cannot help, because it does not know what you meant.

```run
a = 60
b = 90
print("Average:", a + b / 2)
```

The average of 60 and 90 is 75. The division happened before the addition. Only a test with a known answer reveals this.

## Exceptions
An exception is the object Python creates when a runtime error occurs. It carries a type, such as ZeroDivisionError, and a message. If no code handles it, the program stops and prints a traceback. The rest of this module is about handling it.

! Calling every problem a syntax error. If any output appeared first, the syntax was fine.
? `int("12a")` stops a program. Which of the kinds is it?
= A runtime error. The line is valid Python, but the conversion fails when it runs and raises ValueError.

=== C-2 | Reading a traceback | 13 | Essential instructor-led content | 20 | 29 | tutorial/errors | 06_exception_handling
A traceback looks alarming and is actually a map. Read it from the bottom up.

```show
Traceback (most recent call last):
  File "shop.py", line 9, in <module>
    print(average([]))
  File "shop.py", line 2, in average
    return sum(prices) / len(prices)
ZeroDivisionError: division by zero
```

- Exception type: the word at the start of the last line, ZeroDivisionError.
- Error message: the rest of the last line, division by zero.
- File name and line number: `shop.py`, line 2, in the last pair above the message.
- Function name: `average`. The outermost level is shown as `<module>`.
- The call that led there: line 9, one step up.

## The failing line is not always the cause
Line 2 is where the division failed. The root cause is on line 9, which passed an empty list. Follow the values upwards until you reach the first one that should not have been there.

```error
def average(prices):
    return sum(prices) / len(prices)

def report(prices):
    return "Average " + str(average(prices))

print(report([]))
```

## A reading routine
- Read the last line. Say the type and message aloud.
- Find the lowest line that is in your own file.
- Ask what each name on that line holds.
- Move up one level at a time if those values arrived from somewhere else.

! Reading only the first line and editing the code at random. The first line is the same in every traceback.
? A traceback mentions three lines of your file. Which one raised the exception?
= The lowest one, closest to the error message. The ones above it are the calls that led there.

=== C-3 | try and except | 13 | Essential instructor-led content | 25 | 28 | tutorial/errors, reference/compound_stmts | 06_exception_handling
Some failures are expected. People type letters into number boxes and files go missing. An exception handler lets the program respond and carry on.

```run in=twelve
try:
    number = int(input("Enter a number: "))
    print(number)
except ValueError:
    print("Please enter a valid number.")
```

## Line by line
- `try:` marks the protected block. Python runs it normally.
- `number = int(input(...))` reads text and converts it. With `twelve`, `int` raises ValueError here.
- `print(number)` is skipped. Python leaves the `try` block at the point of failure and does not come back.
- `except ValueError:` is compared with the type of the exception. It matches, so its block runs.
- The program then continues after the whole statement.

With the input 12, the conversion succeeds, 12 is printed, and the `except` block is ignored.

## Only the matching type is caught
```error
try:
    print(10 / 0)
except ValueError:
    print("bad value")
```

ZeroDivisionError is not a ValueError, so the handler does not apply and the exception continues outwards.

## Keep the protected block small
```run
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
```

One line can fail, so one line is protected. The handler is inside the loop, so a bad entry costs one pass and not the whole total.

! Wrapping the whole program in one `try`. When something fails you no longer know which line it was.
? In the first example, what is the value of `number` after the handler has run?
= It has none. The assignment never completed, so using `number` afterwards would raise a NameError.

=== C-4 | Common exceptions reference | 13 | Independent homework | 30 | 27 | library/exceptions | 06_exception_handling
Fifteen exceptions cover almost everything an introductory course will meet. Search by name or by symptom. Each entry shows broken code, the message Python really printed when the entry was built, a correction and a short challenge you can run.

:::exceptions

## They form families
IndexError and KeyError are both kinds of LookupError. ZeroDivisionError and OverflowError are kinds of ArithmeticError. FileNotFoundError and PermissionError are kinds of OSError. A handler for the family catches every member.

```run
for source, key in (([1, 2], 5), ({"a": 1}, "z")):
    try:
        print(source[key])
    except LookupError as error:
        print(type(error).__name__)
```

! Memorising messages word for word. Wording changes between Python versions. The exception type is what your code relies on.
? Which single handler would catch both a missing file and a file you may not open?
= `except OSError:`. FileNotFoundError and PermissionError are both subclasses of it.

=== C-5 | Several except blocks | 13 | Essential instructor-led content | 20 | 28 | tutorial/errors | 06_exception_handling
Different failures deserve different answers. List one handler for each. Python checks them from top to bottom and runs the first that matches, and only that one.

```run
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
```

## One response for several types
```run
for value in ["8", "0", "x"]:
    try:
        print(24 / int(value))
    except (ValueError, ZeroDivisionError):
        print("cannot use", value)
```

Write the types as a tuple in parentheses. It works in every version of Python 3.

## Order matters
Put the most specific handler first. A parent class placed above its child catches everything, and the child's block can never run.

```run
try:
    {"a": 1}["b"]
except LookupError:
    print("general")
except KeyError:
    print("never reached")
```

## Avoid catching everything
```run
def area(w, h):
    try:
        return widht * h
    except:
        return 0

print(area(3, 4))
```

The misspelled name raises NameError, and the bare `except` hides it. You now have a wrong answer and no clue. Name the exceptions you expect and let the others be seen.

! Writing `except Exception: pass`. The failure still happened. You have only removed the evidence.
? If the first matching handler raises a new exception, will a later handler of the same `try` catch it?
= No. Handlers protect only the `try` block, not each other.

=== C-6 | The else clause | 13 | Guided classroom exercises | 15 | 28 | tutorial/errors | 06_exception_handling
The `else` block runs only when the `try` block finished without an exception. It is the place for work that should follow a success but does not itself need protection.

```run
for text in ["42", "4x"]:
    try:
        number = int(text)
    except ValueError:
        print(text, "is not a number")
    else:
        print("half is", number / 2)
```

## Why not put it all in try?
Compare two versions of the same task.

```run
settings = {"size": "10"}

def load(key):
    try:
        size = int(settings[key])
    except KeyError:
        return "no such setting"
    else:
        return size * 2

print(load("size"), load("colour"))
```

If `size * 2` lived in the `try` block and raised a KeyError of its own, the handler would report a missing setting that is not missing. `else` keeps the net under one operation.

## When else does not run
- An exception occurred, whether or not it was handled.
- The `try` block left early with `return`, `break` or `continue`.

! Confusing this with the `else` of an `if`. Read it as if nothing went wrong.
? Does `else` run when an `except` block has handled the problem?
= No. It runs only if there was no exception at all.

=== C-7 | The finally clause | 13 | Essential instructor-led content | 20 | 28 | tutorial/errors | 06_exception_handling
`finally` holds work that must happen on every route out of the statement: success, handled failure, unhandled failure and even `return`.

```run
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
```

## With an unhandled exception
```error
try:
    print("open")
    int("x")
finally:
    print("close")
```

`close` is printed first. Then the exception continues, because nobody handled it. `finally` tidies up. It does not rescue.

## With return
```run
def fetch():
    try:
        return "data"
    finally:
        print("cleanup")

print(fetch())
```

The return value is ready, the cleanup runs, and then the caller receives the value.

## Releasing a resource
```run
file = open("notes.txt", "w", encoding="utf-8")
try:
    file.write("hello")
finally:
    file.close()
print(file.closed)
```

For files, a `with` block does the same job in fewer lines. You will meet it in the files module.

! Putting `return` inside `finally`. It replaces the original return value and swallows the exception. Recent versions of Python warn about it.
? In what order do the clauses run after a handled exception?
= Part of `try`, then the matching `except`, then `finally`. `else` is skipped.

=== C-8 | Raising exceptions | 13 | Essential instructor-led content | 20 | 27 | tutorial/errors, reference/simple_stmts | 06_exception_handling
Your own functions can refuse bad data. `raise` stops the function immediately and sends an exception to the caller.

```run
def validate_age(age):
    if age < 0:
        raise ValueError("Age cannot be negative")
    return age

print(validate_age(30))
try:
    validate_age(-4)
except ValueError as error:
    print("Rejected:", error)
```

## Why not just print a message?
A printed message goes to the screen and the program carries on with the bad value. An exception cannot be ignored by accident. The function reports the problem and the caller decides what to do about it.

## Choose a fitting type
- The type is right but the value is not acceptable: ValueError.
- The value is of the wrong type: TypeError.
- A key or position does not exist: KeyError or IndexError.

```run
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
```

## Check before you change anything
```run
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
```

The check comes first, so a refused withdrawal leaves the balance untouched.

! Writing `return ValueError("...")`. That hands back an exception object as if it were a normal answer. Use `raise`.
? What happens to the lines after a `raise` in the same block?
= They do not run. Control leaves the function unless a handler inside it catches the exception.

=== C-9 | Exception objects and logging | 13 | Guided classroom exercises | 20 | 27 | tutorial/errors, library/logging | 06_exception_handling
`except ValueError as error` gives the exception a name. You can print it, inspect its type or record it.

```run
try:
    int("7.5")
except ValueError as error:
    print("Message:", error)
    print("Type:", type(error).__name__)
    print("Arguments:", error.args)
```

## Write for the person using the program
```run
def read_price(text):
    try:
        return float(text)
    except ValueError:
        raise ValueError(f"'{text}' is not a price. Try a number such as 12.50") from None

try:
    read_price("ten")
except ValueError as error:
    print(error)
```

The new message says what was wrong and what to do next. `from None` hides the technical message that caused it.

## Keep a record for the programmer
```run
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
```

The user sees a calm sentence. The log keeps the detail.

## The name disappears
The variable after `as` exists only inside the handler. If you need it later, copy it to another name.

! Comparing the message text to decide what to do, as in `if str(error) == "..."`. Use the exception type.
? Why is `print("Error!")` a poor handler?
= It gives the user nothing to act on and gives the programmer nothing to investigate.

=== C-10 | Practical exception handling | 13 | Guided classroom exercises | 40 | 28 | tutorial/errors | 06_exception_handling
Eight small programs you can reuse. In each one, find the line that can fail before you read the handler.

## Safe division calculator
```run
def divide(a, b):
    try:
        return float(a) / float(b)
    except ValueError:
        return "Enter numbers only"
    except ZeroDivisionError:
        return "Cannot divide by zero"

print(divide("9", "2"), divide("9", "0"), divide("nine", "2"), sep=" | ")
```

## Numeric input validator
```run in=ten;10
def ask_int(prompt, attempts=3):
    for _ in range(attempts):
        try:
            return int(input(prompt))
        except ValueError:
            print("Whole numbers only.")
    raise ValueError("No valid number entered")

print(ask_int("Quantity: "))
```

## Student grade validator
```run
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
```

## Safe dictionary lookup
```run
phones = {"Mona": "555-0101"}
try:
    print(phones["Omar"])
except KeyError as error:
    print("No entry for", error)
print(phones.get("Omar", "unknown"))
```

When a missing key is normal, `get` is shorter. When it signals a mistake, let the exception speak.

## Safe list access
```run
queue = ["first", "second"]
for position in (1, 5):
    try:
        print(queue[position])
    except IndexError:
        print("Only", len(queue), "in the queue")
```

## Missing file recovery
```run
def load_names(path):
    try:
        with open(path, encoding="utf-8") as file:
            return file.read().splitlines()
    except FileNotFoundError:
        return []

print(load_names("class.txt"))
```

## Invalid expense amount recovery
```run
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
```

## Inventory quantity validation
```run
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
```

! Returning 0 when a conversion fails. A zero looks like real data and will quietly spoil a total or an average.
? In the expense example, why is `total += amount` in the `else` block?
= It should run only for accepted amounts, and it is not the operation being protected.

=== C-11 | Watch the path of an exception | 13 | Guided classroom exercises | 20 | 28 | tutorial/errors | 06_exception_handling
Type a value and run it. The chart lights up the route Python really took through the statement. The program is executed for you each time, so the path is a recording and not a guess.

:::flow

## Inputs worth trying
- `2` succeeds and passes through `else`.
- `0` causes a ZeroDivisionError.
- `two` causes a ValueError.
- `9` causes an IndexError that no handler matches. `finally` still runs, and then the exception leaves the program.

## Summary of the routes
- No exception: `try`, `else`, `finally`, continue.
- Handled exception: part of `try`, `except`, `finally`, continue.
- Unhandled exception: part of `try`, `finally`, then outwards to the caller.

! Assuming that `finally` means the program recovered. Look for a matching `except` before you say execution continues.
? Which block appears in all three routes, apart from `try`?
= `finally`.

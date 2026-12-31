=== T-1 | Testing and assertions | 7 | Essential instructor-led content | 30 | 30 | library/unittest, library/doctest, reference/simple_stmts | 09_testing_and_assertions
Running a program once and liking the answer is not a test. A test states the expected result before the code runs, and it can be repeated after every change.

## assert
```run
def average(numbers):
    return sum(numbers) / len(numbers)

assert average([4, 6]) == 5
assert average([7]) == 7, "one number is its own average"
print("all passed")
```

`assert condition, message` does nothing when the condition is true. When it is false, it raises AssertionError with the message.

```error
def largest(numbers):
    best = 0
    for n in numbers:
        if n > best:
            best = n
    return best

assert largest([3, 9, 2]) == 9
assert largest([-5, -2]) == -2, f"got {largest([-5, -2])}"
```

The first test passes and the second reveals the mistake: starting `best` at 0 is wrong when every number is negative.

## Choosing cases
- An ordinary case, so you know the main idea works.
- The boundaries: the first and last accepted values and the ones just outside.
- An empty input, a single item and repeated items.
- Invalid input, with a decision about what should happen.

## Testing that an exception is raised
```run
def pay(amount):
    if amount <= 0:
        raise ValueError("amount must be positive")
    return amount

try:
    pay(0)
except ValueError:
    print("refused, as expected")
else:
    raise AssertionError("pay(0) should have been refused")
```

## Doctest: examples that check themselves
```run
import doctest

def initials(name):
    """Return the first letter of each word.

    >>> initials("mona ali")
    'MA'
    >>> initials("")
    ''
    """
    return "".join(word[0].upper() for word in name.split())

print(doctest.run_docstring_examples(initials, {"initials": initials}))
```

No failures are reported, so only the `None` returned by the call is printed. Change `'MA'` to `'M'` and run it again to see a failure report.

## unittest for larger programs
```run
import io
import unittest

def discount(price, rate):
    return round(price * (1 - rate), 2)

class DiscountTests(unittest.TestCase):
    def test_ordinary(self):
        self.assertEqual(discount(200, 0.25), 150)

    def test_no_discount(self):
        self.assertEqual(discount(80, 0), 80)

suite = unittest.defaultTestLoader.loadTestsFromTestCase(DiscountTests)
result = unittest.TextTestRunner(stream=io.StringIO()).run(suite)
print(result.testsRun, "tests,", len(result.failures), "failures")
```

Each method whose name starts with `test` is a separate check. In a file, you would run `python -m unittest` in the terminal. Both course projects are tested this way.

## assert is for programmers, not users
Python can be started with an option that removes every `assert`. Use `raise` to reject bad input, and `assert` to check your own reasoning.

! Copying the program's output into the test as the expected value. If the program is wrong, the test now protects the mistake. Work the answer out by hand.
? A function should accept marks from 0 to 100. Which four values test the boundaries?
= -1, 0, 100 and 101.

=== T-2 | Debugging by tracing | 7 | Exam preparation | 30 | 29 | tutorial/errors, library/pdb | 10_code_tracing
To trace a program is to be the computer: execute one line at a time and write down every change. It is the skill behind most exam marks, and it is also how you find logical errors.

## Draw the table first
One column for each variable, one for the condition and one for the output. Add a row whenever a value changes.

```run
total = 0
n = 4
while n > 0:
    if n % 2 == 0:
        total += n
    n -= 1
print(total)
```

- n = 4: even, so total becomes 4. n becomes 3.
- n = 3: odd, so total stays at 4. n becomes 2.
- n = 2: even, so total becomes 6. n becomes 1.
- n = 1: odd. n becomes 0.
- n = 0: the condition is false. Print 6.

Check your table with the Python Code Tracer. It runs the program and records every step, so it shows what Python did and not what we expected.

## Find the first wrong value
```run
prices = [10, 20, 30]
total = 0
for i in range(1, len(prices)):
    total += prices[i]
    print("i =", i, "total =", total)
print(total)
```

The expected total is 60, and the result is 50. The trace shows that `i` never had the value 0. The fault is in the `range`, not in the addition.

## A repeatable method
- Reproduce the problem with the smallest input that still fails.
- Predict the values at a point halfway through the program.
- Print or inspect them. Are they right? The fault is later. Wrong? It is earlier.
- Change one thing and run the failing case again.
- Keep the case as a test.

## The debugger in VS Code
Click beside a line number to set a breakpoint and press F5. F10 runs the current line, and F11 enters a function call. The Variables panel is your trace table, filled in for you.

! Changing several lines at once. If the result improves you will not know why, and if it gets worse you will not know which change to undo.
? Why is the first wrong value more useful than the final wrong answer?
= Everything before it was correct, so the fault lies between the last right value and the first wrong one.

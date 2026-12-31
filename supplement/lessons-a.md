=== A-1 | Understanding while loops | 7 | Essential instructor-led content | 25 | 10 | tutorial/controlflow, reference/compound_stmts | 01_while_loops
A `for` loop is given its work in advance. It visits each member of a sequence and stops when the sequence runs out. A `while` loop is given a question instead. Before every pass it asks whether a condition is true, and it keeps going for as long as the answer is yes.

That makes `while` the right tool when you cannot say beforehand how many passes you need. How many guesses will a player take? How many months until a loan is repaid? You know the rule for stopping, not the number of repetitions.

```run
count = 1

while count <= 5:
    print(count)
    count += 1
```

## Line by line
- `count = 1` runs once. It creates the loop variable. Without it, the first test would raise a NameError.
- `while count <= 5:` is tested before every pass, including the first. If it is false at the start, the body never runs.
- `print(count)` is the work of the loop. It uses the value that just passed the test.
- `count += 1` moves the variable towards the stopping point. Remove it and the condition stays true for ever.

After the body finishes, Python jumps back to the `while` line, not to the line after it. The last thing that happens in this loop is a test that fails. The body runs five times, but the condition is tested six times.

:::loop-table

## The three parts every while loop needs
- A starting value, set before the loop.
- A condition that can become false.
- An update inside the body that moves towards that moment.

When you trace a loop on paper, write one column for each of the three. Most exam mistakes come from updating one column too early.

## The value after the loop
Students often say that `count` finishes at 5. The loop stopped because the test failed, so `count` must hold a value that fails it.

```run
count = 1
while count <= 5:
    count += 1
print(count)
```

## for or while?
```run
for day in ["Mon", "Tue", "Wed"]:
    print(day)

balance = 1000
months = 0
while balance > 0:
    balance -= 300
    months += 1
print(months)
```

The first loop has three known members, so `for` is clearer. In the second, the number of months is the answer you are looking for, so `while` fits.

! Writing `while count < 5` when the task says up to and including 5. Test the boundary by hand: ask what happens when `count` is exactly 5.
? A loop starts with `n = 10` and the header `while n < 10:`. How many times does the body run?
= Zero. The condition is tested before the first pass and 10 is not less than 10.

=== A-2 | while True and menus | 7 | Guided classroom exercises | 25 | 10 | tutorial/controlflow | 01_while_loops
`while True:` never fails its own test. On its own that is an endless loop. Paired with a reachable `break`, it is a tidy way to write a program that runs until the user decides to leave.

Use it when the decision to stop is made in the middle of the body. A menu is the classic case: you have to ask first, and only then can you know whether the answer was quit.

## A calculator menu
```run in=add;4;5;sub;9;2;quit
total = 0

while True:
    choice = input("add, sub or quit: ")
    if choice == "quit":
        break
    if choice not in ("add", "sub"):
        print("Unknown choice")
        continue
    a = int(input("First: "))
    b = int(input("Second: "))
    total = a + b if choice == "add" else a - b
    print("Result:", total)

print("Goodbye")
```

The exit test comes before any other work, so quitting never asks for numbers. The unknown choice uses `continue` to return to the prompt.

## A shopping cart
```run in=pen;ink;undo;done
cart = []
while True:
    item = input("Item, undo or done: ")
    if item == "done":
        break
    if item == "undo":
        if cart:
            cart.pop()
        continue
    cart.append(item)
print(cart)
```

Notice the inner `if cart:`. Undoing an empty cart must not crash the menu. A loop that talks to a person has to survive every answer that person can type.

## An inventory menu
```run in=in 5;out 3;out 9;stop
stock = 0
while True:
    command = input("in N, out N or stop: ").split()
    if command == ["stop"]:
        break
    amount = int(command[1])
    if command[0] == "in":
        stock += amount
    elif amount <= stock:
        stock -= amount
    else:
        print("Only", stock, "left")
print("Stock:", stock)
```

## Safe termination checklist
- Can you point at the line that leaves the loop?
- Is there an input that reaches that line?
- Does every other path return to a prompt instead of repeating silently?

! Placing `break` outside the `if`. The menu then ends after one pass whatever the user typed.
? Why is `while True` with `break` better here than asking for the choice once before the loop and again at the end of the body?
= The prompt appears in one place. Two copies of the same prompt drift apart when one is edited.

=== A-3 | The break statement | 7 | Essential instructor-led content | 20 | 12 | tutorial/controlflow | 02_break_and_continue
`break` ends the nearest loop at once. The rest of the body is skipped, the condition is not tested again, and Python continues with the first statement after the loop.

## Stop searching when you have the answer
```run
prices = [12, 40, 7, 55, 3]
for price in prices:
    print("checking", price)
    if price > 30:
        print("found", price)
        break
```

Only two prices are inspected. The remaining three cannot change the answer, so there is no reason to look at them.

## Leaving a while loop
```run
stock = 20
orders = [6, 5, 12, 1]
i = 0
while i < len(orders):
    if orders[i] > stock:
        print("cannot fill order", i)
        break
    stock -= orders[i]
    i += 1
print(stock)
```

This loop has two ways to end. Either every order is filled and the condition fails, or an order is too large and `break` runs. After the loop you may need to know which one happened.

## The else clause on a loop
A loop can have an `else` block. It runs only when the loop finished without a `break`. Read it as the words no break.

```run
for code in ["A1", "B2"]:
    if code == "Z9":
        print("found")
        break
else:
    print("not in the list")
```

## break inside nested loops
`break` leaves one loop, the innermost one that contains it.

```run
for row in range(3):
    for seat in range(3):
        if seat == 1:
            break
        print(row, seat)
```

The outer loop still visits all three rows. To leave both loops, put them in a function and use `return`, or set a flag that the outer loop checks.

! Expecting `break` to leave an `if`. It ignores `if` blocks and always looks for the surrounding loop.
? What does the loop `else` do when the list being searched is empty?
= It runs. The loop finished normally after zero passes, so no `break` occurred.

=== A-4 | The continue statement | 7 | Essential instructor-led content | 20 | 12 | tutorial/controlflow | 02_break_and_continue
`continue` abandons the current pass, not the loop. Python goes straight back to the top: to the next member in a `for` loop, or to the condition in a `while` loop.

## Filtering out values you do not want
```run
readings = [21, -999, 23, -999, 22]
total = 0
used = 0
for r in readings:
    if r == -999:
        continue
    total += r
    used += 1
print(total / used)
```

The sensor writes -999 when it has no reading. Skipping those early keeps the useful work at a single level of indentation.

## Skipping incomplete records
```run
rows = ["Mona,82", "", "Omar", "Lina,91"]
for row in rows:
    parts = row.split(",")
    if len(parts) != 2:
        continue
    print(parts[0], int(parts[1]))
```

Each check protects the lines below it. By the time `int` runs, there are certainly two parts.

## The trap: continue before the update
In a `for` loop the next member arrives automatically. In a `while` loop, the update is your job, and `continue` can jump over it.

```endless
n = 0
while n < 5:
    if n == 2:
        continue
    print(n)
    n += 1
```

When `n` reaches 2 the update is skipped, so `n` is still 2 on the next pass, and the next. Move the update above the `continue`:

```run
n = 0
while n < 5:
    n += 1
    if n == 2:
        continue
    print(n)
```

The printed values changed because the update now happens before the print. Moving one line means tracing the whole loop again.

! Using `continue` as the last statement of a body. It does nothing there, because the pass was ending anyway.
? In the first example, what happens to `used` when the reading is -999?
= Nothing. `continue` jumps back before `used += 1`, so the average divides by the number of real readings.

=== A-5 | Nested loops | 11 | Essential instructor-led content | 35 | 11 | tutorial/controlflow, tutorial/datastructures | 03_nested_loops
A loop body can contain any statement, including another loop. For each single pass of the outer loop, the inner loop runs from its beginning to its end.

```run
for hour in range(2):
    for minute in range(3):
        print(hour, minute)
```

Think of a clock. The minute hand completes its whole journey before the hour hand moves once.

## Counting the passes
When the inner loop always has the same length, multiply. When its length depends on the outer variable, add.

```run
square = 0
triangle = 0
for r in range(4):
    for c in range(4):
        square += 1
    for c in range(r):
        triangle += 1
print(square, triangle)
```

The square visits 4 × 4 cells. The triangle visits 0 + 1 + 2 + 3.

## A multiplication table
```run
for r in range(1, 4):
    line = ""
    for c in range(1, 4):
        line += f"{r * c:4}"
    print(line)
```

`line = ""` sits inside the outer loop and outside the inner one, so each row starts empty. Where you place the reset decides what is being collected.

## Star and number patterns
```run
for row in range(1, 5):
    print("*" * row)

for row in range(1, 4):
    for n in range(1, row + 1):
        print(n, end=" ")
    print()
```

The bare `print()` ends the line. It belongs to the outer loop, once per row.

## Walking a matrix
```run
seats = [["free", "taken", "free"],
         ["taken", "taken", "free"]]
for r, row in enumerate(seats):
    for c, state in enumerate(row):
        if state == "free":
            print("row", r, "seat", c)
```

`seats[r][c]` reads left to right: choose the row first, then the column inside it.

## Comparing every pair once
```run
scores = {"Mona": 82, "Omar": 75, "Lina": 82}
names = list(scores)
for i in range(len(names)):
    for j in range(i + 1, len(names)):
        if scores[names[i]] == scores[names[j]]:
            print(names[i], "ties with", names[j])
```

Starting `j` at `i + 1` avoids comparing a student with themselves and avoids seeing each pair twice.

## Nested while loops
```run
row = 1
while row <= 3:
    col = 1
    while col <= row:
        print(col, end="")
        col += 1
    print()
    row += 1
```

`col = 1` must be inside the outer loop. If it moves above it, the second row finds `col` already past its limit and prints nothing.

## Mixing the two kinds
```run
for name in ["cup", "pen"]:
    left = 3
    while left > 0:
        left -= 2
    print(name, left)
```

! Resetting the inner variable in the wrong place. Ask how often the reset should happen and indent it to match.
? An outer loop runs 5 times and its inner loop is `for k in range(2, 6)`. How many times does the inner body run?
= 20. The inner range has 4 members (2, 3, 4, 5) and 5 × 4 is 20.

=== A-6 | Infinite loops and how to stop them | 7 | Essential instructor-led content | 20 | 10 | tutorial/controlflow | 01_while_loops
An infinite loop is a logical error. Python raises nothing, because nothing is illegal. The program simply never reaches the next line. Learn the usual causes and you can find one by reading.

Every endless example on this page runs in a separate worker with a step limit, so it cannot freeze the website.

## Cause 1: the update is missing
```endless
n = 3
while n > 0:
    print(n)
```

## Cause 2: the update moves away from the exit
```endless
n = 3
while n > 0:
    n += 1
```

## Cause 3: the condition can be jumped over
```endless
n = 1
while n != 10:
    n += 2
```

`n` takes the values 1, 3, 5, 7, 9, 11 and never equals 10. Write `while n < 10` so that passing the target also stops the loop.

## Cause 4: the update is not in the body
```endless
n = 3
while n > 0:
    print(n)
n -= 1
```

Indentation decides what repeats. Here the update waits for a loop that never ends.

## Cause 5: continue skips the update
See the trap in the continue lesson. If a `while` body contains `continue`, check that the update has already happened above it.

## Stopping a running program
- In a terminal, press Ctrl+C. Python raises KeyboardInterrupt.
- In Google Colab, press the stop button beside the cell or choose Runtime, then Interrupt execution.
- On this website, press Stop. A run also ends by itself at the time limit.

## Finding the fault
Print the loop variable and add a temporary safety counter.

```run
n = 1
passes = 0
while n != 10:
    n += 2
    passes += 1
    if passes == 6:
        print("still looping, n =", n)
        break
```

! Changing `<` to `<=` at random until the program stops. Name the variable in the condition and find the line that changes it.
? A loop prints the correct answers and then hangs. Which part of the loop should you read first?
= The condition, together with the line that updates its variable. The body is working. The stopping rule is not.

=== A-7 | Input validation loops | 7 | Guided classroom exercises | 25 | 10 | tutorial/errors, tutorial/controlflow | 01_while_loops
People mistype. A validation loop keeps asking until the answer is usable, so the rest of the program can trust the value it receives.

## Numbers in a range
```run in=abc;130;88
while True:
    text = input("Mark 0-100: ")
    try:
        mark = int(text)
    except ValueError:
        print("Type a whole number.")
        continue
    if 0 <= mark <= 100:
        break
    print("Out of range.")
print("Saved", mark)
```

There are two separate questions. Is it a number at all? Is it an allowed number? Answer them in that order, because comparing text with 0 would raise a TypeError.

## Menu choices
```run in=x;B
choice = ""
while choice not in ("a", "b", "c"):
    choice = input("a, b or c: ").strip().lower()
print("You chose", choice)
```

Cleaning with `strip` and `lower` happens before the check, so a harmless space or capital letter is accepted.

## Sentinel-controlled input
A sentinel is a special value meaning no more data. Choose one that can never be real data.

```run in=12;30;-1
total = 0
amount = int(input("Amount, -1 to stop: "))
while amount != -1:
    total += amount
    amount = int(input("Amount, -1 to stop: "))
print(total)
```

The first read happens before the loop, so the sentinel is never added to the total.

## A limited number of attempts
```run in=1111;2222;4821
attempts = 0
while attempts < 3:
    attempts += 1
    if input("PIN: ") == "4821":
        print("Open after", attempts)
        break
else:
    print("Locked")
```

The counter goes up before the check, so a wrong answer always costs an attempt.

! Calling `int(input())` outside the `try`. The conversion is the line that fails, so it is the line that needs protection.
? Why is 0 a poor sentinel for a list of temperatures?
= Zero is a possible temperature. The loop would stop at the first real reading of 0.

=== A-8 | Choosing a loop: a comparison | 7 | Guided classroom exercises | 15 | 12 | tutorial/controlflow | 02_break_and_continue
Six tools change how often a statement runs. Pick each one below to see the same small task written with it. Read the code, predict the output, then compare.

:::compare

## return inside a loop
`return` is stronger than `break`. It leaves the loop and the function, and hands back a value.

```run
def first_even(numbers):
    for n in numbers:
        if n % 2 == 0:
            return n
    return None

print(first_even([7, 9, 4, 6]))
print(first_even([7, 9]))
```

The final `return None` belongs to the function, not to the loop. Indent it one level deeper and the function would give up after the first odd number.

## How to choose
- You have a collection or a known count: `for`.
- You have a stopping rule but no count: `while`.
- You have rows and columns, or every pair: nested loops.
- The answer is found: `break`, or `return` inside a function.
- This one member is not interesting: `continue`.

! Putting `return None` in an `else` attached to the `if`. The function then decides after looking at only the first member.
? Which of `break`, `continue` and `return` can appear outside a loop?
= Only `return`, and only inside a function. The other two raise a SyntaxError outside a loop.

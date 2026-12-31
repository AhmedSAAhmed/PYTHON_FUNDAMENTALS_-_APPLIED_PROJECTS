# # Break and continue
# **Ahmed Salama | Python Fundamentals & Applied Projects**
#
# Solution notebook. Try the student notebook first.
#
# Files created here are temporary. Download anything you want to keep. Use invented data only.

# ## Learning objectives
# - Leave a loop as soon as the answer is known.
# - Skip one item without ending the loop.
# - Choose between for, while, break, continue and return.

# ## The break statement
#
# `break` ends the nearest loop at once. The rest of the body is skipped, the condition is not tested again, and Python continues with the first statement after the loop.
#
# ### Stop searching when you have the answer

# %%
prices = [12, 40, 7, 55, 3]
for price in prices:
    print("checking", price)
    if price > 30:
        print("found", price)
        break

# Only two prices are inspected. The remaining three cannot change the answer, so there is no reason to look at them.
#
# ### Leaving a while loop

# %%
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

# This loop has two ways to end. Either every order is filled and the condition fails, or an order is too large and `break` runs. After the loop you may need to know which one happened.
#
# ### The else clause on a loop
#
# A loop can have an `else` block. It runs only when the loop finished without a `break`. Read it as the words no break.

# %%
for code in ["A1", "B2"]:
    if code == "Z9":
        print("found")
        break
else:
    print("not in the list")

# ### break inside nested loops
#
# `break` leaves one loop, the innermost one that contains it.

# %%
for row in range(3):
    for seat in range(3):
        if seat == 1:
            break
        print(row, seat)

# The outer loop still visits all three rows. To leave both loops, put them in a function and use `return`, or set a flag that the outer loop checks.
#
# **Common mistake.** Expecting `break` to leave an `if`. It ignores `if` blocks and always looks for the surrounding loop.

# ## The continue statement
#
# `continue` abandons the current pass, not the loop. Python goes straight back to the top: to the next member in a `for` loop, or to the condition in a `while` loop.
#
# ### Filtering out values you do not want

# %%
readings = [21, -999, 23, -999, 22]
total = 0
used = 0
for r in readings:
    if r == -999:
        continue
    total += r
    used += 1
print(total / used)

# The sensor writes -999 when it has no reading. Skipping those early keeps the useful work at a single level of indentation.
#
# ### Skipping incomplete records

# %%
rows = ["Mona,82", "", "Omar", "Lina,91"]
for row in rows:
    parts = row.split(",")
    if len(parts) != 2:
        continue
    print(parts[0], int(parts[1]))

# Each check protects the lines below it. By the time `int` runs, there are certainly two parts.
#
# ### The trap: continue before the update
#
# In a `for` loop the next member arrives automatically. In a `while` loop, the update is your job, and `continue` can jump over it.
#
# This program never ends. Do not run it without a stop button:
#
# ```python
# n = 0
# while n < 5:
#     if n == 2:
#         continue
#     print(n)
#     n += 1
# ```
#
# When `n` reaches 2 the update is skipped, so `n` is still 2 on the next pass, and the next. Move the update above the `continue`:

# %%
n = 0
while n < 5:
    n += 1
    if n == 2:
        continue
    print(n)

# The printed values changed because the update now happens before the print. Moving one line means tracing the whole loop again.
#
# **Common mistake.** Using `continue` as the last statement of a body. It does nothing there, because the pass was ending anyway.

# ## Choosing a loop: a comparison
#
# Six tools change how often a statement runs. Pick each one below to see the same small task written with it. Read the code, predict the output, then compare.
#
# **for** - You have the items or know the count.
#
# ```python
# for n in [3, 8, 5]:
#     print(n)
# ```
# Output:
#
# ```text
# 3
# 8
# 5
# ```
#
# **while** - You know when to stop but not how many passes it takes.
#
# ```python
# n = 20
# while n > 3:
#     print(n)
#     n //= 2
# ```
# Output:
#
# ```text
# 20
# 10
# 5
# ```
#
# **nested** - You need rows and columns, or every pair.
#
# ```python
# for row in "AB":
#     for seat in (1, 2):
#         print(row, seat)
# ```
# Output:
#
# ```text
# A 1
# A 2
# B 1
# B 2
# ```
#
# **break** - The remaining items cannot change the answer.
#
# ```python
# for n in [3, 8, 5]:
#     if n > 6:
#         break
#     print(n)
# print("after the loop")
# ```
# Output:
#
# ```text
# 3
# after the loop
# ```
#
# **continue** - This item is not needed, but later ones may be.
#
# ```python
# for n in [3, 8, 5]:
#     if n > 6:
#         continue
#     print(n)
# print("after the loop")
# ```
# Output:
#
# ```text
# 3
# 5
# after the loop
# ```
#
# **return** - A function has found its answer.
#
# ```python
# def first_big(items):
#     for n in items:
#         if n > 6:
#             return n
#     return None
#
# print(first_big([3, 8, 5]))
# ```
# Output:
#
# ```text
# 8
# ```
#
# ### return inside a loop
#
# `return` is stronger than `break`. It leaves the loop and the function, and hands back a value.

# %%
def first_even(numbers):
    for n in numbers:
        if n % 2 == 0:
            return n
    return None

print(first_even([7, 9, 4, 6]))
print(first_even([7, 9]))

# The final `return None` belongs to the function, not to the loop. Indent it one level deeper and the function would give up after the first odd number.
#
# ### How to choose
#
# - You have a collection or a known count: `for`.
# - You have a stopping rule but no count: `while`.
# - You have rows and columns, or every pair: nested loops.
# - The answer is found: `break`, or `return` inside a function.
# - This one member is not interesting: `continue`.
#
# **Common mistake.** Putting `return None` in an `else` attached to the `if`. The function then decides after looking at only the first member.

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

# ### L06. Process cart additions and undo the last on BACK until PAY
# Intermediate / 5 marks / about 10 minutes / Break and continue
#
# Process cart additions and undo the last on BACK until PAY.
#
# Signature: `cart(actions)`
#
# Argument types in the tests: list. Return the result and do not print it.
#
# Sample results:
# - `cart(['a', 'b', 'BACK', 'PAY', 'x'])` returns `['a']`
# - `cart(['BACK'])` returns `[]`

# %%
def cart(actions):
    a = []
    for s in actions:
        if s == 'PAY':
            break
        if s == 'BACK':
            if a:
                a.pop()
        else:
            a.append(s)
    return a

# **Why it works.** Guard pop on an empty cart and stop at payment.
#
# **Steps for the first case**
# - Check the first case: cart(['a', 'b', 'BACK', 'PAY', 'x']).
# - Call cart() with actions = ['a', 'b', 'BACK', 'PAY', 'x'].
# - Line 2: a becomes [].
# - Line 3: s becomes 'a'.
# - Line 4: the condition is False.
# - Line 6: the condition is False.
# - Line 10: a becomes ['a'].
# - Line 3: s becomes 'b'.
# - Line 4: the condition is False.
# - Line 6: the condition is False.
# - The same pattern continues for 8 more steps.
# - cart() returns ['a'].
#
# **Watch out.** Testing only the first example. Run the boundary cases before you call the task finished.

# %%
assert cart(['a', 'b', 'BACK', 'PAY', 'x']) == ['a']
assert cart(['BACK']) == []
assert cart([]) == []
print('All 3 tests passed')

# ### L08. Return first valid menu choice A or B ignoring case or None
# Foundational / 4 marks / about 6 minutes / Break and continue
#
# Return first valid menu choice A or B ignoring case or None.
#
# Signature: `choose(seq)`
#
# Argument types in the tests: list. Return the result and do not print it.
#
# Sample results:
# - `choose(['x', 'b', 'A'])` returns `'B'`
# - `choose([])` returns `None`

# %%
def choose(seq):
    for s in seq:
        if s.upper() in ('A', 'B'):
            return s.upper()
    return None

# **Why it works.** Compare complete normalized tokens instead of testing substrings.
#
# **Steps for the first case**
# - Check the first case: choose(['x', 'b', 'A']).
# - Call choose() with seq = ['x', 'b', 'A'].
# - Line 2: s becomes 'x'.
# - Line 3: the condition is False.
# - Line 2: s becomes 'b'.
# - Line 3: the condition is True.
# - choose() returns 'B'.
#
# **Watch out.** Testing only the first example. Run the boundary cases before you call the task finished.

# %%
assert choose(['x', 'b', 'A']) == 'B'
assert choose([]) == None
assert choose(['aa']) == None
print('All 3 tests passed')

# ### L10. Find a matching code and return how many entries were inspected
# Foundational / 4 marks / about 6 minutes / Break and continue
#
# Find a matching code and return how many entries were inspected.
#
# Signature: `inspect(seq,target)`
#
# Argument types in the tests: str, str. Return the result and do not print it.
#
# Sample results:
# - `inspect('abc', 'b')` returns `2`
# - `inspect('abc', 'z')` returns `3`

# %%
def inspect(seq, target):
    k = 0
    for s in seq:
        k += 1
        if s == target:
            break
    return k

# **Why it works.** Increment before breaking to count the successful comparison.
#
# **Steps for the first case**
# - Check the first case: inspect('abc', 'b').
# - Call inspect() with seq = 'abc', target = 'b'.
# - Line 2: k becomes 0.
# - Line 3: s becomes 'a'.
# - Line 4: k becomes 1.
# - Line 5: the condition is False.
# - Line 3: s becomes 'b'.
# - Line 4: k becomes 2.
# - Line 5: the condition is True.
# - inspect() returns 2.
#
# **Watch out.** Testing only the first example. Run the boundary cases before you call the task finished.

# %%
assert inspect('abc', 'b') == 2
assert inspect('abc', 'z') == 3
assert inspect('', 'q') == 0
print('All 3 tests passed')

# ### L11. Sum positive values until a negative sentinel skipping zeros
# Foundational / 4 marks / about 6 minutes / Break and continue
#
# Sum positive values until a negative sentinel skipping zeros.
#
# Signature: `until(a)`
#
# Argument types in the tests: list. Return the result and do not print it.
#
# Sample results:
# - `until([0, 3, 0, 5, -1, 4])` returns `8`
# - `until([])` returns `0`

# %%
def until(a):
    s = 0
    for v in a:
        if v < 0:
            break
        if not v:
            continue
        s += v
    return s

# **Why it works.** A negative number stops all later processing. Zero leaves the next pass available.
#
# **Steps for the first case**
# - Check the first case: until([0, 3, 0, 5, -1, 4]).
# - Call until() with a = [0, 3, 0, 5, -1, 4].
# - Line 2: s becomes 0.
# - Line 3: v becomes 0.
# - Line 4: the condition is False.
# - Line 6: the condition is True.
# - Line 3: v becomes 3.
# - Line 4: the condition is False.
# - Line 6: the condition is False.
# - Line 8: s becomes 3.
# - The same pattern continues for 9 more steps.
# - until() returns 8.
#
# **Watch out.** Testing only the first example. Run the boundary cases before you call the task finished.

# %%
assert until([0, 3, 0, 5, -1, 4]) == 8
assert until([]) == 0
assert until([-1]) == 0
print('All 3 tests passed')

# ### L12. Filter labels containing a digit
# Foundational / 4 marks / about 6 minutes / Break and continue
#
# Filter labels containing a digit.
#
# Signature: `letters(a)`
#
# Argument types in the tests: list. Return the result and do not print it.
#
# Sample results:
# - `letters(['Pen', 'B2', ''])` returns `['Pen', '']`
# - `letters([])` returns `[]`

# %%
def letters(a):
    out = []
    for v in a:
        if any((c.isdigit() for c in v)):
            continue
        out.append(v)
    return out

# **Why it works.** Skip the entire label if any character is numeric.
#
# **Steps for the first case**
# - Check the first case: letters(['Pen', 'B2', '']).
# - Call letters() with a = ['Pen', 'B2', ''].
# - Line 2: out becomes [].
# - Line 3: v becomes 'Pen'.
# - Line 4: c becomes 'P'.
# - Line 4: c becomes 'e'.
# - Line 4: c becomes 'n'.
# - Line 4: the condition is False.
# - Line 6: out becomes ['Pen'].
# - Line 3: v becomes 'B2'.
# - The same pattern continues for 7 more steps.
# - letters() returns ['Pen', ''].
#
# **Watch out.** Testing only the first example. Run the boundary cases before you call the task finished.

# %%
assert letters(['Pen', 'B2', '']) == ['Pen', '']
assert letters([]) == []
print('All 2 tests passed')

# ## Quick checks
# - What does the loop `else` do when the list being searched is empty? **It runs. The loop finished normally after zero passes, so no `break` occurred.**
# - In the first example, what happens to `used` when the reading is -999? **Nothing. `continue` jumps back before `used += 1`, so the average divides by the number of real readings.**
# - Which of `break`, `continue` and `return` can appear outside a loop? **Only `return`, and only inside a function. The other two raise a SyntaxError outside a loop.**

# ## Self-assessment
# - Which task took the longest, and which rule would have helped?
# - Repeat every task you could not finish without looking at the solution, on a different day.
# - Move on when you can solve four out of five tasks unaided.

# # While loops
# **Ahmed Salama | Python Fundamentals & Applied Projects**
#
# Solution notebook. Try the student notebook first.
#
# Files created here are temporary. Download anything you want to keep. Use invented data only.

# ## Learning objectives
# - Write a loop with a start, a condition and an update.
# - Validate input and end a menu safely.
# - Find the cause of an endless loop.

# ## Understanding while loops
#
# A `for` loop is given its work in advance. It visits each member of a sequence and stops when the sequence runs out. A `while` loop is given a question instead. Before every pass it asks whether a condition is true, and it keeps going for as long as the answer is yes.
#
# That makes `while` the right tool when you cannot say beforehand how many passes you need. How many guesses will a player take? How many months until a loan is repaid? You know the rule for stopping, not the number of repetitions.

# %%
count = 1

while count <= 5:
    print(count)
    count += 1

# ### Line by line
#
# - `count = 1` runs once. It creates the loop variable. Without it, the first test would raise a NameError.
# - `while count <= 5:` is tested before every pass, including the first. If it is false at the start, the body never runs.
# - `print(count)` is the work of the loop. It uses the value that just passed the test.
# - `count += 1` moves the variable towards the stopping point. Remove it and the condition stays true for ever.
#
# After the body finishes, Python jumps back to the `while` line, not to the line after it. The last thing that happens in this loop is a test that fails. The body runs five times, but the condition is tested six times.
#
# | Test | count | Condition | Printed | Updated count |
# |---|---|---|---|---|
# | 1 | 1 | True | 1 | 2 |
# | 2 | 2 | True | 2 | 3 |
# | 3 | 3 | True | 3 | 4 |
# | 4 | 4 | True | 4 | 5 |
# | 5 | 5 | True | 5 | 6 |
# | 6 | 6 | False | - | - |
#
# ### The three parts every while loop needs
#
# - A starting value, set before the loop.
# - A condition that can become false.
# - An update inside the body that moves towards that moment.
#
# When you trace a loop on paper, write one column for each of the three. Most exam mistakes come from updating one column too early.
#
# ### The value after the loop
#
# Students often say that `count` finishes at 5. The loop stopped because the test failed, so `count` must hold a value that fails it.

# %%
count = 1
while count <= 5:
    count += 1
print(count)

# ### for or while?

# %%
for day in ["Mon", "Tue", "Wed"]:
    print(day)

balance = 1000
months = 0
while balance > 0:
    balance -= 300
    months += 1
print(months)

# The first loop has three known members, so `for` is clearer. In the second, the number of months is the answer you are looking for, so `while` fits.
#
# **Common mistake.** Writing `while count < 5` when the task says up to and including 5. Test the boundary by hand: ask what happens when `count` is exactly 5.

# ## while True and menus
#
# `while True:` never fails its own test. On its own that is an endless loop. Paired with a reachable `break`, it is a tidy way to write a program that runs until the user decides to leave.
#
# Use it when the decision to stop is made in the middle of the body. A menu is the classic case: you have to ask first, and only then can you know whether the answer was quit.
#
# ### A calculator menu

# %%
# Sample answers. Change ask( to input( to type your own.
answers = iter(['add', '4', '5', 'sub', '9', '2', 'quit'])
def ask(prompt=''):
    answer = next(answers)
    print(prompt + answer)
    return answer

total = 0

while True:
    choice = ask("add, sub or quit: ")
    if choice == "quit":
        break
    if choice not in ("add", "sub"):
        print("Unknown choice")
        continue
    a = int(ask("First: "))
    b = int(ask("Second: "))
    total = a + b if choice == "add" else a - b
    print("Result:", total)

print("Goodbye")

# The exit test comes before any other work, so quitting never asks for numbers. The unknown choice uses `continue` to return to the prompt.
#
# ### A shopping cart

# %%
# Sample answers. Change ask( to input( to type your own.
answers = iter(['pen', 'ink', 'undo', 'done'])
def ask(prompt=''):
    answer = next(answers)
    print(prompt + answer)
    return answer

cart = []
while True:
    item = ask("Item, undo or done: ")
    if item == "done":
        break
    if item == "undo":
        if cart:
            cart.pop()
        continue
    cart.append(item)
print(cart)

# Notice the inner `if cart:`. Undoing an empty cart must not crash the menu. A loop that talks to a person has to survive every answer that person can type.
#
# ### An inventory menu

# %%
# Sample answers. Change ask( to input( to type your own.
answers = iter(['in 5', 'out 3', 'out 9', 'stop'])
def ask(prompt=''):
    answer = next(answers)
    print(prompt + answer)
    return answer

stock = 0
while True:
    command = ask("in N, out N or stop: ").split()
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

# ### Safe termination checklist
#
# - Can you point at the line that leaves the loop?
# - Is there an input that reaches that line?
# - Does every other path return to a prompt instead of repeating silently?
#
# **Common mistake.** Placing `break` outside the `if`. The menu then ends after one pass whatever the user typed.

# ## Infinite loops and how to stop them
#
# An infinite loop is a logical error. Python raises nothing, because nothing is illegal. The program simply never reaches the next line. Learn the usual causes and you can find one by reading.
#
# Every endless example on this page runs in a separate worker with a step limit, so it cannot freeze the website.
#
# ### Cause 1: the update is missing
#
# This program never ends. Do not run it without a stop button:
#
# ```python
# n = 3
# while n > 0:
#     print(n)
# ```
#
# ### Cause 2: the update moves away from the exit
#
# This program never ends. Do not run it without a stop button:
#
# ```python
# n = 3
# while n > 0:
#     n += 1
# ```
#
# ### Cause 3: the condition can be jumped over
#
# This program never ends. Do not run it without a stop button:
#
# ```python
# n = 1
# while n != 10:
#     n += 2
# ```
#
# `n` takes the values 1, 3, 5, 7, 9, 11 and never equals 10. Write `while n < 10` so that passing the target also stops the loop.
#
# ### Cause 4: the update is not in the body
#
# This program never ends. Do not run it without a stop button:
#
# ```python
# n = 3
# while n > 0:
#     print(n)
# n -= 1
# ```
#
# Indentation decides what repeats. Here the update waits for a loop that never ends.
#
# ### Cause 5: continue skips the update
#
# See the trap in the continue lesson. If a `while` body contains `continue`, check that the update has already happened above it.
#
# ### Stopping a running program
#
# - In a terminal, press Ctrl+C. Python raises KeyboardInterrupt.
# - In Google Colab, press the stop button beside the cell or choose Runtime, then Interrupt execution.
# - On this website, press Stop. A run also ends by itself at the time limit.
#
# ### Finding the fault
#
# Print the loop variable and add a temporary safety counter.

# %%
n = 1
passes = 0
while n != 10:
    n += 2
    passes += 1
    if passes == 6:
        print("still looping, n =", n)
        break

# **Common mistake.** Changing `<` to `<=` at random until the program stops. Name the variable in the condition and find the line that changes it.

# ## Input validation loops
#
# People mistype. A validation loop keeps asking until the answer is usable, so the rest of the program can trust the value it receives.
#
# ### Numbers in a range

# %%
# Sample answers. Change ask( to input( to type your own.
answers = iter(['abc', '130', '88'])
def ask(prompt=''):
    answer = next(answers)
    print(prompt + answer)
    return answer

while True:
    text = ask("Mark 0-100: ")
    try:
        mark = int(text)
    except ValueError:
        print("Type a whole number.")
        continue
    if 0 <= mark <= 100:
        break
    print("Out of range.")
print("Saved", mark)

# There are two separate questions. Is it a number at all? Is it an allowed number? Answer them in that order, because comparing text with 0 would raise a TypeError.
#
# ### Menu choices

# %%
# Sample answers. Change ask( to input( to type your own.
answers = iter(['x', 'B'])
def ask(prompt=''):
    answer = next(answers)
    print(prompt + answer)
    return answer

choice = ""
while choice not in ("a", "b", "c"):
    choice = ask("a, b or c: ").strip().lower()
print("You chose", choice)

# Cleaning with `strip` and `lower` happens before the check, so a harmless space or capital letter is accepted.
#
# ### Sentinel-controlled input
#
# A sentinel is a special value meaning no more data. Choose one that can never be real data.

# %%
# Sample answers. Change ask( to input( to type your own.
answers = iter(['12', '30', '-1'])
def ask(prompt=''):
    answer = next(answers)
    print(prompt + answer)
    return answer

total = 0
amount = int(ask("Amount, -1 to stop: "))
while amount != -1:
    total += amount
    amount = int(ask("Amount, -1 to stop: "))
print(total)

# The first read happens before the loop, so the sentinel is never added to the total.
#
# ### A limited number of attempts

# %%
# Sample answers. Change ask( to input( to type your own.
answers = iter(['1111', '2222', '4821'])
def ask(prompt=''):
    answer = next(answers)
    print(prompt + answer)
    return answer

attempts = 0
while attempts < 3:
    attempts += 1
    if ask("PIN: ") == "4821":
        print("Open after", attempts)
        break
else:
    print("Locked")

# The counter goes up before the check, so a wrong answer always costs an attempt.
#
# **Common mistake.** Calling `int(input())` outside the `try`. The conversion is the line that fails, so it is the line that needs protection.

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

# ### L01. Print-style countdown as a list excluding zero
# Foundational / 4 marks / about 6 minutes / While loops
#
# Print-style countdown as a list excluding zero.
#
# Signature: `down(n)`
#
# Argument types in the tests: int. Return the result and do not print it.
#
# Sample results:
# - `down(4)` returns `[4, 3, 2, 1]`
# - `down(0)` returns `[]`

# %%
def down(n):
    out = []
    while n > 0:
        out.append(n)
        n -= 1
    return out

# **Why it works.** Decrease after recording the current positive value.
#
# **Steps for the first case**
# - Check the first case: down(4).
# - Call down() with n = 4.
# - Line 2: out becomes [].
# - Line 3: the condition is True.
# - Line 4: out becomes [4].
# - Line 5: n becomes 3.
# - Line 3: the condition is True.
# - Line 4: out becomes [4, 3].
# - Line 5: n becomes 2.
# - Line 3: the condition is True.
# - The same pattern continues for 6 more steps.
# - down() returns [4, 3, 2, 1].
#
# **Watch out.** Testing only the first example. Run the boundary cases before you call the task finished.

# %%
assert down(4) == [4, 3, 2, 1]
assert down(0) == []
assert down(-1) == []
print('All 3 tests passed')

# ### L02. Count whole years until savings reach a target with a fixed positive deposit
# Foundational / 4 marks / about 6 minutes / While loops
#
# Count whole years until savings reach a target with a fixed positive deposit.
#
# Signature: `years(target,deposit)`
#
# Argument types in the tests: int, int. Return the result and do not print it.
#
# Sample results:
# - `years(10, 3)` returns `4`
# - `years(0, 2)` returns `0`

# %%
def years(target, deposit):
    n = 0
    while target > 0:
        target -= deposit
        n += 1
    return n

# **Why it works.** Every deposit consumes one year and reduces the remaining gap.
#
# **Steps for the first case**
# - Check the first case: years(10, 3).
# - Call years() with target = 10, deposit = 3.
# - Line 2: n becomes 0.
# - Line 3: the condition is True.
# - Line 4: target becomes 7.
# - Line 5: n becomes 1.
# - Line 3: the condition is True.
# - Line 4: target becomes 4.
# - Line 5: n becomes 2.
# - Line 3: the condition is True.
# - The same pattern continues for 6 more steps.
# - years() returns 4.
#
# **Watch out.** Testing only the first example. Run the boundary cases before you call the task finished.

# %%
assert years(10, 3) == 4
assert years(0, 2) == 0
assert years(7, 7) == 1
print('All 3 tests passed')

# ### L03. Reverse the digits of a nonnegative integer
# Foundational / 4 marks / about 6 minutes / While loops
#
# Reverse the digits of a nonnegative integer.
#
# Signature: `flip(n)`
#
# Argument types in the tests: int. Return the result and do not print it.
#
# Sample results:
# - `flip(120)` returns `21`
# - `flip(0)` returns `0`

# %%
def flip(n):
    r = 0
    while n:
        r = r * 10 + n % 10
        n //= 10
    return r

# **Why it works.** Move the last digit to the growing result and remove it from the source.
#
# **Steps for the first case**
# - Check the first case: flip(120).
# - Call flip() with n = 120.
# - Line 2: r becomes 0.
# - Line 3: the condition is True.
# - Line 5: n becomes 12.
# - Line 3: the condition is True.
# - Line 4: r becomes 2.
# - Line 5: n becomes 1.
# - Line 3: the condition is True.
# - Line 4: r becomes 21.
# - The same pattern continues for 2 more steps.
# - flip() returns 21.
#
# **Watch out.** Testing only the first example. Run the boundary cases before you call the task finished.

# %%
assert flip(120) == 21
assert flip(0) == 0
assert flip(305) == 503
print('All 3 tests passed')

# ### L04. List successive positive powers of three up to a limit, starting with one
# Foundational / 4 marks / about 6 minutes / While loops
#
# List successive positive powers of three up to a limit, starting with one.
#
# Signature: `powers(limit)`
#
# Argument types in the tests: int. Return the result and do not print it.
#
# Sample results:
# - `powers(10)` returns `[1, 3, 9]`
# - `powers(0)` returns `[]`

# %%
def powers(limit):
    a = []
    n = 1
    while n <= limit:
        a.append(n)
        n *= 3
    return a

# **Why it works.** Record before multiplying to include the initial power.
#
# **Steps for the first case**
# - Check the first case: powers(10).
# - Call powers() with limit = 10.
# - Line 2: a becomes [].
# - Line 3: n becomes 1.
# - Line 4: the condition is True.
# - Line 5: a becomes [1].
# - Line 6: n becomes 3.
# - Line 4: the condition is True.
# - Line 5: a becomes [1, 3].
# - Line 6: n becomes 9.
# - The same pattern continues for 4 more steps.
# - powers() returns [1, 3, 9].
#
# **Watch out.** Testing only the first example. Run the boundary cases before you call the task finished.

# %%
assert powers(10) == [1, 3, 9]
assert powers(0) == []
assert powers(27) == [1, 3, 9, 27]
print('All 3 tests passed')

# ### L05. Run a calculator menu of + and - actions on one unit until q
# Foundational / 4 marks / about 6 minutes / While loops
#
# Run a calculator menu of + and - actions on one unit until q.
#
# Signature: `calculator(keys)`
#
# Argument types in the tests: str. Return the result and do not print it.
#
# Sample results:
# - `calculator('++-q+')` returns `1`
# - `calculator('q')` returns `0`

# %%
def calculator(keys):
    s = 0
    for k in keys:
        if k == 'q':
            break
        s += (k == '+') - (k == '-')
    return s

# **Why it works.** Commands after q have no effect. Mutually exclusive comparisons encode the sign.
#
# **Steps for the first case**
# - Check the first case: calculator('++-q+').
# - Call calculator() with keys = '++-q+'.
# - Line 2: s becomes 0.
# - Line 3: k becomes '+'.
# - Line 4: the condition is False.
# - Line 6: s becomes 1.
# - Line 4: the condition is False.
# - Line 6: s becomes 2.
# - Line 3: k becomes '-'.
# - Line 4: the condition is False.
# - The same pattern continues for 3 more steps.
# - calculator() returns 1.
#
# **Watch out.** Testing only the first example. Run the boundary cases before you call the task finished.

# %%
assert calculator('++-q+') == 1
assert calculator('q') == 0
assert calculator('--') == -2
print('All 3 tests passed')

# ### L07. Process stock menu R adds two and S sells one when available until X
# Intermediate / 5 marks / about 10 minutes / While loops
#
# Process stock menu R adds two and S sells one when available until X.
#
# Signature: `stock(keys)`
#
# Argument types in the tests: str. Return the result and do not print it.
#
# Sample results:
# - `stock('SRSSXRR')` returns `0`
# - `stock('RRS')` returns `3`

# %%
def stock(keys):
    n = 0
    for k in keys:
        if k == 'X':
            break
        if k == 'R':
            n += 2
        if k == 'S' and n:
            n -= 1
    return n

# **Why it works.** Reject sales when quantity is zero. Exit before later commands.
#
# **Steps for the first case**
# - Check the first case: stock('SRSSXRR').
# - Call stock() with keys = 'SRSSXRR'.
# - Line 2: n becomes 0.
# - Line 3: k becomes 'S'.
# - Line 4: the condition is False.
# - Line 6: the condition is False.
# - Line 8: the condition is False.
# - Line 3: k becomes 'R'.
# - Line 4: the condition is False.
# - Line 6: the condition is True.
# - The same pattern continues for 13 more steps.
# - stock() returns 0.
#
# **Watch out.** Testing only the first example. Run the boundary cases before you call the task finished.

# %%
assert stock('SRSSXRR') == 0
assert stock('RRS') == 3
assert stock('') == 0
print('All 3 tests passed')

# ### L09. Accept the first integer mark in 0 to 100 within three attempts or None
# Intermediate / 5 marks / about 10 minutes / While loops
#
# Accept the first integer mark in 0 to 100 within three attempts or None.
#
# Signature: `retry(seq)`
#
# Argument types in the tests: list. Return the result and do not print it.
#
# Sample results:
# - `retry(['x', '-1', '88'])` returns `88`
# - `retry(['a', 'b', 'c', '2'])` returns `None`

# %%
def retry(seq):
    i = 0
    while i < min(3, len(seq)):
        i += 1
        try:
            n = int(seq[i - 1])
        except ValueError:
            continue
        if 0 <= n <= 100:
            return n
    return None

# **Why it works.** Advance the attempt count even for a failed conversion.
#
# **Steps for the first case**
# - Check the first case: retry(['x', '-1', '88']).
# - Call retry() with seq = ['x', '-1', '88'].
# - Line 2: i becomes 0.
# - Line 3: the condition is True.
# - Line 4: i becomes 1.
# - Line 6 raises ValueError: invalid literal for int() with base 10: 'x'.
# - Line 3: the condition is True.
# - Line 4: i becomes 2.
# - Line 6: n becomes -1.
# - Line 9: the condition is False.
# - The same pattern continues for 4 more steps.
# - retry() returns 88.
#
# **Watch out.** Testing only the first example. Run the boundary cases before you call the task finished.

# %%
assert retry(['x', '-1', '88']) == 88
assert retry(['a', 'b', 'c', '2']) == None
assert retry([]) == None
print('All 3 tests passed')

# ### L21. Count steps to reduce a positive integer to one by halving even values or subtracting one from odd values
# Foundational / 4 marks / about 6 minutes / While loops
#
# Count steps to reduce a positive integer to one by halving even values or subtracting one from odd values.
#
# Signature: `reduce_steps(n)`
#
# Argument types in the tests: int. Return the result and do not print it.
#
# Sample results:
# - `reduce_steps(7)` returns `4`
# - `reduce_steps(1)` returns `0`

# %%
def reduce_steps(n):
    k = 0
    while n > 1:
        n = n // 2 if n % 2 == 0 else n - 1
        k += 1
    return k

# **Why it works.** Both branches reduce n. Stop before subtracting from one.
#
# **Steps for the first case**
# - Check the first case: reduce_steps(7).
# - Call reduce_steps() with n = 7.
# - Line 2: k becomes 0.
# - Line 3: the condition is True.
# - Line 4: n becomes 6.
# - Line 4: the condition is False.
# - Line 5: k becomes 1.
# - Line 3: the condition is True.
# - Line 4: n becomes 3.
# - Line 4: the condition is True.
# - The same pattern continues for 10 more steps.
# - reduce_steps() returns 4.
#
# **Watch out.** Testing only the first example. Run the boundary cases before you call the task finished.

# %%
assert reduce_steps(7) == 4
assert reduce_steps(1) == 0
assert reduce_steps(10) == 4
print('All 3 tests passed')

# ### L22. Return how many items are affordable in order before funds run out
# Intermediate / 5 marks / about 10 minutes / While loops
#
# Return how many items are affordable in order before funds run out.
#
# Signature: `afford(budget,prices)`
#
# Argument types in the tests: int, list. Return the result and do not print it.
#
# Sample results:
# - `afford(7, [2, 5, 1])` returns `2`
# - `afford(2, [3])` returns `0`

# %%
def afford(budget, prices):
    i = 0
    while i < len(prices) and budget >= prices[i]:
        budget -= prices[i]
        i += 1
    return i

# **Why it works.** Check the index before accessing a price.
#
# **Steps for the first case**
# - Check the first case: afford(7, [2, 5, 1]).
# - Call afford() with budget = 7, prices = [2, 5, 1].
# - Line 2: i becomes 0.
# - Line 3: the condition is True.
# - Line 4: budget becomes 5.
# - Line 5: i becomes 1.
# - Line 3: the condition is True.
# - Line 4: budget becomes 0.
# - Line 5: i becomes 2.
# - Line 3: the condition is False.
# - afford() returns 2.
#
# **Watch out.** Testing only the first example. Run the boundary cases before you call the task finished.

# %%
assert afford(7, [2, 5, 1]) == 2
assert afford(2, [3]) == 0
assert afford(0, []) == 0
print('All 3 tests passed')

# ### L25. Compress consecutive repeated letters into symbol-count pairs
# Challenging / 8 marks / about 15 minutes / While loops
#
# Compress consecutive repeated letters into symbol-count pairs.
#
# Signature: `runs(s)`
#
# Argument types in the tests: str. Return the result and do not print it.
#
# Sample results:
# - `runs('aaabbc')` returns `[('a', 3), ('b', 2), ('c', 1)]`
# - `runs('')` returns `[]`

# %%
def runs(s):
    i = 0
    out = []
    while i < len(s):
        j = i + 1
        while j < len(s) and s[j] == s[i]:
            j += 1
        out.append((s[i], j - i))
        i = j
    return out

# **Why it works.** Move the cursor to the first new symbol rather than counting the same run twice.
#
# **Steps for the first case**
# - Check the first case: runs('aaabbc').
# - Call runs() with s = 'aaabbc'.
# - Line 2: i becomes 0.
# - Line 3: out becomes [].
# - Line 4: the condition is True.
# - Line 5: j becomes 1.
# - Line 6: the condition is True.
# - Line 7: j becomes 2.
# - Line 6: the condition is True.
# - Line 7: j becomes 3.
# - The same pattern continues for 16 more steps.
# - runs() returns [('a', 3), ('b', 2), ('c', 1)].
#
# **Watch out.** Testing only the first example. Run the boundary cases before you call the task finished.

# %%
assert runs('aaabbc') == [('a', 3), ('b', 2), ('c', 1)]
assert runs('') == []
assert runs('aaAa') == [('a', 2), ('A', 1), ('a', 1)]
print('All 3 tests passed')

# ## Quick checks
# - A loop starts with `n = 10` and the header `while n < 10:`. How many times does the body run? **Zero. The condition is tested before the first pass and 10 is not less than 10.**
# - Why is `while True` with `break` better here than asking for the choice once before the loop and again at the end of the body? **The prompt appears in one place. Two copies of the same prompt drift apart when one is edited.**
# - A loop prints the correct answers and then hangs. Which part of the loop should you read first? **The condition, together with the line that updates its variable. The body is working. The stopping rule is not.**
# - Why is 0 a poor sentinel for a list of temperatures? **Zero is a possible temperature. The loop would stop at the first real reading of 0.**

# ## Self-assessment
# - Which task took the longest, and which rule would have helped?
# - Repeat every task you could not finish without looking at the solution, on a different day.
# - Move on when you can solve four out of five tasks unaided.

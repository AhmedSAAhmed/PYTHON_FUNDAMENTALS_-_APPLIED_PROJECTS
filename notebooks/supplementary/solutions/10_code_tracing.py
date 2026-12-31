# # Code tracing
# **Ahmed Salama | Python Fundamentals & Applied Projects**
#
# Solution notebook. Try the student notebook first.
#
# Files created here are temporary. Download anything you want to keep. Use invented data only.

# ## Learning objectives
# - Build a trace table.
# - Find the first wrong value.
# - Follow function calls and returns.

# ## Debugging by tracing
#
# To trace a program is to be the computer: execute one line at a time and write down every change. It is the skill behind most exam marks, and it is also how you find logical errors.
#
# ### Draw the table first
#
# One column for each variable, one for the condition and one for the output. Add a row whenever a value changes.

# %%
total = 0
n = 4
while n > 0:
    if n % 2 == 0:
        total += n
    n -= 1
print(total)

# - n = 4: even, so total becomes 4. n becomes 3.
# - n = 3: odd, so total stays at 4. n becomes 2.
# - n = 2: even, so total becomes 6. n becomes 1.
# - n = 1: odd. n becomes 0.
# - n = 0: the condition is false. Print 6.
#
# Check your table with the Python Code Tracer. It runs the program and records every step, so it shows what Python did and not what we expected.
#
# ### Find the first wrong value

# %%
prices = [10, 20, 30]
total = 0
for i in range(1, len(prices)):
    total += prices[i]
    print("i =", i, "total =", total)
print(total)

# The expected total is 60, and the result is 50. The trace shows that `i` never had the value 0. The fault is in the `range`, not in the addition.
#
# ### A repeatable method
#
# - Reproduce the problem with the smallest input that still fails.
# - Predict the values at a point halfway through the program.
# - Print or inspect them. Are they right? The fault is later. Wrong? It is earlier.
# - Change one thing and run the failing case again.
# - Keep the case as a test.
#
# ### The debugger in VS Code
#
# Click beside a line number to set a breakpoint and press F5. F10 runs the current line, and F11 enters a function call. The Variables panel is your trace table, filled in for you.
#
# **Common mistake.** Changing several lines at once. If the result improves you will not know why, and if it gets worse you will not know which change to undo.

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

# ### P07. Accumulated fare
# Intermediate / 3 marks / about 4 minutes / For loops
#
# Write exactly what this program prints.
#
# ```python
# s = 1
# for fare in [2, 3, 4]:
#     s = s * fare - 1
# print(s)
# ```
#
# **Expected output**
#
# ```text
# 7
# ```
#
# **Why.** Subtract one after each multiplication. Each pass consumes the preceding result.
#
# **Step by step**
# - Line 1: s becomes 1.
# - Line 2: fare becomes 2.
# - Line 2: fare becomes 3.
# - Line 3: s becomes 2.
# - Line 2: fare becomes 4.
# - Line 3: s becomes 7.
# - Line 4 prints '7'.
#
# **Watch out.** Adding up the fares. Each pass reuses the previous value of s.

# %%
s = 1
for fare in [2, 3, 4]:
    s = s * fare - 1
print(s)

# ### P08. Halving counter
# Foundational / 2 marks / about 3 minutes / While loops
#
# Write exactly what this program prints.
#
# ```python
# n = 19
# while n > 2:
#     n //= 2
#     print(n)
# ```
#
# **Expected output**
#
# ```text
# 9
# 4
# 2
# ```
#
# **Why.** The print follows the update. The last printed value fails the next guard.
#
# **Step by step**
# - Line 1: n becomes 19.
# - Line 2: the condition is True.
# - Line 3: n becomes 9.
# - Line 4 prints '9'.
# - Line 2: the condition is True.
# - Line 3: n becomes 4.
# - Line 4 prints '4'.
# - Line 2: the condition is True.
# - Line 3: n becomes 2.
# - Line 4 prints '2'.
# - Line 2: the condition is False.
#
# **Watch out.** Printing the starting value 19. The division happens before the print.

# %%
n = 19
while n > 2:
    n //= 2
    print(n)

# ### P09. Triangle count
# Intermediate / 3 marks / about 4 minutes / Nested loops
#
# Write exactly what this program prints.
#
# ```python
# k = 0
# for r in range(4):
#     for c in range(r):
#         k += 1
# print(k)
# ```
#
# **Expected output**
#
# ```text
# 6
# ```
#
# **Why.** The inner range lengths are zero through three. Add those lengths.
#
# **Step by step**
# - Line 1: k becomes 0.
# - Line 2: r becomes 0.
# - Line 2: r becomes 1.
# - Line 3: c becomes 0.
# - Line 4: k becomes 1.
# - Line 2: r becomes 2.
# - Line 4: k becomes 2.
# - Line 3: c becomes 1.
# - Line 4: k becomes 3.
# - Line 2: r becomes 3.
# - Line 3: c becomes 0.
# - Line 4: k becomes 4.
# - The same pattern continues for 4 more steps.
# - Line 5 prints '6'.
#
# **Watch out.** Multiplying 4 by 4. The inner range grows with r and is empty at first.

# %%
k = 0
for r in range(4):
    for c in range(r):
        k += 1
print(k)

# ### P10. First marker
# Intermediate / 3 marks / about 4 minutes / Break and continue
#
# Write exactly what this program prints.
#
# ```python
# for s in 'a.b!c':
#     if s == '.':
#         continue
#     if s == '!':
#         break
#     print(s)
# ```
#
# **Expected output**
#
# ```text
# a
# b
# ```
#
# **Why.** The dot skips one print. The exclamation point prevents the last letter being visited.
#
# **Step by step**
# - Line 1: s becomes 'a'.
# - Line 2: the condition is False.
# - Line 4: the condition is False.
# - Line 6 prints 'a'.
# - Line 1: s becomes '.'.
# - Line 2: the condition is True.
# - Line 1: s becomes 'b'.
# - Line 2: the condition is False.
# - Line 4: the condition is False.
# - Line 6 prints 'b'.
# - Line 1: s becomes '!'.
# - Line 2: the condition is False.
# - Line 4: the condition is True.
#
# **Watch out.** Printing the dot. continue leaves the pass before print is reached.

# %%
for s in 'a.b!c':
    if s == '.':
        continue
    if s == '!':
        break
    print(s)

# ### P15. Two bindings
# Intermediate / 3 marks / about 4 minutes / Local and global scope
#
# Write exactly what this program prints.
#
# ```python
# rate = 4
#
# def price(rate):
#     rate += 1
#     return rate
# print(price(rate), rate)
# ```
#
# **Expected output**
#
# ```text
# 5 4
# ```
#
# **Why.** The parameter is local and initially receives four. Rebinding it cannot change the module value.
#
# **Step by step**
# - Line 1: rate becomes 4.
# - Call price() with rate = 4.
# - Line 4: rate becomes 5.
# - price() returns 5.
#
# **Watch out.** Changing the global rate to 5. The parameter is a separate local variable.

# %%
rate = 4

def price(rate):
    rate += 1
    return rate
print(price(rate), rate)

# ### P16. Digit sum
# Challenging / 4 marks / about 6 minutes / Recursion
#
# Write exactly what this program prints.
#
# ```python
# def digits(n):
#     if n < 10:
#         return n
#     return n % 10 + digits(n // 10)
# print(digits(302))
# ```
#
# **Expected output**
#
# ```text
# 5
# ```
#
# **Why.** Each call peels off the last digit. Add two, zero and three on the way back.
#
# **Step by step**
# - Call digits() with n = 302.
# - Line 2: the condition is False.
# - Call digits() with n = 30.
# - Line 2: the condition is False.
# - Call digits() with n = 3.
# - Line 2: the condition is True.
# - digits() returns 3.
# - digits() returns 5.
#
# **Watch out.** Forgetting that the digit 0 also makes a call, although it adds nothing.

# %%
def digits(n):
    if n < 10:
        return n
    return n % 10 + digits(n // 10)
print(digits(302))

# ### P28. Closure state
# Challenging / 4 marks / about 6 minutes / Local and global scope
#
# Write exactly what this program prints.
#
# ```python
# def counter():
#     n = 0
#
#     def tick():
#         nonlocal n
#         n += 2
#         return n
#     return tick
# f = counter()
# print(f(), f())
# ```
#
# **Expected output**
#
# ```text
# 2 4
# ```
#
# **Why.** Both calls refer to the same enclosing binding. The second starts at two.
#
# **Step by step**
# - Call counter().
# - Line 2: n becomes 0.
# - counter() returns function tick().
# - Call tick() with n = 0.
# - Line 6: n becomes 2.
# - tick() returns 2.
# - Call tick() with n = 2.
# - Line 6: n becomes 4.
# - tick() returns 4.
#
# **Watch out.** Printing 2 2. nonlocal keeps the same n between the two calls.

# %%
def counter():
    n = 0

    def tick():
        nonlocal n
        n += 2
        return n
    return tick
f = counter()
print(f(), f())

# ### P29. Return order
# Intermediate / 3 marks / about 4 minutes / Recursion
#
# Write exactly what this program prints.
#
# ```python
# def unwind(k):
#     if k:
#         unwind(k - 1)
#         print(k)
# unwind(3)
# ```
#
# **Expected output**
#
# ```text
# 1
# 2
# 3
# ```
#
# **Why.** Printing occurs after the smaller call returns, so the smallest positive argument prints first.
#
# **Step by step**
# - Call unwind() with k = 3.
# - Line 2: the condition is True.
# - Call unwind() with k = 2.
# - Line 2: the condition is True.
# - Call unwind() with k = 1.
# - Line 2: the condition is True.
# - Call unwind() with k = 0.
# - Line 2: the condition is False.
# - unwind() returns None.
# - Line 4 prints '1'.
# - unwind() returns None.
# - Line 4 prints '2'.
# - The same pattern continues for 2 more steps.
# - unwind() returns None.
#
# **Watch out.** Printing 3 first. Each call prints only after the smaller call has finished.

# %%
def unwind(k):
    if k:
        unwind(k - 1)
        print(k)
unwind(3)

# ### P36. Loop else
# Intermediate / 3 marks / about 4 minutes / Break and continue
#
# Write exactly what this program prints.
#
# ```python
# for n in [1, 3, 5]:
#     if n % 2 == 0:
#         break
# else:
#     print('none')
# ```
#
# **Expected output**
#
# ```text
# none
# ```
#
# **Why.** Finishing the iterator without a break runs the loop else.
#
# **Step by step**
# - Line 1: n becomes 1.
# - Line 2: the condition is False.
# - Line 1: n becomes 3.
# - Line 2: the condition is False.
# - Line 1: n becomes 5.
# - Line 2: the condition is False.
# - Line 5 prints 'none'.
#
# **Watch out.** Attaching the else to the if. It is aligned with for and runs when there is no break.

# %%
for n in [1, 3, 5]:
    if n % 2 == 0:
        break
else:
    print('none')

# ### P40. Sentinel sum
# Intermediate / 3 marks / about 4 minutes / While loops
#
# Write exactly what this program prints.
#
# ```python
# q = [0, 4, 2]
# s = 0
# while q and q[-1]:
#     s += q.pop()
# print(s, q)
# ```
#
# **Expected output**
#
# ```text
# 6 [0]
# ```
#
# **Why.** Pop from the end until the last element is false. The sentinel remains inside the list.
#
# **Step by step**
# - Line 1: q becomes [0, 4, 2].
# - Line 2: s becomes 0.
# - Line 3: the condition is True.
# - Line 4: q becomes [0, 4].
# - Line 4: s becomes 2.
# - Line 3: the condition is True.
# - Line 4: q becomes [0].
# - Line 4: s becomes 6.
# - Line 3: the condition is False.
# - Line 5 prints '6 [0]'.
#
# **Watch out.** Adding all the numbers and leaving an empty list. The loop stops when the last item is 0.

# %%
q = [0, 4, 2]
s = 0
while q and q[-1]:
    s += q.pop()
print(s, q)

# ## Quick checks
# - Why is the first wrong value more useful than the final wrong answer? **Everything before it was correct, so the fault lies between the last right value and the first wrong one.**

# ## Self-assessment
# - Which task took the longest, and which rule would have helped?
# - Repeat every task you could not finish without looking at the solution, on a different day.
# - Move on when you can solve four out of five tasks unaided.

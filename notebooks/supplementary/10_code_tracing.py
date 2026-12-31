# # Code tracing
# **Ahmed Salama | Python Fundamentals & Applied Projects**
#
# Student notebook. Save a copy in Drive before you start.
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

# %%
# Write your prediction as comments first.
# Then paste the program below and compare.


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

# %%
# Write your prediction as comments first.
# Then paste the program below and compare.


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

# %%
# Write your prediction as comments first.
# Then paste the program below and compare.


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

# %%
# Write your prediction as comments first.
# Then paste the program below and compare.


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

# %%
# Write your prediction as comments first.
# Then paste the program below and compare.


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

# %%
# Write your prediction as comments first.
# Then paste the program below and compare.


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

# %%
# Write your prediction as comments first.
# Then paste the program below and compare.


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

# %%
# Write your prediction as comments first.
# Then paste the program below and compare.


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

# %%
# Write your prediction as comments first.
# Then paste the program below and compare.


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

# %%
# Write your prediction as comments first.
# Then paste the program below and compare.


# ## Quick checks
# - Why is the first wrong value more useful than the final wrong answer?

# ## Self-assessment
# - Which task took the longest, and which rule would have helped?
# - Repeat every task you could not finish without looking at the solution, on a different day.
# - Move on when you can solve four out of five tasks unaided.

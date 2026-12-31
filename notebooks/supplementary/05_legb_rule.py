# # Enclosing scope and the LEGB rule
# **Ahmed Salama | Python Fundamentals & Applied Projects**
#
# Student notebook. Save a copy in Drive before you start.
#
# Files created here are temporary. Download anything you want to keep. Use invented data only.

# ## Learning objectives
# - Follow a name through four scopes.
# - Write a closure and rebind with nonlocal.
# - Recognise shadowed names.

# ## Enclosing scope and nonlocal
#
# A function can be defined inside another function. The inner one can read the variables of the outer one. That surrounding namespace is called the enclosing scope.

# %%
def welcome(name):
    greeting = "Hello"

    def build():
        return greeting + ", " + name

    return build()

print(welcome("Mona"))

# ### The inner function remembers

# %%
def multiplier(factor):
    def apply(n):
        return n * factor
    return apply

double = multiplier(2)
triple = multiplier(3)
print(double(10), triple(10))

# `multiplier` has finished, yet `apply` still finds `factor`. A function that keeps its enclosing variables like this is called a closure. Each call to `multiplier` makes a separate one.
#
# ### Rebinding with nonlocal

# %%
def counter():
    count = 0

    def tick():
        nonlocal count
        count += 1
        return count

    return tick

a = counter()
b = counter()
print(a(), a(), b())

# `nonlocal` means use the variable of the nearest enclosing function. Without it, `count += 1` would create a local variable and fail in the same way as the missing `global`. Unlike `global`, the name must already exist in an enclosing function, or Python reports a SyntaxError before the program starts.
#
# **Common mistake.** Using `global count` here. It would look for a module-level `count` and ignore the one in `counter`.

# ## The LEGB rule
#
# When Python meets a name, it searches four places in a fixed order and stops at the first match.
#
# - L, Local: names assigned in the current function call.
# - E, Enclosing: names in any surrounding functions, from the inside out.
# - G, Global: names at the top level of the file.
# - B, Built-in: names Python always provides, such as `len` and `print`.
#
# If none of the four has the name, Python raises a NameError.

# %%
place = "global"

def outer():
    place = "enclosing"

    def inner():
        place = "local"
        return place

    def second():
        return place

    return inner(), second()

print(outer(), place, len("abc"))

# `inner` finds a local name at once. `second` has none, so the search moves out one level.
#
# Choose a program and a name below. The search lights up each scope in turn and shows where it stops.
#
# The course website has an interactive version of this step.
#
# ### What is not a scope
#
# `if`, `for` and `while` blocks do not create a new namespace. A variable assigned in a loop is still there afterwards.

# %%
for n in range(3):
    last = n
print(n, last)

# **Common mistake.** Believing that the search depends on where a function is called. It depends on where the function is written.

# ## Variable shadowing
#
# A name in an inner scope hides the same name further out. This is called shadowing. It is often harmless, and sometimes it is the reason a program that worked yesterday fails today.
#
# ### Shadowing a global

# %%
total = 100

def add(numbers):
    total = 0
    for n in numbers:
        total += n
    return total

print(add([1, 2, 3]), total)

# This is safe because the function never needed the outer `total`. A different name would still be easier to read.
#
# ### Shadowing a built-in
#
# This program stops with an error:
#
# ```python
# list = [3, 1, 2]
# letters = list("abc")
# ```
#
# `TypeError: 'list' object is not callable`
#
# `list` now refers to three numbers, and a list cannot be called. The message says 'list' object is not callable, which is confusing until you look for an assignment to `list`.
#
# ### Recovering

# %%
sum = 5
print(sum)
del sum
print(sum([1, 2]))

# Deleting the global name uncovers the built-in again. In a notebook, restarting the runtime does the same. The better fix is to rename the variable: `numbers`, `text`, `total` and `largest` are clearer than `list`, `str`, `sum` and `max`.
#
# **Common mistake.** Naming a file `random.py` or `json.py`. Your file then hides the library module of the same name when you import it.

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

# ### S03. Use a closure to apply a supplied fee to all prices
# Foundational / 4 marks / about 6 minutes / Local and global scope
#
# Use a closure to apply a supplied fee to all prices.
#
# Signature: `fees(fee,prices)`
#
# Argument types in the tests: int, list. Return the result and do not print it.
#
# Sample results:
# - `fees(2, [1, 3])` returns `[3, 5]`
# - `fees(0, [])` returns `[]`

# %%
def fees(fee,prices):
    pass

# %%
check([
    ('fees(2, [1, 3])', [3, 5]),
    ('fees(0, [])', []),
])

# ### S04. Return the sum after nonlocal deposits
# Foundational / 4 marks / about 6 minutes / Local and global scope
#
# Return the sum after nonlocal deposits.
#
# Signature: `save(start,moves)`
#
# Argument types in the tests: int, list. Return the result and do not print it.
#
# Sample results:
# - `save(2, [1, 4])` returns `7`
# - `save(0, [])` returns `0`

# %%
def save(start,moves):
    pass

# %%
check([
    ('save(2, [1, 4])', 7),
    ('save(0, [])', 0),
])

# ### S05. Bind distinct loop values in callbacks and return their squares
# Foundational / 4 marks / about 6 minutes / Local and global scope
#
# Bind distinct loop values in callbacks and return their squares.
#
# Signature: `callbacks(a)`
#
# Argument types in the tests: list. Return the result and do not print it.
#
# Sample results:
# - `callbacks([1, 2, 3])` returns `[1, 4, 9]`
# - `callbacks([])` returns `[]`

# %%
def callbacks(a):
    pass

# %%
check([
    ('callbacks([1, 2, 3])', [1, 4, 9]),
    ('callbacks([])', []),
])

# ### S06. Read an outer name through two nested calls
# Foundational / 4 marks / about 6 minutes / Local and global scope
#
# Read an outer name through two nested calls.
#
# Signature: `deep(name)`
#
# Argument types in the tests: str. Return the result and do not print it.
#
# Sample results:
# - `deep('Ada')` returns `'ADA'`
# - `deep('')` returns `''`

# %%
def deep(name):
    pass

# %%
check([
    ("deep('Ada')", 'ADA'),
    ("deep('')", ''),
])

# ### S07. Return a built-in sum even when a parameter is named sum
# Foundational / 4 marks / about 6 minutes / Local and global scope
#
# Return a built-in sum even when a parameter is named sum.
#
# Signature: `safe_sum(sum)`
#
# Argument types in the tests: list. Return the result and do not print it.
#
# Sample results:
# - `safe_sum([1, 3])` returns `4`
# - `safe_sum([])` returns `0`

# %%
def safe_sum(sum):
    pass

# %%
check([
    ('safe_sum([1, 3])', 4),
    ('safe_sum([])', 0),
])

# ### S13. Track separate balances in two closure instances after one increment each
# Intermediate / 5 marks / about 10 minutes / Local and global scope
#
# Track separate balances in two closure instances after one increment each.
#
# Signature: `two(a,b)`
#
# Argument types in the tests: int, int. Return the result and do not print it.
#
# Sample results:
# - `two(1, 7)` returns `(2, 8)`
# - `two(0, 0)` returns `(1, 1)`

# %%
def two(a,b):
    pass

# %%
check([
    ('two(1, 7)', (2, 8)),
    ('two(0, 0)', (1, 1)),
])

# ### S14. Compute the counter and product using nested updates
# Foundational / 4 marks / about 6 minutes / Local and global scope
#
# Compute the counter and product using nested updates.
#
# Signature: `stats(a)`
#
# Argument types in the tests: list. Return the result and do not print it.
#
# Sample results:
# - `stats([2, 3, 4])` returns `(3, 24)`
# - `stats([])` returns `(0, 1)`

# %%
def stats(a):
    pass

# %%
check([
    ('stats([2, 3, 4])', (3, 24)),
    ('stats([])', (0, 1)),
])

# ### S19. Create a closure that prefixes a label only for nonempty codes
# Foundational / 4 marks / about 6 minutes / Local and global scope
#
# Create a closure that prefixes a label only for nonempty codes.
#
# Signature: `prefix(prefix_text,codes)`
#
# Argument types in the tests: str, list. Return the result and do not print it.
#
# Sample results:
# - `prefix('P', ['1', '', '2'])` returns `['P1', '', 'P2']`
# - `prefix('', [])` returns `[]`

# %%
def prefix(prefix_text,codes):
    pass

# %%
check([
    ("prefix('P', ['1', '', '2'])", ['P1', '', 'P2']),
    ("prefix('', [])", []),
])

# ### S20. Count recursive calls including the base case for a countdown to zero
# Intermediate / 5 marks / about 10 minutes / Recursion
#
# Count recursive calls including the base case for a countdown to zero.
#
# Signature: `calls(n)`
#
# Argument types in the tests: int. Return the result and do not print it.
#
# Sample results:
# - `calls(3)` returns `4`
# - `calls(0)` returns `1`

# %%
def calls(n):
    pass

# %%
check([
    ('calls(3)', 4),
    ('calls(0)', 1),
])

# ## Quick checks
# - In the last example, why does `b()` return 1 and not 3?
# - A function uses the name `sum` and no variable called `sum` exists in the program. Which scope supplies it?
# - After `max = 10`, does the built-in function still exist?

# ## Self-assessment
# - Which task took the longest, and which rule would have helped?
# - Repeat every task you could not finish without looking at the solution, on a different day.
# - Move on when you can solve four out of five tasks unaided.

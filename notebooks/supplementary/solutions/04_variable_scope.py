# # Variable scope
# **Ahmed Salama | Python Fundamentals & Applied Projects**
#
# Solution notebook. Try the student notebook first.
#
# Files created here are temporary. Download anything you want to keep. Use invented data only.

# ## Learning objectives
# - Tell local names from global names.
# - Replace global state with arguments and return values.
# - Explain shared lists and mutable defaults.

# ## Local variables
#
# A variable created inside a function belongs to that call of the function. It comes into existence when the line that assigns it runs, and it disappears when the call ends.

# %%
def tip(bill):
    rate = 0.1
    return bill * rate

print(tip(80))
print(tip(50))

# Both `bill` and `rate` are local. A parameter is a local variable that receives its first value from the caller.
#
# ### Local names cannot be seen from outside
#
# This program stops with an error:
#
# ```python
# def tip(bill):
#     rate = 0.1
#     return bill * rate
#
# tip(80)
# print(rate)
# ```
#
# `NameError: name 'rate' is not defined`
#
# The value was not lost by accident. Local names are private so that two functions can both use a name such as `total` without interfering. If the caller needs a value, return it.
#
# ### Every call starts fresh

# %%
def visit():
    count = 0
    count += 1
    return count

print(visit(), visit(), visit())

# The three calls each get their own `count`. Nothing carries over from one call to the next.
#
# **Common mistake.** Expecting a local variable to remember its value from the previous call. If it must survive, pass it in and return the new value.

# ## Global variables
#
# A name assigned at the top level of a file is global. Every function in that file can read it.

# %%
TAX = 0.05

def with_tax(price):
    return round(price * (1 + TAX), 2)

print(with_tax(200))

# A value that never changes, such as `TAX`, is a good use of a global. Capital letters tell readers to leave it alone.
#
# ### Why changing globals is risky

# %%
discount = 10

def apply(price):
    return price - discount

print(apply(100))
discount = 50
print(apply(100))

# The same call gave two different answers. Nothing in the call explains why. In a long program you would have to search every line that touches `discount`. This is called a side effect: a change that reaches outside the function.
#
# ### A function you can test

# %%
def apply(price, discount):
    return price - discount

print(apply(100, 10))
print(apply(100, 50))

# Now everything the answer depends on is visible in the call.
#
# **Common mistake.** Reading input or files into globals at the top and letting every function use them. Pass the data as arguments instead.

# ## Local versus global names
#
# Predict both printed values before you read on.

# %%
x = 10

def example():
    x = 5
    print(x)

example()
print(x)

# There are two different variables here that share a spelling. The assignment inside `example` creates a local `x`. It does not touch the global one. When the call ends, the local `x` is gone and the global `x` still holds 10.
#
# Step through the diagram. Each box is a namespace. Watch the local box appear when the function is called and vanish when it returns.
#
# The course website has an interactive version of this step.
#
# ### The rule Python uses
#
# Python decides which names are local before the function runs. If a name is assigned anywhere in the body, it is local everywhere in that body. If it is only read, Python looks outside.

# %%
x = 10

def reads():
    return x + 1

def assigns():
    x = 99
    return x + 1

print(reads(), assigns(), x)

# **Common mistake.** Saying that the function changed `x` and Python changed it back. The global value was never altered.

# ## The global keyword
#
# You can read a global without any declaration. To rebind it from inside a function, you must say so with `global`.

# %%
visits = 0

def enter():
    global visits
    visits += 1

enter()
enter()
print(visits)

# ### Reading does not need global. Reassigning does.
#
# This program stops with an error:
#
# ```python
# visits = 0
#
# def enter():
#     visits += 1
#
# enter()
# ```
#
# `UnboundLocalError: cannot access local variable 'visits' where it is not associated with a value`
#
# `visits += 1` is an assignment, so `visits` becomes local to `enter`. The addition then tries to read a local that has no value yet.
#
# ### Changing contents is not reassigning

# %%
log = []

def note(text):
    log.append(text)

note("open")
print(log)

# The name `log` still refers to the same list, so no `global` is needed. That also makes this a hidden side effect.
#
# ### Prefer arguments and return values

# %%
def enter(visits):
    return visits + 1

visits = 0
visits = enter(visits)
visits = enter(visits)
print(visits)

# This version can be tested with any starting number and used for two counters at once. In an exam, use `global` only when the question asks for it.
#
# **Common mistake.** Writing `global visits = 0`. The declaration and the assignment are separate statements.

# ## Scope errors and shared objects
#
# Four mistakes account for most scope trouble. Each has a recognisable symptom.
#
# ### NameError
#
# This program stops with an error:
#
# ```python
# def area(w, h):
#     result = w * h
#
# area(3, 4)
# print(result)
# ```
#
# `NameError: name 'result' is not defined`
#
# The name exists only during the call. Return the value and store it.
#
# ### UnboundLocalError
#
# This program stops with an error:
#
# ```python
# total = 10
#
# def report():
#     print(total)
#     total = 0
#
# report()
# ```
#
# `UnboundLocalError: cannot access local variable 'total' where it is not associated with a value`
#
# The error is on the `print` line, but the cause is the assignment below it. That assignment makes `total` local in the whole body. UnboundLocalError is a special kind of NameError.
#
# ### Mutable arguments
#
# Passing a list does not copy it. The parameter and the caller's variable refer to the same list.

# %%
def clean(items):
    items.remove("")
    return items

original = ["pen", "", "ink"]
result = clean(original)
print(original)
print(result is original)

# If the caller's data must survive, build a new list:

# %%
def clean(items):
    return [item for item in items if item]

original = ["pen", "", "ink"]
print(clean(original), original)

# ### Mutable default arguments
#
# A default value is created once, when the `def` line runs. Every call that uses the default shares it.

# %%
def add(item, basket=[]):
    basket.append(item)
    return basket

print(add("pen"))
print(add("ink"))

# The second call was expected to give `['ink']`. Use `None` as the default and create the list inside:

# %%
def add(item, basket=None):
    if basket is None:
        basket = []
    basket.append(item)
    return basket

print(add("pen"))
print(add("ink"))

# **Common mistake.** Fixing an UnboundLocalError by adding `global` without asking whether the value should have been a parameter.

# ## Exam technique: tracing functions
#
# Function questions reward a steady method. Draw one box for the global names. Each time a function is called, draw a new box beside it. Cross the box out when the call returns, and write the returned value where the call was.
#
# ### Trace the changes

# %%
n = 3

def change(n):
    n += 2
    return n * 10

m = change(n)
print(n, m, change(m))

# - Global box: n is 3.
# - First call: its own n starts at 3, becomes 5, and 50 is returned.
# - Back in the global box: m is 50 and n is still 3.
# - Second call: its n starts at 50, becomes 52, and 520 is returned.
#
# ### Nested calls work from the inside out

# %%
def f(x):
    print("f", x)
    return x + 1

def g(x):
    print("g", x)
    return x * 2

print(g(f(3)))

# The argument must have a value before `g` can start, so `f` prints first.
#
# ### print is not return

# %%
def shows(n):
    print(n * 2)

def gives(n):
    return n * 2

a = shows(4)
b = gives(4)
print(a, b)

# `shows` displays 8 on the screen and hands back `None`. If you try to use its result in a sum, you get a TypeError.
#
# ### The missing return

# %%
def largest(numbers):
    best = numbers[0]
    for n in numbers:
        if n > best:
            best = n

print(largest([4, 9, 2]))

# The search is right and the answer is thrown away. When a question prints `None` unexpectedly, look at the last line of the function first.
#
# ### Unreachable code

# %%
def check(n):
    if n > 0:
        return "positive"
    return "other"
    print("never runs")

print(check(-1))

# **Common mistake.** Writing the printed text of a function as its return value in a trace. Keep two columns: one for the screen, one for the value.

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

# ### S01. Return local and enclosing values after shadowing an input with zero
# Foundational / 4 marks / about 6 minutes / Local and global scope
#
# Return local and enclosing values after shadowing an input with zero.
#
# Signature: `shadow(x)`
#
# Argument types in the tests: int. Return the result and do not print it.
#
# Sample results:
# - `shadow(9)` returns `(0, 9)`
# - `shadow(-1)` returns `(0, -1)`

# %%
def shadow(x):

    def local():
        x = 0
        return x
    return (local(), x)

# **Why it works.** A local assignment creates a distinct binding in the nested function.
#
# **Steps for the first case**
# - Check the first case: shadow(9).
# - Call shadow() with x = 9.
# - Call local().
# - Line 4: x becomes 0.
# - local() returns 0.
# - shadow() returns (0, 9).
#
# **Watch out.** Testing only the first example. Run the boundary cases before you call the task finished.

# %%
assert shadow(9) == (0, 9)
assert shadow(-1) == (0, -1)
print('All 2 tests passed')

# ### S02. Return two independent calls to a fresh local counter
# Foundational / 4 marks / about 6 minutes / Local and global scope
#
# Return two independent calls to a fresh local counter.
#
# Signature: `fresh(n)`
#
# Argument types in the tests: int. Return the result and do not print it.
#
# Sample results:
# - `fresh(3)` returns `(4, 4)`
# - `fresh(0)` returns `(1, 1)`

# %%
def fresh(n):

    def step():
        x = n
        x += 1
        return x
    return (step(), step())

# **Why it works.** Local x starts at n on every call.
#
# **Steps for the first case**
# - Check the first case: fresh(3).
# - Call fresh() with n = 3.
# - Call step() with n = 3.
# - Line 4: x becomes 3.
# - Line 5: x becomes 4.
# - step() returns 4.
# - Call step() with n = 3.
# - Line 4: x becomes 3.
# - Line 5: x becomes 4.
# - step() returns 4.
# - fresh() returns (4, 4).
#
# **Watch out.** Testing only the first example. Run the boundary cases before you call the task finished.

# %%
assert fresh(3) == (4, 4)
assert fresh(0) == (1, 1)
print('All 2 tests passed')

# ### S08. Return the original number and the result of a pure increment by amount
# Foundational / 4 marks / about 6 minutes / Local and global scope
#
# Return the original number and the result of a pure increment by amount.
#
# Signature: `adjust(n,amount)`
#
# Argument types in the tests: int, int. Return the result and do not print it.
#
# Sample results:
# - `adjust(5, 2)` returns `(5, 7)`
# - `adjust(10, -3)` returns `(10, 7)`

# %%
def adjust(n, amount):

    def inc(x):
        return x + amount
    return (n, inc(n))

# **Why it works.** Return a new value instead of mutating module state.
#
# **Steps for the first case**
# - Check the first case: adjust(5, 2).
# - Call adjust() with n = 5, amount = 2.
# - Call inc() with x = 5, amount = 2.
# - inc() returns 7.
# - adjust() returns (5, 7).
#
# **Watch out.** Testing only the first example. Run the boundary cases before you call the task finished.

# %%
assert adjust(5, 2) == (5, 7)
assert adjust(10, -3) == (10, 7)
print('All 2 tests passed')

# ### S09. Append a tag to a new list on each of two calls
# Foundational / 4 marks / about 6 minutes / Mutability and immutability
#
# Append a tag to a new list on each of two calls.
#
# Signature: `tags(label)`
#
# Argument types in the tests: str. Return the result and do not print it.
#
# Sample results:
# - `tags('A')` returns `(['A'], ['A'])`
# - `tags('')` returns `([''], [''])`

# %%
def tags(label):

    def add(x, a=None):
        if a is None:
            a = []
        a.append(x)
        return a
    return (add(label), add(label))

# **Why it works.** A None default permits a fresh list per call.
#
# **Steps for the first case**
# - Check the first case: tags('A').
# - Call tags() with label = 'A'.
# - Call add() with x = 'A', a = None.
# - Line 4: the condition is True.
# - Line 5: a becomes [].
# - Line 6: a becomes ['A'].
# - add() returns ['A'].
# - Call add() with x = 'A', a = None.
# - Line 4: the condition is True.
# - Line 5: a becomes [].
# - The same pattern continues for 2 more steps.
# - tags() returns (['A'], ['A']).
#
# **Watch out.** Testing only the first example. Run the boundary cases before you call the task finished.

# %%
assert tags('A') == (['A'], ['A'])
assert tags('') == ([''], [''])
print('All 2 tests passed')

# ### S10. Return caller list and revised copy after replacing its first element if present
# Foundational / 4 marks / about 6 minutes / Mutability and immutability
#
# Return caller list and revised copy after replacing its first element if present.
#
# Signature: `revise(a,v)`
#
# Argument types in the tests: list, int. Return the result and do not print it.
#
# Sample results:
# - `revise([1, 2], 8)` returns `([1, 2], [8, 2])`
# - `revise([], 3)` returns `([], [])`

# %%
def revise(a, v):
    b = a.copy()
    if b:
        b[0] = v
    return (a, b)

# **Why it works.** Copy before mutation so the caller data survives.
#
# **Steps for the first case**
# - Check the first case: revise([1, 2], 8).
# - Call revise() with a = [1, 2], v = 8.
# - Line 2: b becomes [1, 2].
# - Line 3: the condition is True.
# - Line 4: b becomes [8, 2].
# - revise() returns ([1, 2], [8, 2]).
#
# **Watch out.** Testing only the first example. Run the boundary cases before you call the task finished.

# %%
assert revise([1, 2], 8) == ([1, 2], [8, 2])
assert revise([], 3) == ([], [])
print('All 2 tests passed')

# ### S11. Return a message instead of printing inside the helper
# Foundational / 4 marks / about 6 minutes / Return values
#
# Return a message instead of printing inside the helper.
#
# Signature: `message(n)`
#
# Argument types in the tests: int. Return the result and do not print it.
#
# Sample results:
# - `message(3)` returns `'Count 3'`
# - `message(0)` returns `'Count 0'`

# %%
def message(n):

    def show(value):
        return f'Count {value}'
    return show(n)

# **Why it works.** The caller needs a string. Print would send text to stdout and return None.
#
# **Steps for the first case**
# - Check the first case: message(3).
# - Call message() with n = 3.
# - Call show() with value = 3.
# - show() returns 'Count 3'.
# - message() returns 'Count 3'.
#
# **Watch out.** Testing only the first example. Run the boundary cases before you call the task finished.

# %%
assert message(3) == 'Count 3'
assert message(0) == 'Count 0'
print('All 2 tests passed')

# ### S12. Use a keyword-only suffix defaulting to AED to format a whole cost
# Foundational / 4 marks / about 6 minutes / Parameters and arguments
#
# Use a keyword-only suffix defaulting to AED to format a whole cost.
#
# Signature: `currency(n)`
#
# Argument types in the tests: int. Return the result and do not print it.
#
# Sample results:
# - `currency(3)` returns `'3 AED'`
# - `currency(0)` returns `'0 AED'`

# %%
def currency(n):

    def fmt(n, *, unit='AED'):
        return f'{n} {unit}'
    return fmt(n)

# **Why it works.** Omitting the named argument selects its default.
#
# **Steps for the first case**
# - Check the first case: currency(3).
# - Call currency() with n = 3.
# - Call fmt() with n = 3, unit = 'AED'.
# - fmt() returns '3 AED'.
# - currency() returns '3 AED'.
#
# **Watch out.** Testing only the first example. Run the boundary cases before you call the task finished.

# %%
assert currency(3) == '3 AED'
assert currency(0) == '0 AED'
print('All 2 tests passed')

# ### S15. Return whether a nested function that only assigns produces None
# Foundational / 4 marks / about 6 minutes / Return values
#
# Return whether a nested function that only assigns produces None.
#
# Signature: `implicit(n)`
#
# Argument types in the tests: int. Return the result and do not print it.
#
# Sample results:
# - `implicit(4)` returns `True`
# - `implicit(0)` returns `True`

# %%
def implicit(n):

    def work():
        x = n * 2
    return work() is None

# **Why it works.** Assignment in a body is not a return statement.
#
# **Steps for the first case**
# - Check the first case: implicit(4).
# - Call implicit() with n = 4.
# - Call work() with n = 4.
# - Line 4: x becomes 8.
# - work() returns None.
# - implicit() returns True.
#
# **Watch out.** Testing only the first example. Run the boundary cases before you call the task finished.

# %%
assert implicit(4) == True
assert implicit(0) == True
print('All 2 tests passed')

# ### S16. Repair a read-before-assignment using an explicit parameter to double a number
# Foundational / 4 marks / about 6 minutes / Local and global scope
#
# Repair a read-before-assignment using an explicit parameter to double a number.
#
# Signature: `double(n)`
#
# Argument types in the tests: int. Return the result and do not print it.
#
# Sample results:
# - `double(4)` returns `8`
# - `double(-2)` returns `-4`

# %%
def double(n):

    def change(value):
        value *= 2
        return value
    return change(n)

# **Why it works.** Binding a parameter makes its value available before the augmented assignment.
#
# **Steps for the first case**
# - Check the first case: double(4).
# - Call double() with n = 4.
# - Call change() with value = 4.
# - Line 4: value becomes 8.
# - change() returns 8.
# - double() returns 8.
#
# **Watch out.** Testing only the first example. Run the boundary cases before you call the task finished.

# %%
assert double(4) == 8
assert double(-2) == -4
print('All 2 tests passed')

# ### S17. Preserve an enclosing index after a comprehension
# Foundational / 4 marks / about 6 minutes / Local and global scope
#
# Preserve an enclosing index after a comprehension.
#
# Signature: `index_after(i)`
#
# Argument types in the tests: int. Return the result and do not print it.
#
# Sample results:
# - `index_after(3)` returns `(3, [0, 1])`
# - `index_after(-1)` returns `(-1, [0, 1])`

# %%
def index_after(i):
    a = [i for i in range(2)]
    return (i, a)

# **Why it works.** Comprehension iteration variables do not overwrite the enclosing name.
#
# **Steps for the first case**
# - Check the first case: index_after(3).
# - Call index_after() with i = 3.
# - Line 2: i becomes 0.
# - Line 2: i becomes 1.
# - index_after() returns (3, [0, 1]).
#
# **Watch out.** Testing only the first example. Run the boundary cases before you call the task finished.

# %%
assert index_after(3) == (3, [0, 1])
assert index_after(-1) == (-1, [0, 1])
print('All 2 tests passed')

# ### S18. Compose add-one and triple in that order
# Foundational / 4 marks / about 6 minutes / Defining and calling functions
#
# Compose add-one and triple in that order.
#
# Signature: `compose(x)`
#
# Argument types in the tests: int. Return the result and do not print it.
#
# Sample results:
# - `compose(2)` returns `9`
# - `compose(-1)` returns `0`

# %%
def compose(x):

    def add(v):
        return v + 1

    def triple(v):
        return v * 3
    return triple(add(x))

# **Why it works.** The inner return supplies the outer argument.
#
# **Steps for the first case**
# - Check the first case: compose(2).
# - Call compose() with x = 2.
# - Call add() with v = 2.
# - add() returns 3.
# - Call triple() with v = 3.
# - triple() returns 9.
# - compose() returns 9.
#
# **Watch out.** Testing only the first example. Run the boundary cases before you call the task finished.

# %%
assert compose(2) == 9
assert compose(-1) == 0
print('All 2 tests passed')

# ## Quick checks
# - Two functions both contain `total = 0`. Does changing one affect the other? **No. Each `total` lives in the namespace of its own call.**
# - Is a global list safe from change if no function assigns to its name? **No. A function can call `append` on it. Changing the contents does not need an assignment.**
# - If the line `x = 5` is removed from `example`, what is printed? **10 and then 10. With no assignment, `x` inside the function refers to the global variable.**
# - A function contains `global total` and then `total = 0`, but no global `total` exists yet. What happens? **The assignment creates one in the global namespace.**
# - A function does `numbers = numbers + [4]` on its parameter. Does the caller's list change? **No. The `+` builds a new list and the local name is bound to it. `numbers.append(4)` would change the caller's list.**
# - A function has `return` inside its `for` loop at the same level as the loop body. How many passes run? **At most one. The function ends during the first pass.**

# ## Self-assessment
# - Which task took the longest, and which rule would have helped?
# - Repeat every task you could not finish without looking at the solution, on a different day.
# - Move on when you can solve four out of five tasks unaided.

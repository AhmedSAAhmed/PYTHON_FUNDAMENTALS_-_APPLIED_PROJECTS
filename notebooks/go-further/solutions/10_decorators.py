# # Decorators: wrap a function
# **Ahmed Salama | Python Fundamentals & Applied Projects**
#
# Solution notebook. Try the student notebook first.
#
# Files created here are temporary. Download anything you want to keep. Use invented data only.

# ## Learning objectives
# - Explain the idea in one sentence.
# - Use it in a small program.
# - Know when a simpler tool is enough.

# ## Decorators: wrap a function
#
# ### In a nutshell
#
# A decorator adds something before or after a function without changing the function itself.
#
# ### Think of it like this
#
# Gift wrapping does not change the present. It adds a layer around it. You can wrap any present in the same paper.
#
# ### Step 1: functions can be passed around

# %%
def greet(name):
    return "Hello " + name

say = greet
print(say("Mona"))

# There are no brackets after `greet`. `say` is now another name for the same function.
#
# ### Step 2: build the wrapping

# %%
def loud(function):
    def wrapper(name):
        return function(name).upper() + "!"
    return wrapper

def greet(name):
    return "Hello " + name

greet = loud(greet)
print(greet("Mona"))

# `loud` receives a function and returns a new one that calls it. The new one remembers the original. That is the closure from the scope module.
#
# ### Step 3: the @ sign is a shortcut

# %%
def loud(function):
    def wrapper(name):
        return function(name).upper() + "!"
    return wrapper

@loud
def greet(name):
    return "Hello " + name

print(greet("Mona"))

# `@loud` means exactly the same as `greet = loud(greet)`.
#
# ### A useful one: remember past answers

# %%
from functools import cache

@cache
def slow_square(n):
    print("working on", n)
    return n * n

print(slow_square(4))
print(slow_square(4))

# The second call does not run the function again. Python remembered the answer.
#
# ### Working with any function

# %%
from functools import wraps

def announce(function):
    @wraps(function)
    def wrapper(*args, **kwargs):
        print("calling", function.__name__)
        return function(*args, **kwargs)
    return wrapper

@announce
def add(a, b):
    return a + b

print(add(2, 3))

# `*args` and `**kwargs` pass on whatever was given. `@wraps` keeps the original name of the function.
#
# **Common mistake.** Forgetting to return the wrapper. The decorated name then becomes `None`, and calling it raises a TypeError.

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

# ### G28. Unwrap it
# Foundational / 3 marks / about 5 minutes / Defining and calling functions
#
# Write exactly what this program prints.
#
# ```python
# def loud(function):
#
#     def wrapper(name):
#         return function(name).upper()
#     return wrapper
#
# @loud
# def hi(name):
#     return 'hi ' + name
# print(hi('ana'))
# ```
#
# **Expected output**
#
# ```text
# HI ANA
# ```
#
# **Why.** The name hi now refers to the wrapper. It calls the original function and changes the result to capitals.
#
# **Step by step**
# - Call loud() with function = function hi().
# - loud() returns function wrapper().
# - Call wrapper() with name = 'ana', function = function hi().
# - Call hi() with name = 'ana'.
# - hi() returns 'hi ana'.
# - wrapper() returns 'HI ANA'.
#
# **Watch out.** Answering hi ana, as if the wrapping did nothing.

# %%
def loud(function):

    def wrapper(name):
        return function(name).upper()
    return wrapper

@loud
def hi(name):
    return 'hi ' + name
print(hi('ana'))

# ### G29. How often does it run?
# Foundational / 3 marks / about 5 minutes / Defining and calling functions
#
# Write exactly what this program prints.
#
# ```python
# from functools import cache
#
# @cache
# def square(n):
#     print('working')
#     return n * n
# print(square(3) + square(3))
# ```
#
# **Expected output**
#
# ```text
# working
# 18
# ```
#
# **Why.** The first call runs the function and remembers 9. The second call uses the remembered value.
#
# **Step by step**
# - Line 4: square becomes functools._lru_cache_wrapper object.
# - Call square() with n = 3.
# - Line 5 prints 'working'.
# - square() returns 9.
#
# **Watch out.** Printing working twice.

# %%
from functools import cache

@cache
def square(n):
    print('working')
    return n * n
print(square(3) + square(3))

# ### G30. Divide a by b
# Intermediate / 4 marks / about 8 minutes / Defining and calling functions
#
# Divide a by b. Return None when b is 0. Do it with a decorator that turns a ZeroDivisionError into None.
#
# Signature: `divide(a, b)`
#
# Argument types in the tests: int, int. Return the result and do not print it.
#
# Sample results:
# - `divide(6, 3)` returns `2.0`
# - `divide(1, 0)` returns `None`

# %%
def divide(a, b):

    def none_on_zero(function):

        def wrapper(*args):
            try:
                return function(*args)
            except ZeroDivisionError:
                return None
        return wrapper

    @none_on_zero
    def work(x, y):
        return x / y
    return work(a, b)

# **Why it works.** The error handling lives in the decorator, so it could protect other functions as well.
#
# **Steps for the first case**
# - Check the first case: divide(6, 3).
# - Call divide() with a = 6, b = 3.
# - Call none_on_zero() with function = function work().
# - none_on_zero() returns function wrapper().
# - Call wrapper() with args = (6, 3), function = function work().
# - Call work() with x = 6, y = 3.
# - work() returns 2.0.
# - wrapper() returns 2.0.
# - divide() returns 2.0.
#
# **Watch out.** Forgetting to return the result of the wrapped function.

# %%
assert divide(6, 3) == 2.0
assert divide(1, 0) == None
assert divide(0, 5) == 0.0
print('All 3 tests passed')

# ## Quick checks
# - Where have you already seen the @ sign in this course? **In `@dataclass` and `@property`. Both are decorators that come with Python.**

# ## Self-assessment
# - Which task took the longest, and which rule would have helped?
# - Repeat every task you could not finish without looking at the solution, on a different day.
# - Move on when you can solve four out of five tasks unaided.

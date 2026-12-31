# # Type hints: labels for your functions
# **Ahmed Salama | Python Fundamentals & Applied Projects**
#
# Solution notebook. Try the student notebook first.
#
# Files created here are temporary. Download anything you want to keep. Use invented data only.

# ## Learning objectives
# - Explain the idea in one sentence.
# - Use it in a small program.
# - Know when a simpler tool is enough.

# ## Type hints: labels for your functions
#
# ### In a nutshell
#
# A type hint is a note that says what kind of value a function expects and what it gives back. Python does not enforce it.
#
# ### Think of it like this
#
# A label on a jar says sugar. It helps everyone in the kitchen, but it cannot stop you from putting salt in the jar.

# %%
def total(price: float, count: int = 1) -> float:
    return price * count

print(total(2.5, 4))

# - `price: float` means that price should be a decimal number.
# - `-> float` means that the function returns one.
#
# ### Hints for collections

# %%
def longest(names: list[str]) -> str | None:
    if not names:
        return None
    return max(names, key=len)

print(longest(["Mona", "Al"]), longest([]))

# `list[str]` is a list of text. `str | None` means text or nothing, which warns the reader to handle the empty case.
#
# ### They really are only notes

# %%
def double(n: int) -> int:
    return n * 2

print(double("ha"))

# Python ran it without complaint. Your editor is what reads the hints. VS Code uses them to suggest methods and can warn you about a mismatch before you run the program.
#
# **Common mistake.** Expecting a hint to convert or check a value. `age: int` does not turn text from `input()` into a number.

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

# ### G13. Are hints enforced?
# Foundational / 3 marks / about 5 minutes / Parameters and arguments
#
# Write exactly what this program prints.
#
# ```python
# def double(n: int) -> int:
#     return n * 2
# print(double('ab'))
# print(double(4))
# ```
#
# **Expected output**
#
# ```text
# abab
# 8
# ```
#
# **Why.** Hints are notes for readers and editors. Python runs the function with any value that can be multiplied.
#
# **Step by step**
# - Call double() with n = 'ab'.
# - double() returns 'abab'.
# - Call double() with n = 4.
# - double() returns 8.
#
# **Watch out.** Expecting a TypeError on the first call.

# %%
def double(n: int) -> int:
    return n * 2
print(double('ab'))
print(double(4))

# ### G14. Return the average of the marks, or None when there are none
# Foundational / 3 marks / about 5 minutes / Parameters and arguments
#
# Return the average of the marks, or None when there are none. Add type hints to your answer.
#
# Signature: `average(marks: list[float])`
#
# Argument types in the tests: list. Return the result and do not print it.
#
# Sample results:
# - `average([80.0, 90.0])` returns `85.0`
# - `average([])` returns `None`

# %%
def average(marks: list[float]):
    if not marks:
        return None
    return sum(marks) / len(marks)

# **Why it works.** The return type could be written as float or None. That tells the caller to expect an empty case.
#
# **Steps for the first case**
# - Check the first case: average([80.0, 90.0]).
# - Call average() with marks = [80.0, 90.0].
# - Line 2: the condition is False.
# - average() returns 85.0.
#
# **Watch out.** Dividing before checking for an empty list.

# %%
assert average([80.0, 90.0]) == 85.0
assert average([]) == None
assert average([70.5]) == 70.5
print('All 3 tests passed')

# ### G15. Make the function do what its hint promises
# Foundational / 3 marks / about 5 minutes / Return values
#
# Correct the program. Goal: make the function do what its hint promises.
#
# ```python
# def greet(name: str) -> str:
#     print('Hi ' + name)
# print(greet('Mona').upper())
# ```
#
# Expected output:
#
# ```text
# HI MONA
# ```
#
# **Line 2.** Python reports AttributeError: 'NoneType' object has no attribute 'upper'
#
# **Why.** The hint promises text, but a function that only prints gives back None. None has no upper method.
#
# **Step by step**
# - Python reports AttributeError: 'NoneType' object has no attribute 'upper'
# - The cause is on line 2: "print('Hi ' + name)".
# - Change it to "return 'Hi ' + name".
# - Run the corrected program and compare it with the expected output 'HI MONA'.
#
# **Watch out.** Changing the hint to None instead of returning the text.

# %%
def greet(name: str) -> str:
    return 'Hi ' + name
print(greet('Mona').upper())

# ## Quick checks
# - When are hints worth adding? **On functions that other people, or you in six months, will call. A ten-line practice script does not need them.**

# ## Self-assessment
# - Which task took the longest, and which rule would have helped?
# - Repeat every task you could not finish without looking at the solution, on a different day.
# - Move on when you can solve four out of five tasks unaided.

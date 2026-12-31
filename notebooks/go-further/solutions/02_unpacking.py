# # Unpacking and named tuples
# **Ahmed Salama | Python Fundamentals & Applied Projects**
#
# Solution notebook. Try the student notebook first.
#
# Files created here are temporary. Download anything you want to keep. Use invented data only.

# ## Learning objectives
# - Explain the idea in one sentence.
# - Use it in a small program.
# - Know when a simpler tool is enough.

# ## Unpacking and named tuples
#
# ### In a nutshell
#
# Unpacking puts the parts of a list or tuple into separate names. A star collects everything that is left over.
#
# ### Think of it like this
#
# You open a shopping bag. The milk goes in the fridge, the bread goes in the box, and everything else goes on the table. The star is the table.

# %%
first, *rest = [90, 75, 60, 40]
print(first, rest)

*early, last = ["Mon", "Tue", "Wed"]
print(early, last)

# The starred name is always a list, and it may be empty.
#
# ### Ignoring parts you do not need

# %%
name, _, city = ("Mona", 23, "Dubai")
print(name, city)

# An underscore is a normal name. Programmers use it to say: I do not need this one.
#
# ### Tuples whose parts have names
#
# What does `row[2]` mean? You have to remember. A named tuple lets you write the meaning.

# %%
from collections import namedtuple

Student = namedtuple("Student", "name age city")
s = Student("Mona", 23, "Dubai")
print(s.city, s[2])
print(s)

# It still works as an ordinary tuple, so it cannot be changed by accident.
#
# **Common mistake.** Having too few names. `a, b = [1, 2, 3]` raises a ValueError. Write `a, *b` if the length can vary.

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

# ### G04. Who catches the rest?
# Foundational / 3 marks / about 5 minutes / Tuples
#
# Write exactly what this program prints.
#
# ```python
# first, *rest = [9, 4, 7]
# *start, last = 'abc'
# print(rest, start, last)
# ```
#
# **Expected output**
#
# ```text
# [4, 7] ['a', 'b'] c
# ```
#
# **Why.** The star collects whatever is left, always as a list. Text is unpacked letter by letter.
#
# **Step by step**
# - Line 1: first becomes 9.
# - Line 1: rest becomes [4, 7].
# - Line 2: start becomes ['a', 'b'].
# - Line 2: last becomes 'c'.
# - Line 3 prints "[4, 7] ['a', 'b'] c".
#
# **Watch out.** Writing ab for start instead of a list.

# %%
first, *rest = [9, 4, 7]
*start, last = 'abc'
print(rest, start, last)

# ### G05. Return a tuple with the first item, the last item and how many items lie between them
# Foundational / 3 marks / about 5 minutes / Tuples
#
# Return a tuple with the first item, the last item and how many items lie between them. Return None if there are fewer than two items.
#
# Signature: `ends(items)`
#
# Argument types in the tests: list. Return the result and do not print it.
#
# Sample results:
# - `ends([4, 5, 6, 7])` returns `(4, 7, 2)`
# - `ends([1, 2])` returns `(1, 2, 0)`

# %%
def ends(items):
    if len(items) < 2:
        return None
    first, *middle, last = items
    return (first, last, len(middle))

# **Why it works.** The star may collect nothing, so two items work without a special case.
#
# **Steps for the first case**
# - Check the first case: ends([4, 5, 6, 7]).
# - Call ends() with items = [4, 5, 6, 7].
# - Line 2: the condition is False.
# - Line 4: first becomes 4.
# - Line 4: middle becomes [5, 6].
# - Line 4: last becomes 7.
# - ends() returns (4, 7, 2).
#
# **Watch out.** Forgetting that one item cannot fill two names.

# %%
assert ends([4, 5, 6, 7]) == (4, 7, 2)
assert ends([1, 2]) == (1, 2, 0)
assert ends([3]) == None
assert ends([]) == None
print('All 4 tests passed')

# ### G06. A tuple with names
# Intermediate / 4 marks / about 8 minutes / Tuples
#
# Write exactly what this program prints.
#
# ```python
# from collections import namedtuple
# Point = namedtuple('Point', 'x y')
# p = Point(3, 4)
# print(p.x + p[1])
# print(p._replace(x=0), p)
# ```
#
# **Expected output**
#
# ```text
# 7
# Point(x=0, y=4) Point(x=3, y=4)
# ```
#
# **Why.** The name and the position reach the same data. _replace builds a new tuple and leaves p alone.
#
# **Step by step**
# - Line 3: p becomes Point().
# - Line 4 prints '7'.
# - Line 5 prints 'Point(x=0, y=4) Point(x=3, y=4)'.
#
# **Watch out.** Expecting p to change.

# %%
from collections import namedtuple
Point = namedtuple('Point', 'x y')
p = Point(3, 4)
print(p.x + p[1])
print(p._replace(x=0), p)

# ## Quick checks
# - After `a, *b = [5]`, what is `b`? **An empty list. There was nothing left to collect.**

# ## Self-assessment
# - Which task took the longest, and which rule would have helped?
# - Repeat every task you could not finish without looking at the solution, on a different day.
# - Move on when you can solve four out of five tasks unaided.

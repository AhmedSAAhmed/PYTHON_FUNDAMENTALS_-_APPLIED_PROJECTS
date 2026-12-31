# # Generators: one item at a time
# **Ahmed Salama | Python Fundamentals & Applied Projects**
#
# Student notebook. Save a copy in Drive before you start.
#
# Files created here are temporary. Download anything you want to keep. Use invented data only.

# ## Learning objectives
# - Explain the idea in one sentence.
# - Use it in a small program.
# - Know when a simpler tool is enough.

# ## Generators: one item at a time
#
# ### In a nutshell
#
# A generator produces values one by one, only when you ask. It does not build the whole list first.
#
# ### Think of it like this
#
# You can cook fifty pancakes and then serve them, or you can make each one when somebody asks. The second way needs only one plate.

# %%
def countdown(n):
    while n > 0:
        yield n
        n -= 1

for number in countdown(3):
    print(number)

# `yield` hands over a value and pauses the function. The next request continues from the same place, with the variables as they were.
#
# ### Watch it pause

# %%
def steps():
    print("start")
    yield 1
    print("middle")
    yield 2

s = steps()
print("nothing has run yet")
print(next(s))
print(next(s))

# ### The short form

# %%
prices = [3, 8, 12]
print(sum(p * 2 for p in prices))
print(next((p for p in prices if p > 5), None))

# The first line adds the numbers without storing a second list. The second finds the first match and stops looking.
#
# ### When it helps
#
# Use a generator to read a very large file line by line, or when you may not need all the results. For a short list that you use several times, a normal list is simpler.
#
# **Common mistake.** Using a generator twice. Once it is finished, it is empty, and a second loop does nothing.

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

# ### G16. Pause and continue
# Intermediate / 4 marks / about 8 minutes / For loops
#
# Write exactly what this program prints.
#
# ```python
# def count(n):
#     while True:
#         yield n
#         n += 1
# c = count(5)
# print(next(c), next(c))
# print(next(c))
# ```

# %%
# Write your prediction as comments first.
# Then paste the program below and compare.


# ### G17. Return the first word with more than n letters, or None if there is none
# Foundational / 3 marks / about 5 minutes / For loops
#
# Return the first word with more than n letters, or None if there is none. Stop looking as soon as you find it.
#
# Signature: `first_long(words, n)`
#
# Argument types in the tests: list, int. Return the result and do not print it.
#
# Sample results:
# - `first_long(['tea', 'sugar', 'coffee'], 4)` returns `'sugar'`
# - `first_long(['a'], 3)` returns `None`

# %%
def first_long(words, n):
    pass

# %%
check([
    ("first_long(['tea', 'sugar', 'coffee'], 4)", 'sugar'),
    ("first_long(['a'], 3)", None),
    ('first_long([], 1)', None),
    ("first_long(['four'], 4)", None),
])

# ### G18. Use the same numbers twice
# Foundational / 3 marks / about 5 minutes / For loops
#
# Correct the program. Goal: use the same numbers twice.
#
# ```python
# nums = (n for n in [3, 5])
# print(sum(nums), max(nums))
# ```
#
# Expected output:
#
# ```text
# 8 5
# ```

# %%
# Corrected program:


# ## Quick checks
# - What does `list(countdown(3))` give?

# ## Self-assessment
# - Which task took the longest, and which rule would have helped?
# - Repeat every task you could not finish without looking at the solution, on a different day.
# - Move on when you can solve four out of five tasks unaided.

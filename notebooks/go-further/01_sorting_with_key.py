# # Sorting your way with key
# **Ahmed Salama | Python Fundamentals & Applied Projects**
#
# Student notebook. Save a copy in Drive before you start.
#
# Files created here are temporary. Download anything you want to keep. Use invented data only.

# ## Learning objectives
# - Explain the idea in one sentence.
# - Use it in a small program.
# - Know when a simpler tool is enough.

# ## Sorting your way with key
#
# ### In a nutshell
#
# `sorted` puts items in order. `key` tells it what to look at.
#
# ### Think of it like this
#
# A teacher can line up the same class by height, by name or by birthday. The students do not change. Only the question does. `key` is that question.

# %%
words = ["banana", "fig", "kiwi"]
print(sorted(words))
print(sorted(words, key=len))
print(sorted(words, key=len, reverse=True))

# `key=len` means: for each word, use its length to decide the order. Write `len` without brackets, because you are handing over the function and not calling it.
#
# ### Sorting records

# %%
marks = [("Mona", 82), ("Omar", 75), ("Lina", 91)]
print(sorted(marks, key=lambda row: row[1], reverse=True))
print(max(marks, key=lambda row: row[1]))

# `lambda row: row[1]` is a tiny function without a name. It receives a row and gives back its second part. `min` and `max` accept `key` too.
#
# ### Two rules at once

# %%
people = [("Omar", 20), ("Ana", 25), ("Mona", 20)]
print(sorted(people, key=lambda p: (p[1], p[0])))

# The tuple says: compare ages first, and use the name if the ages are equal.
#
# **Common mistake.** Writing `key=len()`. The brackets call the function at once, without a word to measure, and raise a TypeError.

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

# ### G01. Length first
# Foundational / 3 marks / about 5 minutes / Lists
#
# Write exactly what this program prints.
#
# ```python
# words = ['kiwi', 'fig', 'banana', 'plum']
# print(sorted(words, key=len))
# print(max(words, key=len))
# ```

# %%
# Write your prediction as comments first.
# Then paste the program below and compare.


# ### G02. Each item is a pair of a name and a price
# Foundational / 3 marks / about 5 minutes / Lists
#
# Each item is a pair of a name and a price. Return the items from cheapest to most expensive. Items with the same price keep their original order.
#
# Signature: `by_price(items)`
#
# Argument types in the tests: list. Return the result and do not print it.
#
# Sample results:
# - `by_price([('ink', 12), ('pen', 2)])` returns `[('pen', 2), ('ink', 12)]`
# - `by_price([('b', 5), ('a', 5)])` returns `[('b', 5), ('a', 5)]`

# %%
def by_price(items):
    pass

# %%
check([
    ("by_price([('ink', 12), ('pen', 2)])", [('pen', 2), ('ink', 12)]),
    ("by_price([('b', 5), ('a', 5)])", [('b', 5), ('a', 5)]),
    ('by_price([])', []),
])

# ### G03. Return the names from a dictionary of scores, highest score first
# Foundational / 3 marks / about 5 minutes / Lists
#
# Return the names from a dictionary of scores, highest score first. If two scores are equal, put the names in alphabetical order.
#
# Signature: `ranking(scores)`
#
# Argument types in the tests: dict. Return the result and do not print it.
#
# Sample results:
# - `ranking({'Omar': 75, 'Lina': 91, 'Mona': 82})` returns `['Lina', 'Mona', 'Omar']`
# - `ranking({'B': 5, 'A': 5, 'C': 9})` returns `['C', 'A', 'B']`

# %%
def ranking(scores):
    pass

# %%
check([
    ("ranking({'Omar': 75, 'Lina': 91, 'Mona': 82})", ['Lina', 'Mona', 'Omar']),
    ("ranking({'B': 5, 'A': 5, 'C': 9})", ['C', 'A', 'B']),
    ('ranking({})', []),
])

# ## Quick checks
# - How would you sort names without caring about capital letters?

# ## Self-assessment
# - Which task took the longest, and which rule would have helped?
# - Repeat every task you could not finish without looking at the solution, on a different day.
# - Move on when you can solve four out of five tasks unaided.

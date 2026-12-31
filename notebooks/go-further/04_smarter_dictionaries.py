# # Smarter dictionaries
# **Ahmed Salama | Python Fundamentals & Applied Projects**
#
# Student notebook. Save a copy in Drive before you start.
#
# Files created here are temporary. Download anything you want to keep. Use invented data only.

# ## Learning objectives
# - Explain the idea in one sentence.
# - Use it in a small program.
# - Know when a simpler tool is enough.

# ## Smarter dictionaries
#
# ### In a nutshell
#
# You can build a dictionary in one line, and you can let Python create missing entries for you.
#
# ### Think of it like this
#
# You are sorting post into named trays. With a normal dictionary, you must check whether a tray exists before you use it. A `defaultdict` puts out a new tray whenever a new name appears.
#
# ### Build it in one line

# %%
prices = {"pen": 2, "ink": 12, "cup": 8}
print({name: price * 2 for name, price in prices.items()})
print({name: price for name, price in prices.items() if price > 5})

# Read it as: this key and this value, for every pair, if the test is true.
#
# ### Grouping, three ways

# %%
from collections import defaultdict

words = ["ant", "bee", "ape", "bat"]

plain = {}
for w in words:
    if w[0] not in plain:
        plain[w[0]] = []
    plain[w[0]].append(w)

short = {}
for w in words:
    short.setdefault(w[0], []).append(w)

auto = defaultdict(list)
for w in words:
    auto[w[0]].append(w)

print(plain)
print(plain == short == auto)

# All three do the same job. Start with the first until it feels natural, then use `defaultdict` when you group a lot.
#
# ### Counting

# %%
from collections import Counter

votes = Counter(["tea", "coffee", "tea", "tea"])
print(votes["tea"], votes["water"])
print(votes.most_common(1))

# **Common mistake.** Looking up a missing key in a `defaultdict` just to check it. The lookup itself creates the entry. Use `in` to check.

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

# ### G10. Build and filter
# Intermediate / 4 marks / about 8 minutes / Dictionaries
#
# Write exactly what this program prints.
#
# ```python
# prices = {'pen': 2, 'ink': 12, 'cup': 8}
# big = {k: v * 2 for k, v in prices.items() if v > 5}
# print(big)
# ```

# %%
# Write your prediction as comments first.
# Then paste the program below and compare.


# ### G11. Return a dictionary from each word to its length
# Foundational / 3 marks / about 5 minutes / Dictionaries
#
# Return a dictionary from each word to its length. Leave out empty words. Write it in one line if you can.
#
# Signature: `lengths(words)`
#
# Argument types in the tests: list. Return the result and do not print it.
#
# Sample results:
# - `lengths(['tea', 'milk'])` returns `{'tea': 3, 'milk': 4}`
# - `lengths(['', 'a'])` returns `{'a': 1}`

# %%
def lengths(words):
    pass

# %%
check([
    ("lengths(['tea', 'milk'])", {'tea': 3, 'milk': 4}),
    ("lengths(['', 'a'])", {'a': 1}),
    ('lengths([])', {}),
    ("lengths(['go', 'go'])", {'go': 2}),
])

# ### G12. Group people by city
# Foundational / 3 marks / about 5 minutes / Dictionaries
#
# Group people by city. The input is a list of pairs of name and city. Return an ordinary dictionary from each city to its list of names.
#
# Signature: `by_city(people)`
#
# Argument types in the tests: list. Return the result and do not print it.
#
# Sample results:
# - `by_city([('Mona', 'Dubai'), ('Omar', 'Cairo'), ('Lina', 'Dubai')])` returns `{'Dubai': ['Mona', 'Lina'], 'Cairo': ['Omar']}`
# - `by_city([])` returns `{}`

# %%
def by_city(people):
    pass

# %%
check([
    ("by_city([('Mona', 'Dubai'), ('Omar', 'Cairo'), ('Lina', 'Dubai')])", {'Dubai': ['Mona', 'Lina'], 'Cairo': ['Omar']}),
    ('by_city([])', {}),
    ("by_city([('A', 'X')])", {'X': ['A']}),
])

# ## Quick checks
# - What does `defaultdict(int)` give for a key it has not seen?

# ## Self-assessment
# - Which task took the longest, and which rule would have helped?
# - Repeat every task you could not finish without looking at the solution, on a different day.
# - Move on when you can solve four out of five tasks unaided.

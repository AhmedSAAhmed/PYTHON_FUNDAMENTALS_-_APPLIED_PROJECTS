# # Smarter dictionaries
# **Ahmed Salama | Python Fundamentals & Applied Projects**
#
# Solution notebook. Try the student notebook first.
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
#
# **Expected output**
#
# ```text
# {'ink': 24, 'cup': 16}
# ```
#
# **Why.** pen is left out by the test. The other prices are doubled.
#
# **Step by step**
# - Line 1: prices becomes {'pen': 2, 'ink': 12, 'cup': 8}.
# - Call <dictcomp>().
# - Line 2: k becomes 'pen'.
# - Line 2: v becomes 2.
# - Line 2: k becomes 'ink'.
# - Line 2: v becomes 12.
# - Line 2: k becomes 'cup'.
# - Line 2: v becomes 8.
# - Line 3 prints "{'ink': 24, 'cup': 16}".
#
# **Watch out.** Testing the doubled price instead of the original.

# %%
prices = {'pen': 2, 'ink': 12, 'cup': 8}
big = {k: v * 2 for k, v in prices.items() if v > 5}
print(big)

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
    return {w: len(w) for w in words if w}

# **Why it works.** An empty word is false, so the test removes it. A repeated word simply writes the same entry again.
#
# **Steps for the first case**
# - Check the first case: lengths(['tea', 'milk']).
# - Call lengths() with words = ['tea', 'milk'].
# - Call <dictcomp>().
# - Line 2: w becomes 'tea'.
# - Line 2: w becomes 'milk'.
# - lengths() returns {'tea': 3, 'milk': 4}.
#
# **Watch out.** Using a list of pairs instead of a dictionary.

# %%
assert lengths(['tea', 'milk']) == {'tea': 3, 'milk': 4}
assert lengths(['', 'a']) == {'a': 1}
assert lengths([]) == {}
assert lengths(['go', 'go']) == {'go': 2}
print('All 4 tests passed')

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
    from collections import defaultdict
    groups = defaultdict(list)
    for name, city in people:
        groups[city].append(name)
    return dict(groups)

# **Why it works.** A missing city gets an empty list by itself. dict turns the result into an ordinary dictionary.
#
# **Steps for the first case**
# - Check the first case: by_city([('Mona', 'Dubai'), ('Omar', 'Cairo'), ('Lina', 'Dubai')]).
# - Call by_city() with people = [('Mona', 'Dubai'), ('Omar', 'Cairo'), ('Lina', 'Dubai')].
# - Line 3: groups becomes defaultdict(<class 'list'>, {}).
# - Line 4: name becomes 'Mona'.
# - Line 4: city becomes 'Dubai'.
# - Line 5: groups becomes defaultdict(<class 'list'>, {'Dubai': ['Mona']}).
# - Line 4: name becomes 'Omar'.
# - Line 4: city becomes 'Cairo'.
# - Line 5: groups becomes defaultdict(<class 'list'>, {'Dubai': ['Mona'], 'Cairo': ['Omar']}).
# - Line 4: name becomes 'Lina'.
# - The same pattern continues for 2 more steps.
# - by_city() returns {'Dubai': ['Mona', 'Lina'], 'Cairo': ['Omar']}.
#
# **Watch out.** Assigning a new list for each person, which keeps only the last name.

# %%
assert by_city([('Mona', 'Dubai'), ('Omar', 'Cairo'), ('Lina', 'Dubai')]) == {'Dubai': ['Mona', 'Lina'], 'Cairo': ['Omar']}
assert by_city([]) == {}
assert by_city([('A', 'X')]) == {'X': ['A']}
print('All 3 tests passed')

# ## Quick checks
# - What does `defaultdict(int)` give for a key it has not seen? **0, because `int()` returns 0. That makes it handy for counting.**

# ## Self-assessment
# - Which task took the longest, and which rule would have helped?
# - Repeat every task you could not finish without looking at the solution, on a different day.
# - Move on when you can solve four out of five tasks unaided.

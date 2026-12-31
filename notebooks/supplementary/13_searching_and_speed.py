# # Searching, sorting and speed
# **Ahmed Salama | Python Fundamentals & Applied Projects**
#
# Student notebook. Save a copy in Drive before you start.
#
# Files created here are temporary. Download anything you want to keep. Use invented data only.

# ## Learning objectives
# - Search a sorted list by halving.
# - Explain Big-O with an everyday example.

# ## Searching and sorting
#
# ### In a nutshell
#
# To find something in a mixed-up list, check every item. If the list is sorted, open it in the middle and throw away half each time.
#
# ### Think of it like this
#
# Looking for a name in a printed phone book, you do not start on page 1. You open it near the middle, see whether you are too far on or not far enough, and repeat with the half that is left.
#
# ### Checking every item: linear search

# %%
def find(items, target):
    for i, item in enumerate(items):
        if item == target:
            return i
    return None

print(find([8, 3, 9, 1], 9))
print(find([8, 3, 9, 1], 5))

# ### Halving a sorted list: binary search

# %%
def find_sorted(items, target):
    low, high = 0, len(items) - 1
    while low <= high:
        mid = (low + high) // 2
        if items[mid] == target:
            return mid
        if items[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return None

print(find_sorted([1, 3, 8, 9, 14], 9))
print(find_sorted([1, 3, 8, 9, 14], 4))

# `low` and `high` mark the part that could still hold the answer. If they cross, the value is not there.
#
# Choose a number and step through the search.
#
# The course website has an interactive version of this step.
#
# ### How sorting works
#
# Selection sort is easy to follow. Find the smallest item, move it to the front, and repeat with the rest.

# %%
def selection_sort(items):
    items = items[:]
    for i in range(len(items)):
        smallest = i
        for j in range(i + 1, len(items)):
            if items[j] < items[smallest]:
                smallest = j
        items[i], items[smallest] = items[smallest], items[i]
        print(items)
    return items

selection_sort([5, 2, 9, 1])

# In real programs use `sorted(items)` or `items.sort()`. They are much faster. Write your own only to learn or when an exam asks for it.
#
# **Common mistake.** Using binary search on a list that is not sorted. It gives wrong answers without any error message.

# ## How fast is my code? Big-O in simple terms
#
# ### In a nutshell
#
# Big-O describes how the work grows when the data grows. It does not measure seconds. It answers one question: if I have twice as much data, how much more work is there?
#
# ### Think of it like this
#
# You have a class to deal with. - You switch on the light. It is one action, however many students there are. - You hand each student a paper. Twice the students means twice the work. - Every student shakes hands with every other student. Twice the students means about four times the handshakes.
#
# ### The four you will meet first
#
# - O(1), constant: read `items[0]`, or look up a key in a dictionary.
# - O(log n), halving: binary search.
# - O(n), one pass: a single loop over the data.
# - O(n²), every pair: a loop inside a loop over the same data.
#
# ### See the difference
#
# | Items | O(1) | O(log n) | O(n) | O(n²) |
# |---|---|---|---|---|
# | 8 | 1 | 3 | 8 | 64 |
# | 16 | 1 | 4 | 16 | 256 |
# | 1,000 | 1 | 9 | 1,000 | 1,000,000 |
#
# ### Count the steps yourself

# %%
def one_pass(n):
    return sum(1 for _ in range(n))

def every_pair(n):
    return sum(1 for i in range(n) for j in range(n))

for n in (10, 20, 40):
    print(n, one_pass(n), every_pair(n))

# When n doubles, the first count doubles and the second becomes four times as large.
#
# ### A common improvement

# %%
names = ["Mona", "Omar", "Lina"]
allowed = set(names)
print("Lina" in names, "Lina" in allowed)

# Both give the same answer. The list is checked item by item, but the set goes almost straight to the place. If you search many times, build a set first.
#
# ### Two simplifications
#
# Ignore fixed amounts, and keep the part that grows fastest. A loop followed by another loop is still O(n). Only a loop inside a loop multiplies.
#
# **Common mistake.** Worrying about speed when the data is small. For 20 items, choose the version that is easiest to read.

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

# ### Q09. Follow the halving
# Challenging / 6 marks / about 12 minutes / Lists
#
# Write exactly what this program prints.
#
# ```python
# items = [2, 5, 8, 12, 16, 23, 38]
# low, high = (0, 6)
# while low <= high:
#     mid = (low + high) // 2
#     print(items[mid], end=' ')
#     if items[mid] == 23:
#         break
#     if items[mid] < 23:
#         low = mid + 1
#     else:
#         high = mid - 1
# ```

# %%
# Write your prediction as comments first.
# Then paste the program below and compare.


# ### Q10. Find a number in a sorted list by halving
# Challenging / 6 marks / about 12 minutes / Lists
#
# Find a number in a sorted list by halving. Return its position, or None if it is not there. The numbers are all different.
#
# Signature: `locate(items, target)`
#
# Argument types in the tests: list, int. Return the result and do not print it.
#
# Sample results:
# - `locate([1, 3, 8, 9, 14], 9)` returns `3`
# - `locate([1, 3, 8, 9, 14], 4)` returns `None`

# %%
def locate(items, target):
    pass

# %%
check([
    ('locate([1, 3, 8, 9, 14], 9)', 3),
    ('locate([1, 3, 8, 9, 14], 4)', None),
    ('locate([], 1)', None),
    ('locate([5], 5)', 0),
    ('locate([1, 2], 2)', 1),
])

# ### Q11. Return a new sorted list with one more value added in the right place
# Intermediate / 4 marks / about 8 minutes / Lists
#
# Return a new sorted list with one more value added in the right place. Do not change the original list and do not sort again.
#
# Signature: `with_value(items, value)`
#
# Argument types in the tests: list, int. Return the result and do not print it.
#
# Sample results:
# - `with_value([1, 4, 9], 5)` returns `[1, 4, 5, 9]`
# - `with_value([], 3)` returns `[3]`

# %%
def with_value(items, value):
    pass

# %%
check([
    ('with_value([1, 4, 9], 5)', [1, 4, 5, 9]),
    ('with_value([], 3)', [3]),
    ('with_value([2, 3], 1)', [1, 2, 3]),
    ('with_value([2, 3], 9)', [2, 3, 9]),
    ('with_value([2, 2], 2)', [2, 2, 2]),
])

# ### Q12. Search for 9 without going round for ever
# Challenging / 6 marks / about 12 minutes / Lists
#
# Correct the program. Goal: search for 9 without going round for ever.
#
# ```python
# items = [1, 9]
# low, high = 0, 1
# while low <= high:
#     mid = (low + high) // 2
#     if items[mid] == 9:
#         print('found at', mid)
#         break
#     if items[mid] < 9:
#         low = mid
#     else:
#         high = mid - 1
# ```
#
# Expected output:
#
# ```text
# found at 1
# ```

# %%
# Corrected program:


# ### Q13. One loop or two?
# Intermediate / 4 marks / about 8 minutes / Nested loops
#
# Write exactly what this program prints.
#
# ```python
# n = 5
# single = 0
# pairs = 0
# for i in range(n):
#     single += 1
#     for j in range(i + 1, n):
#         pairs += 1
# print(single, pairs)
# ```

# %%
# Write your prediction as comments first.
# Then paste the program below and compare.


# ### Q14. How many halvings?
# Foundational / 3 marks / about 5 minutes / While loops
#
# Write exactly what this program prints.
#
# ```python
# n = 1000
# steps = 0
# while n > 1:
#     n //= 2
#     steps += 1
# print(steps)
# ```

# %%
# Write your prediction as comments first.
# Then paste the program below and compare.


# ### Q15. Make every later check fast and remove the repeated name
# Foundational / 3 marks / about 5 minutes / Sets
#
# Replace the blank so that the program does this: make every later check fast and remove the repeated name.
#
# ```python
# names = ____(['Ana', 'Ben', 'Ana'])
# print('Ben' in names, len(names))
# ```
#
# Expected output:
#
# ```text
# True 2
# ```

# %%
# Completed program:


# ### Q16. Return a sorted list of the values that appear in both lists, each only once
# Foundational / 3 marks / about 5 minutes / Sets
#
# Return a sorted list of the values that appear in both lists, each only once. Avoid a loop inside a loop.
#
# Signature: `shared(a, b)`
#
# Argument types in the tests: list, list. Return the result and do not print it.
#
# Sample results:
# - `shared([3, 1, 3, 2], [3, 2, 9])` returns `[2, 3]`
# - `shared([], [1])` returns `[]`

# %%
def shared(a, b):
    pass

# %%
check([
    ('shared([3, 1, 3, 2], [3, 2, 9])', [2, 3]),
    ('shared([], [1])', []),
    ('shared([1], [2])', []),
    ("shared(['x', 'y'], ['y'])", ['y']),
])

# ## Quick checks
# - A sorted list has 1,000 items. About how many checks does binary search need at most?
# - What is the Big-O of a function that loops through a list once and then prints the first item?

# ## Self-assessment
# - Which task took the longest, and which rule would have helped?
# - Repeat every task you could not finish without looking at the solution, on a different day.
# - Move on when you can solve four out of five tasks unaided.

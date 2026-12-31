# # Searching, sorting and speed
# **Ahmed Salama | Python Fundamentals & Applied Projects**
#
# Solution notebook. Try the student notebook first.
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
#
# **Expected output**
#
# ```text
# 12 23 
# ```
#
# **Why.** The middle position 3 holds 12, which is too small. The next middle is position 5, which holds 23.
#
# **Step by step**
# - Line 1: items becomes [2, 5, 8, 12, 16, 23, 38].
# - Line 2: low becomes 0.
# - Line 2: high becomes 6.
# - Line 3: the condition is True.
# - Line 4: mid becomes 3.
# - Line 5 prints '12 '.
# - Line 6: the condition is False.
# - Line 8: the condition is True.
# - Line 9: low becomes 4.
# - Line 3: the condition is True.
# - Line 4: mid becomes 5.
# - Line 5 prints '23 '.
# - Line 6: the condition is True.
#
# **Watch out.** Checking the items one by one from the left.

# %%
items = [2, 5, 8, 12, 16, 23, 38]
low, high = (0, 6)
while low <= high:
    mid = (low + high) // 2
    print(items[mid], end=' ')
    if items[mid] == 23:
        break
    if items[mid] < 23:
        low = mid + 1
    else:
        high = mid - 1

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
    low, high = (0, len(items) - 1)
    while low <= high:
        mid = (low + high) // 2
        if items[mid] == target:
            return mid
        if items[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return None

# **Why it works.** Each pass throws away the half that cannot hold the answer. When low passes high, nothing is left.
#
# **Steps for the first case**
# - Check the first case: locate([1, 3, 8, 9, 14], 9).
# - Call locate() with items = [1, 3, 8, 9, 14], target = 9.
# - Line 2: low becomes 0.
# - Line 2: high becomes 4.
# - Line 3: the condition is True.
# - Line 4: mid becomes 2.
# - Line 5: the condition is False.
# - Line 7: the condition is True.
# - Line 8: low becomes 3.
# - Line 3: the condition is True.
# - The same pattern continues for 2 more steps.
# - locate() returns 3.
#
# **Watch out.** Writing while low < high, which skips a list with one item.

# %%
assert locate([1, 3, 8, 9, 14], 9) == 3
assert locate([1, 3, 8, 9, 14], 4) == None
assert locate([], 1) == None
assert locate([5], 5) == 0
assert locate([1, 2], 2) == 1
print('All 5 tests passed')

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
    result = items[:]
    i = 0
    while i < len(result) and result[i] < value:
        i += 1
    result.insert(i, value)
    return result

# **Why it works.** Walk past every smaller number and insert there. The length test covers a value that belongs at the end.
#
# **Steps for the first case**
# - Check the first case: with_value([1, 4, 9], 5).
# - Call with_value() with items = [1, 4, 9], value = 5.
# - Line 2: result becomes [1, 4, 9].
# - Line 3: i becomes 0.
# - Line 4: the condition is True.
# - Line 5: i becomes 1.
# - Line 4: the condition is True.
# - Line 5: i becomes 2.
# - Line 4: the condition is False.
# - Line 6: result becomes [1, 4, 5, 9].
# - with_value() returns [1, 4, 5, 9].
#
# **Watch out.** Inserting into the original list.

# %%
assert with_value([1, 4, 9], 5) == [1, 4, 5, 9]
assert with_value([], 3) == [3]
assert with_value([2, 3], 1) == [1, 2, 3]
assert with_value([2, 3], 9) == [2, 3, 9]
assert with_value([2, 2], 2) == [2, 2, 2]
print('All 5 tests passed')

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
#
# **Line 9.** The program never finishes.
#
# **Why.** The middle item has already been checked, so leave it out. Otherwise the range never becomes smaller.
#
# **Step by step**
# - The program never finishes.
# - The cause is on line 9: 'low = mid'.
# - Change it to 'low = mid + 1'.
# - Run the corrected program and compare it with the expected output 'found at 1'.
#
# **Watch out.** Adding a limit to the loop instead of correcting the step.

# %%
items = [1, 9]
low, high = 0, 1
while low <= high:
    mid = (low + high) // 2
    if items[mid] == 9:
        print('found at', mid)
        break
    if items[mid] < 9:
        low = mid + 1
    else:
        high = mid - 1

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
#
# **Expected output**
#
# ```text
# 5 10
# ```
#
# **Why.** The outer loop runs 5 times. The inner one runs 4, 3, 2, 1 and 0 times, which makes 10.
#
# **Step by step**
# - Line 1: n becomes 5.
# - Line 2: single becomes 0.
# - Line 3: pairs becomes 0.
# - Line 4: i becomes 0.
# - Line 5: single becomes 1.
# - Line 6: j becomes 1.
# - Line 7: pairs becomes 1.
# - Line 6: j becomes 2.
# - Line 7: pairs becomes 2.
# - Line 6: j becomes 3.
# - Line 7: pairs becomes 3.
# - Line 6: j becomes 4.
# - The same pattern continues for 20 more steps.
# - Line 8 prints '5 10'.
#
# **Watch out.** Answering 25. The inner loop starts after i.

# %%
n = 5
single = 0
pairs = 0
for i in range(n):
    single += 1
    for j in range(i + 1, n):
        pairs += 1
print(single, pairs)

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
#
# **Expected output**
#
# ```text
# 9
# ```
#
# **Why.** 500, 250, 125, 62, 31, 15, 7, 3, 1 makes nine steps. This is why binary search is so quick.
#
# **Step by step**
# - Line 1: n becomes 1000.
# - Line 2: steps becomes 0.
# - Line 3: the condition is True.
# - Line 4: n becomes 500.
# - Line 5: steps becomes 1.
# - Line 3: the condition is True.
# - Line 4: n becomes 250.
# - Line 5: steps becomes 2.
# - Line 3: the condition is True.
# - Line 4: n becomes 125.
# - Line 5: steps becomes 3.
# - Line 3: the condition is True.
# - The same pattern continues for 18 more steps.
# - Line 6 prints '9'.
#
# **Watch out.** Expecting hundreds of steps.

# %%
n = 1000
steps = 0
while n > 1:
    n //= 2
    steps += 1
print(steps)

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
#
# **Missing part:** `set`
#
# **Why.** A set keeps one copy of each value and finds a value without checking them all.
#
# **Step by step**
# - Line 1: names becomes {'Ana', 'Ben'}.
# - Line 2 prints 'True 2'.
#
# **Watch out.** Using list, which keeps the repeat and checks item by item.

# %%
names = set(['Ana', 'Ben', 'Ana'])
print('Ben' in names, len(names))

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
    return sorted(set(a) & set(b))

# **Why it works.** Building the sets takes one pass over each list. Comparing every pair would take far longer on large lists.
#
# **Steps for the first case**
# - Check the first case: shared([3, 1, 3, 2], [3, 2, 9]).
# - Call shared() with a = [3, 1, 3, 2], b = [3, 2, 9].
# - shared() returns [2, 3].
#
# **Watch out.** Using a nested loop, which also returns repeats.

# %%
assert shared([3, 1, 3, 2], [3, 2, 9]) == [2, 3]
assert shared([], [1]) == []
assert shared([1], [2]) == []
assert shared(['x', 'y'], ['y']) == ['y']
print('All 4 tests passed')

# ## Quick checks
# - A sorted list has 1,000 items. About how many checks does binary search need at most? **About 10. Halving 1,000 ten times leaves less than one item.**
# - What is the Big-O of a function that loops through a list once and then prints the first item? **O(n). The single print adds a fixed amount, which does not change how the work grows.**

# ## Self-assessment
# - Which task took the longest, and which rule would have helped?
# - Repeat every task you could not finish without looking at the solution, on a different day.
# - Move on when you can solve four out of five tasks unaided.

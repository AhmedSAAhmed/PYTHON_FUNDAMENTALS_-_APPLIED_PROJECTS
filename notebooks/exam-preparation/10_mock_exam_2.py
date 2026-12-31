# # Mock examination 2: Data Structures, Functions and Problem Solving
# **Ahmed Salama | Python Fundamentals & Applied Projects**
#
# Student notebook. Save a copy in Drive before you start.
#
# Files created here are temporary. Download anything you want to keep. Use invented data only.

# ## Learning objectives
# - Complete the paper in 90 minutes.
# - Total: 75 marks.
# - This is an original practice paper. It is not an official university paper.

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

# ## Multiple choice (10 marks)
#
# ### M2-01. What is printed?
# Intermediate / 1 marks / about 1 minutes / Lists
#
# ```python
# a = [4, 1, 3]
# b = a.sort()
# print(b)
# ```
#
# A. `[1, 3, 4]`  
# B. `[4, 1, 3]`  
# C. `None`  
# D. `1`  

# %%
answer = ''  # A, B, C or D

# ### M2-02. Which value is a tuple with one member?
# Intermediate / 1 marks / about 1 minutes / Tuples
#
# A. `("a")`  
# B. `("a",)`  
# C. `["a"]`  
# D. `{"a"}`  

# %%
answer = ''  # A, B, C or D

# ### M2-03. What is printed?
# Intermediate / 1 marks / about 1 minutes / Sets
#
# ```python
# print(len(set("banana")))
# ```
#
# A. `6`  
# B. `3`  
# C. `2`  
# D. `1`  

# %%
answer = ''  # A, B, C or D

# ### M2-04. What does d.get("x") return when "x" is not a key?
# Intermediate / 1 marks / about 1 minutes / Dictionaries
#
# A. `0`  
# B. `A KeyError`  
# C. `None`  
# D. `False`  

# %%
answer = ''  # A, B, C or D

# ### M2-05. What is printed?
# Intermediate / 1 marks / about 1 minutes / Indexing and slicing
#
# ```python
# items = [5, 6, 7, 8]
# print(items[-3:-1])
# ```
#
# A. `[6, 7]`  
# B. `[6, 7, 8]`  
# C. `[7, 8]`  
# D. `[5, 6]`  

# %%
answer = ''  # A, B, C or D

# ### M2-06. What is printed?
# Intermediate / 1 marks / about 1 minutes / List comprehensions
#
# ```python
# print([n * n for n in range(4) if n % 2])
# ```
#
# A. `[0, 4]`  
# B. `[1, 9]`  
# C. `[1, 3]`  
# D. `[0, 1, 4, 9]`  

# %%
answer = ''  # A, B, C or D

# ### M2-07. Which of these can be a dictionary key?
# Intermediate / 1 marks / about 1 minutes / Mutability and immutability
#
# A. `[1, 2]`  
# B. `{1, 2}`  
# C. `(1, 2)`  
# D. `{1: 2}`  

# %%
answer = ''  # A, B, C or D

# ### M2-08. What is printed?
# Intermediate / 1 marks / about 1 minutes / Parameters and arguments
#
# ```python
# def f(a, b=2, c=3):
#     return a + b * c
# print(f(1, c=5))
# ```
#
# A. `11`  
# B. `7`  
# C. `16`  
# D. `9`  

# %%
answer = ''  # A, B, C or D

# ### M2-09. A function ends without reaching a return statement. What does the call produce?
# Intermediate / 1 marks / about 1 minutes / Return values
#
# A. `0`  
# B. `An empty string`  
# C. `None`  
# D. `An error`  

# %%
answer = ''  # A, B, C or D

# ### M2-10. What is printed?
# Intermediate / 1 marks / about 1 minutes / Local and global scope
#
# ```python
# n = 1
# def f():
#     n = 7
# f()
# print(n)
# ```
#
# A. `7`  
# B. `1`  
# C. `8`  
# D. `None`  

# %%
answer = ''  # A, B, C or D

# ## Code tracing (15 marks)
#
# ### M2-11. A changing list
# Intermediate / 3 marks / about 4 minutes / Lists
#
# Write exactly what this program prints.
#
# ```python
# a = [3, 8, 5]
# a.append(a[0] + a[-1])
# del a[1]
# a[0] = len(a)
# print(a)
# ```

# %%
# Write your prediction as comments first.
# Then paste the program below and compare.


# ### M2-12. Counting votes
# Intermediate / 3 marks / about 4 minutes / Dictionaries
#
# Write exactly what this program prints.
#
# ```python
# votes = ['b', 'a', 'b', 'c', 'a', 'b']
# count = {}
# for v in votes:
#     count[v] = count.get(v, 0) + 1
# print(count)
# print(max(count, key=count.get))
# ```

# %%
# Write your prediction as comments first.
# Then paste the program below and compare.


# ### M2-13. Two names, one list
# Intermediate / 3 marks / about 4 minutes / Mutability and immutability
#
# Write exactly what this program prints.
#
# ```python
# def grow(items):
#     items.append(0)
#     items = [9]
#     return items
# a = [1]
# b = grow(a)
# print(a, b)
# ```

# %%
# Write your prediction as comments first.
# Then paste the program below and compare.


# ### M2-14. Scopes at work
# Intermediate / 3 marks / about 4 minutes / Local and global scope
#
# Write exactly what this program prints.
#
# ```python
# x = 2
#
# def outer():
#     x = 5
#
#     def inner(y):
#         return x + y
#     return inner(x)
# print(outer(), x)
# ```

# %%
# Write your prediction as comments first.
# Then paste the program below and compare.


# ### M2-15. Swapping pairs
# Intermediate / 3 marks / about 4 minutes / Tuples
#
# Write exactly what this program prints.
#
# ```python
# pairs = [(1, 'x'), (2, 'y')]
# out = {}
# for n, s in pairs:
#     out[s] = n * 10
# a, b = out.values()
# print(b - a, list(out))
# ```

# %%
# Write your prediction as comments first.
# Then paste the program below and compare.


# ## Data structures (15 marks)
#
# ### M2-16. Return a dictionary that maps each word length to the list of words of that length
# Intermediate / 5 marks / about 6 minutes / Dictionaries
#
# Return a dictionary that maps each word length to the list of words of that length. Keep the words in their original order. Skip empty strings.
#
# Signature: `by_length(words)`
#
# Argument types in the tests: list. Return the result and do not print it.
#
# Sample results:
# - `by_length(['tea', 'milk', 'jam'])` returns `{3: ['tea', 'jam'], 4: ['milk']}`
# - `by_length([])` returns `{}`

# %%
def by_length(words):
    pass

# %%
check([
    ("by_length(['tea', 'milk', 'jam'])", {3: ['tea', 'jam'], 4: ['milk']}),
    ('by_length([])', {}),
    ("by_length(['', 'a'])", {1: ['a']}),
    ("by_length(['go', 'go'])", {2: ['go', 'go']}),
])

# ### M2-17. Compare two lists of student names
# Intermediate / 5 marks / about 6 minutes / Sets
#
# Compare two lists of student names. Return a tuple with three sorted lists: names in both, names only in the first, and names only in the second.
#
# Signature: `compare(first, second)`
#
# Argument types in the tests: list, list. Return the result and do not print it.
#
# Sample results:
# - `compare(['Omar', 'Lina'], ['Lina', 'Maya'])` returns `(['Lina'], ['Omar'], ['Maya'])`
# - `compare([], ['A'])` returns `([], [], ['A'])`

# %%
def compare(first, second):
    pass

# %%
check([
    ("compare(['Omar', 'Lina'], ['Lina', 'Maya'])", (['Lina'], ['Omar'], ['Maya'])),
    ("compare([], ['A'])", ([], [], ['A'])),
    ("compare(['B', 'A'], ['A', 'B'])", (['A', 'B'], [], [])),
    ('compare([], [])', ([], [], [])),
])

# ### M2-18. Merge overlapping time slots
# Intermediate / 5 marks / about 6 minutes / Lists
#
# Merge overlapping time slots. Each slot is a list [start, end]. Return a new list of merged slots ordered by start. Slots that touch are merged.
#
# Signature: `merge_slots(slots)`
#
# Argument types in the tests: list. Return the result and do not print it.
#
# Sample results:
# - `merge_slots([[9, 11], [10, 12]])` returns `[[9, 12]]`
# - `merge_slots([[13, 14], [9, 10]])` returns `[[9, 10], [13, 14]]`

# %%
def merge_slots(slots):
    pass

# %%
check([
    ('merge_slots([[9, 11], [10, 12]])', [[9, 12]]),
    ('merge_slots([[13, 14], [9, 10]])', [[9, 10], [13, 14]]),
    ('merge_slots([[1, 5], [2, 3]])', [[1, 5]]),
    ('merge_slots([[1, 2], [2, 3]])', [[1, 3]]),
    ('merge_slots([])', []),
])

# ## Function writing (15 marks)
#
# ### M2-19. Return the price after a percentage discount, rounded to 2 decimals
# Intermediate / 5 marks / about 6 minutes / Parameters and arguments
#
# Return the price after a percentage discount, rounded to 2 decimals. The default discount is 10. Return None if the discount is below 0 or above 100.
#
# Signature: `sale(price, percent=10)`
#
# Argument types in the tests: int or int, int. Return the result and do not print it.
#
# Sample results:
# - `sale(200)` returns `180.0`
# - `sale(80, 25)` returns `60.0`

# %%
def sale(price, percent=10):
    pass

# %%
check([
    ('sale(200)', 180.0),
    ('sale(80, 25)', 60.0),
    ('sale(50, 0)', 50.0),
    ('sale(50, 100)', 0.0),
    ('sale(50, -1)', None),
    ('sale(50, 101)', None),
])

# ### M2-20. Return the longest word in a sentence
# Intermediate / 5 marks / about 6 minutes / Return values
#
# Return the longest word in a sentence. If several words share the greatest length, return the first. Return an empty string when there are no words.
#
# Signature: `longest(text)`
#
# Argument types in the tests: str. Return the result and do not print it.
#
# Sample results:
# - `longest('the quick brown fox')` returns `'quick'`
# - `longest('')` returns `''`

# %%
def longest(text):
    pass

# %%
check([
    ("longest('the quick brown fox')", 'quick'),
    ("longest('')", ''),
    ("longest('  ')", ''),
    ("longest('aa bb')", 'aa'),
])

# ### M2-21. Return True if two strings contain the same letters the same number of times, ignoring case and spaces
# Intermediate / 5 marks / about 6 minutes / Defining and calling functions
#
# Return True if two strings contain the same letters the same number of times, ignoring case and spaces.
#
# Signature: `anagram(a, b)`
#
# Argument types in the tests: str, str. Return the result and do not print it.
#
# Sample results:
# - `anagram('Dormitory', 'dirty room')` returns `True`
# - `anagram('abc', 'abd')` returns `False`

# %%
def anagram(a, b):
    pass

# %%
check([
    ("anagram('Dormitory', 'dirty room')", True),
    ("anagram('abc', 'abd')", False),
    ("anagram('aab', 'abb')", False),
    ("anagram('', '')", True),
])

# ## Recursion (10 marks)
#
# ### M2-22. Without using a loop, return the sum of the squares from 1 to n
# Intermediate / 5 marks / about 6 minutes / Recursion
#
# Without using a loop, return the sum of the squares from 1 to n. Return 0 for n below 1.
#
# Signature: `squares(n)`
#
# Argument types in the tests: int. Return the result and do not print it.
#
# Sample results:
# - `squares(3)` returns `14`
# - `squares(1)` returns `1`

# %%
def squares(n):
    pass

# %%
check([
    ('squares(3)', 14),
    ('squares(1)', 1),
    ('squares(0)', 0),
    ('squares(-4)', 0),
    ('squares(10)', 385),
])

# ### M2-23. Use recursion to count how many times a value appears in a nested list
# Intermediate / 5 marks / about 6 minutes / Recursion
#
# Use recursion to count how many times a value appears in a nested list. The list may contain further lists at any depth.
#
# Signature: `count_in(items, value)`
#
# Argument types in the tests: list, int. Return the result and do not print it.
#
# Sample results:
# - `count_in([1, [2, 1], [[1]]], 1)` returns `3`
# - `count_in([], 5)` returns `0`

# %%
def count_in(items, value):
    pass

# %%
check([
    ('count_in([1, [2, 1], [[1]]], 1)', 3),
    ('count_in([], 5)', 0),
    ('count_in([[], [3]], 3)', 1),
    ('count_in([1, 2], 9)', 0),
])

# ## Debugging (10 marks)
#
# ### M2-24. Keep the original list unchanged
# Intermediate / 2 marks / about 2 minutes / Mutability and immutability
#
# Correct the program. Goal: keep the original list unchanged.
#
# ```python
# original = [3, 1, 2]
# ordered = original
# ordered.sort()
# print(original, ordered)
# ```
#
# Expected output:
#
# ```text
# [3, 1, 2] [1, 2, 3]
# ```

# %%
# Corrected program:


# ### M2-25. Print the total stock
# Intermediate / 2 marks / about 2 minutes / Dictionaries
#
# Correct the program. Goal: print the total stock.
#
# ```python
# stock = {"pen": 3, "ink": 4}
# total = 0
# for item in stock:
#     total += item
# print(total)
# ```
#
# Expected output:
#
# ```text
# 7
# ```

# %%
# Corrected program:


# ### M2-26. Return the largest price
# Intermediate / 2 marks / about 2 minutes / Return values
#
# Correct the program. Goal: return the largest price.
#
# ```python
# def highest(prices):
#     top = prices[0]
#     for p in prices:
#         if p > top:
#             top = p
#         return top
# print(highest([4, 9, 6]))
# ```
#
# Expected output:
#
# ```text
# 9
# ```

# %%
# Corrected program:


# ### M2-27. Pass the arguments in the right order
# Intermediate / 2 marks / about 2 minutes / Parameters and arguments
#
# Correct the program. Goal: pass the arguments in the right order.
#
# ```python
# def ticket(name, seat):
#     return f"{name} sits in {seat}"
# print(ticket("A4", "Mona"))
# ```
#
# Expected output:
#
# ```text
# Mona sits in A4
# ```

# %%
# Corrected program:


# ### M2-28. Update the second field of a record
# Intermediate / 2 marks / about 2 minutes / Tuples
#
# Correct the program. Goal: update the second field of a record.
#
# ```python
# record = ("pen", 3)
# record[1] = 4
# print(record)
# ```
#
# Expected output:
#
# ```text
# ('pen', 4)
# ```

# %%
# Corrected program:


# ## Self-assessment
# - Which task took the longest, and which rule would have helped?
# - Repeat every task you could not finish without looking at the solution, on a different day.
# - Move on when you can solve four out of five tasks unaided.

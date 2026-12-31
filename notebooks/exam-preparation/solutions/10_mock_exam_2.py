# # Mock examination 2: Data Structures, Functions and Problem Solving
# **Ahmed Salama | Python Fundamentals & Applied Projects**
#
# Solution notebook. Try the student notebook first.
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
#
# **Answer: C.** sort changes the list in place and returns None. sorted would return a new list.
#
# **Watch out.** Expecting sort to return the sorted list.
#
# **Marking**
# - Full marks for the correct option.
# - No marks for more than one choice.
#
# ### M2-02. Which value is a tuple with one member?
# Intermediate / 1 marks / about 1 minutes / Tuples
#
# A. `("a")`  
# B. `("a",)`  
# C. `["a"]`  
# D. `{"a"}`  
#
# **Answer: B.** The comma makes the tuple. Parentheses alone only group an expression.
#
# **Watch out.** Leaving out the comma.
#
# **Marking**
# - Full marks for the correct option.
# - No marks for more than one choice.
#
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
#
# **Answer: B.** The distinct letters are b, a and n.
#
# **Watch out.** Counting every character.
#
# **Marking**
# - Full marks for the correct option.
# - No marks for more than one choice.
#
# ### M2-04. What does d.get("x") return when "x" is not a key?
# Intermediate / 1 marks / about 1 minutes / Dictionaries
#
# A. `0`  
# B. `A KeyError`  
# C. `None`  
# D. `False`  
#
# **Answer: C.** get returns its default, which is None unless you supply another value.
#
# **Watch out.** Expecting the same KeyError as d["x"].
#
# **Marking**
# - Full marks for the correct option.
# - No marks for more than one choice.
#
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
#
# **Answer: A.** Position -3 is 6. The stop position -1 is excluded, so 8 is left out.
#
# **Watch out.** Including the last member.
#
# **Marking**
# - Full marks for the correct option.
# - No marks for more than one choice.
#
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
#
# **Answer: B.** The condition keeps the odd numbers 1 and 3, and their squares are collected.
#
# **Watch out.** Collecting the numbers instead of their squares.
#
# **Marking**
# - Full marks for the correct option.
# - No marks for more than one choice.
#
# ### M2-07. Which of these can be a dictionary key?
# Intermediate / 1 marks / about 1 minutes / Mutability and immutability
#
# A. `[1, 2]`  
# B. `{1, 2}`  
# C. `(1, 2)`  
# D. `{1: 2}`  
#
# **Answer: C.** A key must be hashable. A tuple of numbers is. Lists, sets and dictionaries are not.
#
# **Watch out.** Choosing the list because it looks similar.
#
# **Marking**
# - Full marks for the correct option.
# - No marks for more than one choice.
#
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
#
# **Answer: A.** a is 1, b keeps its default 2 and c is 5. Multiplication comes first.
#
# **Watch out.** Giving 5 to b because it is the second argument.
#
# **Marking**
# - Full marks for the correct option.
# - No marks for more than one choice.
#
# ### M2-09. A function ends without reaching a return statement. What does the call produce?
# Intermediate / 1 marks / about 1 minutes / Return values
#
# A. `0`  
# B. `An empty string`  
# C. `None`  
# D. `An error`  
#
# **Answer: C.** Every call produces a value. Without return, that value is None.
#
# **Watch out.** Expecting the last printed value.
#
# **Marking**
# - Full marks for the correct option.
# - No marks for more than one choice.
#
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
#
# **Answer: B.** The assignment inside f creates a local n. The global value stays 1.
#
# **Watch out.** Believing that calling f changes the global.
#
# **Marking**
# - Full marks for the correct option.
# - No marks for more than one choice.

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
#
# **Expected output**
#
# ```text
# [3, 5, 8]
# ```
#
# **Why.** 8 is appended, giving four members. Deleting position 1 leaves 3, 5, 8. Then the length 3 is stored at position 0.
#
# **Step by step**
# - Line 1: a becomes [3, 8, 5].
# - Line 2: a becomes [3, 8, 5, 8].
# - Line 3: a becomes [3, 5, 8].
# - Line 5 prints '[3, 5, 8]'.
#
# **Watch out.** Using the length from before the deletion.

# %%
a = [3, 8, 5]
a.append(a[0] + a[-1])
del a[1]
a[0] = len(a)
print(a)

# **Marking**
# - Full marks for the exact output, including line breaks.
# - When marking by hand, allow half the marks if one line or one value is wrong and the working is correct.
#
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
#
# **Expected output**
#
# ```text
# {'b': 3, 'a': 2, 'c': 1}
# b
# ```
#
# **Why.** Keys keep the order in which they first appear: b, a, c. The key with the largest count is b.
#
# **Step by step**
# - Line 1: votes becomes ['b', 'a', 'b', 'c', 'a', 'b'].
# - Line 2: count becomes {}.
# - Line 3: v becomes 'b'.
# - Line 4: count becomes {'b': 1}.
# - Line 3: v becomes 'a'.
# - Line 4: count becomes {'b': 1, 'a': 1}.
# - Line 3: v becomes 'b'.
# - Line 4: count becomes {'b': 2, 'a': 1}.
# - Line 3: v becomes 'c'.
# - Line 4: count becomes {'b': 2, 'a': 1, 'c': 1}.
# - Line 3: v becomes 'a'.
# - Line 4: count becomes {'b': 2, 'a': 2, 'c': 1}.
# - The same pattern continues for 3 more steps.
# - Line 6 prints 'b'.
#
# **Watch out.** Sorting the keys alphabetically.

# %%
votes = ['b', 'a', 'b', 'c', 'a', 'b']
count = {}
for v in votes:
    count[v] = count.get(v, 0) + 1
print(count)
print(max(count, key=count.get))

# **Marking**
# - Full marks for the exact output, including line breaks.
# - When marking by hand, allow half the marks if one line or one value is wrong and the working is correct.
#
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
#
# **Expected output**
#
# ```text
# [1, 0] [9]
# ```
#
# **Why.** append changes the caller's list. The next line binds the local name to a new list, which does not affect a.
#
# **Step by step**
# - Line 5: a becomes [1].
# - Call grow() with items = [1].
# - Line 2: items becomes [1, 0].
# - Line 3: items becomes [9].
# - grow() returns [9].
# - Line 7 prints '[1, 0] [9]'.
#
# **Watch out.** Thinking that the assignment replaces the caller's list.

# %%
def grow(items):
    items.append(0)
    items = [9]
    return items
a = [1]
b = grow(a)
print(a, b)

# **Marking**
# - Full marks for the exact output, including line breaks.
# - When marking by hand, allow half the marks if one line or one value is wrong and the working is correct.
#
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
#
# **Expected output**
#
# ```text
# 10 2
# ```
#
# **Why.** inner finds x in the enclosing function, where it is 5. The argument is 5 too. The global x is unchanged.
#
# **Step by step**
# - Line 1: x becomes 2.
# - Call outer().
# - Line 4: x becomes 5.
# - Call inner() with y = 5, x = 5.
# - inner() returns 10.
# - outer() returns 10.
#
# **Watch out.** Using the global x inside inner.

# %%
x = 2

def outer():
    x = 5

    def inner(y):
        return x + y
    return inner(x)
print(outer(), x)

# **Marking**
# - Full marks for the exact output, including line breaks.
# - When marking by hand, allow half the marks if one line or one value is wrong and the working is correct.
#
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
#
# **Expected output**
#
# ```text
# 10 ['x', 'y']
# ```
#
# **Why.** Each pair is unpacked, then the letter becomes the key. The values 10 and 20 are unpacked in insertion order.
#
# **Step by step**
# - Line 1: pairs becomes [(1, 'x'), (2, 'y')].
# - Line 2: out becomes {}.
# - Line 3: n becomes 1.
# - Line 3: s becomes 'x'.
# - Line 4: out becomes {'x': 10}.
# - Line 3: n becomes 2.
# - Line 3: s becomes 'y'.
# - Line 4: out becomes {'x': 10, 'y': 20}.
# - Line 5: a becomes 10.
# - Line 5: b becomes 20.
# - Line 6 prints "10 ['x', 'y']".
#
# **Watch out.** Using the numbers as keys.

# %%
pairs = [(1, 'x'), (2, 'y')]
out = {}
for n, s in pairs:
    out[s] = n * 10
a, b = out.values()
print(b - a, list(out))

# **Marking**
# - Full marks for the exact output, including line breaks.
# - When marking by hand, allow half the marks if one line or one value is wrong and the working is correct.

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
    out = {}
    for w in words:
        if w:
            out.setdefault(len(w), []).append(w)
    return out

# **Why it works.** setdefault creates a list the first time a length appears and returns the existing list after that.
#
# **Steps for the first case**
# - Check the first case: by_length(['tea', 'milk', 'jam']).
# - Call by_length() with words = ['tea', 'milk', 'jam'].
# - Line 2: out becomes {}.
# - Line 3: w becomes 'tea'.
# - Line 4: the condition is True.
# - Line 5: out becomes {3: ['tea']}.
# - Line 3: w becomes 'milk'.
# - Line 4: the condition is True.
# - Line 5: out becomes {3: ['tea'], 4: ['milk']}.
# - Line 3: w becomes 'jam'.
# - The same pattern continues for 2 more steps.
# - by_length() returns {3: ['tea', 'jam'], 4: ['milk']}.
#
# **Watch out.** Assigning a new list each time, which keeps only the last word.

# %%
assert by_length(['tea', 'milk', 'jam']) == {3: ['tea', 'jam'], 4: ['milk']}
assert by_length([]) == {}
assert by_length(['', 'a']) == {1: ['a']}
assert by_length(['go', 'go']) == {2: ['go', 'go']}
print('All 4 tests passed')

# **Marking**
# - Marks are shared equally between the test cases.
# - When marking by hand, allow up to a third for a correct plan that does not run.
# - Deduct one mark for printing the result instead of returning it.
#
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
    a, b = (set(first), set(second))
    return (sorted(a & b), sorted(a - b), sorted(b - a))

# **Why it works.** Sets answer each question with one operator. Sorting turns the results into ordered lists.
#
# **Steps for the first case**
# - Check the first case: compare(['Omar', 'Lina'], ['Lina', 'Maya']).
# - Call compare() with first = ['Omar', 'Lina'], second = ['Lina', 'Maya'].
# - Line 2: a becomes {'Lina', 'Omar'}.
# - Line 2: b becomes {'Lina', 'Maya'}.
# - compare() returns (['Lina'], ['Omar'], ['Maya']).
#
# **Watch out.** Returning sets, whose order is not guaranteed.

# %%
assert compare(['Omar', 'Lina'], ['Lina', 'Maya']) == (['Lina'], ['Omar'], ['Maya'])
assert compare([], ['A']) == ([], [], ['A'])
assert compare(['B', 'A'], ['A', 'B']) == (['A', 'B'], [], [])
assert compare([], []) == ([], [], [])
print('All 4 tests passed')

# **Marking**
# - Marks are shared equally between the test cases.
# - When marking by hand, allow up to a third for a correct plan that does not run.
# - Deduct one mark for printing the result instead of returning it.
#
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
    out = []
    for start, end in sorted(slots):
        if out and start <= out[-1][1]:
            out[-1][1] = max(out[-1][1], end)
        else:
            out.append([start, end])
    return out

# **Why it works.** After sorting, a slot can only overlap the last merged one. max handles a slot that lies completely inside another.
#
# **Steps for the first case**
# - Check the first case: merge_slots([[9, 11], [10, 12]]).
# - Call merge_slots() with slots = [[9, 11], [10, 12]].
# - Line 2: out becomes [].
# - Line 3: start becomes 9.
# - Line 3: end becomes 11.
# - Line 4: the condition is False.
# - Line 7: out becomes [[9, 11]].
# - Line 3: start becomes 10.
# - Line 3: end becomes 12.
# - Line 4: the condition is True.
# - Line 5: out becomes [[9, 12]].
# - merge_slots() returns [[9, 12]].
#
# **Watch out.** Setting the end to the new end, which shortens [1, 5] to [1, 3].

# %%
assert merge_slots([[9, 11], [10, 12]]) == [[9, 12]]
assert merge_slots([[13, 14], [9, 10]]) == [[9, 10], [13, 14]]
assert merge_slots([[1, 5], [2, 3]]) == [[1, 5]]
assert merge_slots([[1, 2], [2, 3]]) == [[1, 3]]
assert merge_slots([]) == []
print('All 5 tests passed')

# **Marking**
# - Marks are shared equally between the test cases.
# - When marking by hand, allow up to a third for a correct plan that does not run.
# - Deduct one mark for printing the result instead of returning it.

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
    if percent < 0 or percent > 100:
        return None
    return round(price * (100 - percent) / 100, 2)

# **Why it works.** Validate the percentage, including both boundaries, and then scale the price.
#
# **Steps for the first case**
# - Check the first case: sale(200).
# - Call sale() with price = 200, percent = 10.
# - Line 2: the condition is False.
# - sale() returns 180.0.
#
# **Watch out.** Rejecting 0 or 100, which are valid.

# %%
assert sale(200) == 180.0
assert sale(80, 25) == 60.0
assert sale(50, 0) == 50.0
assert sale(50, 100) == 0.0
assert sale(50, -1) == None
assert sale(50, 101) == None
print('All 6 tests passed')

# **Marking**
# - Marks are shared equally between the test cases.
# - When marking by hand, allow up to a third for a correct plan that does not run.
# - Deduct one mark for printing the result instead of returning it.
#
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
    best = ''
    for word in text.split():
        if len(word) > len(best):
            best = word
    return best

# **Why it works.** The strict comparison keeps the earlier word when lengths are equal. Starting with an empty string covers the empty input.
#
# **Steps for the first case**
# - Check the first case: longest('the quick brown fox').
# - Call longest() with text = 'the quick brown fox'.
# - Line 2: best becomes ''.
# - Line 3: word becomes 'the'.
# - Line 4: the condition is True.
# - Line 5: best becomes 'the'.
# - Line 3: word becomes 'quick'.
# - Line 4: the condition is True.
# - Line 5: best becomes 'quick'.
# - Line 3: word becomes 'brown'.
# - The same pattern continues for 3 more steps.
# - longest() returns 'quick'.
#
# **Watch out.** Using >=, which returns the last of the longest words.

# %%
assert longest('the quick brown fox') == 'quick'
assert longest('') == ''
assert longest('  ') == ''
assert longest('aa bb') == 'aa'
print('All 4 tests passed')

# **Marking**
# - Marks are shared equally between the test cases.
# - When marking by hand, allow up to a third for a correct plan that does not run.
# - Deduct one mark for printing the result instead of returning it.
#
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

    def clean(s):
        return sorted(s.lower().replace(' ', ''))
    return clean(a) == clean(b)

# **Why it works.** Sorting puts equal collections of letters into the same order, so one comparison is enough.
#
# **Steps for the first case**
# - Check the first case: anagram('Dormitory', 'dirty room').
# - Call anagram() with a = 'Dormitory', b = 'dirty room'.
# - Call clean() with s = 'Dormitory'.
# - clean() returns ['d', 'i', 'm', 'o', 'o', 'r', 'r', 't', 'y'].
# - Call clean() with s = 'dirty room'.
# - clean() returns ['d', 'i', 'm', 'o', 'o', 'r', 'r', 't', 'y'].
# - anagram() returns True.
#
# **Watch out.** Comparing sets, which ignores how often each letter occurs.

# %%
assert anagram('Dormitory', 'dirty room') == True
assert anagram('abc', 'abd') == False
assert anagram('aab', 'abb') == False
assert anagram('', '') == True
print('All 4 tests passed')

# **Marking**
# - Marks are shared equally between the test cases.
# - When marking by hand, allow up to a third for a correct plan that does not run.
# - Deduct one mark for printing the result instead of returning it.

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
    if n < 1:
        return 0
    return n * n + squares(n - 1)

# **Why it works.** The base case covers 0 and negative numbers. Each call adds one square and moves down by 1.
#
# **Steps for the first case**
# - Check the first case: squares(3).
# - Call squares() with n = 3.
# - Line 2: the condition is False.
# - Call squares() with n = 2.
# - Line 2: the condition is False.
# - Call squares() with n = 1.
# - Line 2: the condition is False.
# - Call squares() with n = 0.
# - Line 2: the condition is True.
# - squares() returns 0.
# - The same pattern continues for 2 more steps.
# - squares() returns 14.
#
# **Watch out.** Testing n == 0 only, so that a negative n never stops.

# %%
assert squares(3) == 14
assert squares(1) == 1
assert squares(0) == 0
assert squares(-4) == 0
assert squares(10) == 385
print('All 5 tests passed')

# **Marking**
# - Marks are shared equally between the test cases.
# - When marking by hand, allow up to a third for a correct plan that does not run.
# - Deduct one mark for printing the result instead of returning it.
#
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
    total = 0
    for item in items:
        if isinstance(item, list):
            total += count_in(item, value)
        elif item == value:
            total += 1
    return total

# **Why it works.** A list is passed to the same function, and its count is added. Any other item is compared directly.
#
# **Steps for the first case**
# - Check the first case: count_in([1, [2, 1], [[1]]], 1).
# - Call count_in() with items = [1, [2, 1], [[1]]], value = 1.
# - Line 2: total becomes 0.
# - Line 3: item becomes 1.
# - Line 4: the condition is False.
# - Line 6: the condition is True.
# - Line 7: total becomes 1.
# - Line 3: item becomes [2, 1].
# - Line 4: the condition is True.
# - Call count_in() with items = [2, 1], value = 1.
# - The same pattern continues for 22 more steps.
# - count_in() returns 3.
#
# **Watch out.** Calling the function without adding its result to the total.

# %%
assert count_in([1, [2, 1], [[1]]], 1) == 3
assert count_in([], 5) == 0
assert count_in([[], [3]], 3) == 1
assert count_in([1, 2], 9) == 0
print('All 4 tests passed')

# **Marking**
# - Marks are shared equally between the test cases.
# - When marking by hand, allow up to a third for a correct plan that does not run.
# - Deduct one mark for printing the result instead of returning it.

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
#
# **Line 2.** The program prints '[1, 2, 3] [1, 2, 3]' and no error appears.
#
# **Why.** Both names referred to one list. A copy gives sort its own list to change.
#
# **Step by step**
# - The program prints '[1, 2, 3] [1, 2, 3]' and no error appears.
# - The cause is on line 2: 'ordered = original'.
# - Change it to 'ordered = original.copy()'.
# - Run the corrected program and compare it with the expected output '[3, 1, 2] [1, 2, 3]'.
#
# **Watch out.** Copying after sorting.

# %%
original = [3, 1, 2]
ordered = original.copy()
ordered.sort()
print(original, ordered)

# **Marking**
# - Half the marks for removing the cause of the fault.
# - Half the marks for a program that prints exactly the expected output.
# - Award no marks for printing the answer as a fixed value.
#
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
#
# **Line 4.** Python reports TypeError: unsupported operand type(s) for +=: 'int' and 'str'
#
# **Why.** A loop over a dictionary gives its keys. Use the key to look up the number.
#
# **Step by step**
# - Python reports TypeError: unsupported operand type(s) for +=: 'int' and 'str'
# - The cause is on line 4: 'total += item'.
# - Change it to 'total += stock[item]'.
# - Run the corrected program and compare it with the expected output '7'.
#
# **Watch out.** Converting the key with int.

# %%
stock = {"pen": 3, "ink": 4}
total = 0
for item in stock:
    total += stock[item]
print(total)

# **Marking**
# - Half the marks for removing the cause of the fault.
# - Half the marks for a program that prints exactly the expected output.
# - Award no marks for printing the answer as a fixed value.
#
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
#
# **Line 6.** The program prints '4' and no error appears.
#
# **Why.** The return was indented as part of the loop body, so the function ended after the first price. Aligned with the loop, it runs once every price has been checked.
#
# **Step by step**
# - The program prints '4' and no error appears.
# - The cause is on line 6: 'return top'.
# - Change it to 'return top'.
# - Run the corrected program and compare it with the expected output '9'.
#
# **Watch out.** Moving the return too far left, which places it outside the function and is a SyntaxError.

# %%
def highest(prices):
    top = prices[0]
    for p in prices:
        if p > top:
            top = p
    return top
print(highest([4, 9, 6]))

# **Marking**
# - Half the marks for removing the cause of the fault.
# - Half the marks for a program that prints exactly the expected output.
# - Award no marks for printing the answer as a fixed value.
#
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
#
# **Line 3.** The program prints 'A4 sits in Mona' and no error appears.
#
# **Why.** Arguments given by position follow the order of the definition. Naming them makes the order irrelevant.
#
# **Step by step**
# - The program prints 'A4 sits in Mona' and no error appears.
# - The cause is on line 3: 'print(ticket("A4", "Mona"))'.
# - Change it to 'print(ticket(seat="A4", name="Mona"))'.
# - Run the corrected program and compare it with the expected output 'Mona sits in A4'.
#
# **Watch out.** Changing the message in the function, which breaks the other calls.

# %%
def ticket(name, seat):
    return f"{name} sits in {seat}"
print(ticket(seat="A4", name="Mona"))

# **Marking**
# - Half the marks for removing the cause of the fault.
# - Half the marks for a program that prints exactly the expected output.
# - Award no marks for printing the answer as a fixed value.
#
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
#
# **Line 2.** Python reports TypeError: 'tuple' object does not support item assignment
#
# **Why.** A tuple cannot be changed. Build a new tuple and bind the name to it.
#
# **Step by step**
# - Python reports TypeError: 'tuple' object does not support item assignment
# - The cause is on line 2: 'record[1] = 4'.
# - Change it to 'record = (record[0], 4)'.
# - Run the corrected program and compare it with the expected output "('pen', 4)".
#
# **Watch out.** Converting to a list and forgetting to convert back.

# %%
record = ("pen", 3)
record = (record[0], 4)
print(record)

# **Marking**
# - Half the marks for removing the cause of the fault.
# - Half the marks for a program that prints exactly the expected output.
# - Award no marks for printing the answer as a fixed value.

# ## Self-assessment
# - Which task took the longest, and which rule would have helped?
# - Repeat every task you could not finish without looking at the solution, on a different day.
# - Move on when you can solve four out of five tasks unaided.

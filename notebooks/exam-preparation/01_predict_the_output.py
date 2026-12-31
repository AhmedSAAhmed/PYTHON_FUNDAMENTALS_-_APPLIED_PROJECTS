# # Predict the output
# **Ahmed Salama | Python Fundamentals & Applied Projects**
#
# Student notebook. Save a copy in Drive before you start.
#
# Files created here are temporary. Download anything you want to keep. Use invented data only.

# ## Learning objectives
# - Work without running code until your answer is written.
# - Compare every step with the explanation.
# - Record the topics you need to revise.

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

# ### P01. Binding order
# Foundational / 2 marks / about 3 minutes / Arithmetic and logical operators
#
# Write exactly what this program prints.
#
# ```python
# print(17 - 2 ** 3 * 2)
# ```

# %%
# Write your prediction as comments first.
# Then paste the program below and compare.


# ### P02. Negative floor
# Foundational / 2 marks / about 3 minutes / Integers and floats
#
# Write exactly what this program prints.
#
# ```python
# print(-13 // 5, -13 % 5)
# ```

# %%
# Write your prediction as comments first.
# Then paste the program below and compare.


# ### P03. Short circuit
# Intermediate / 3 marks / about 4 minutes / Booleans
#
# Write exactly what this program prints.
#
# ```python
# n = 0
# print(n != 0 and 9 / n > 1)
# ```

# %%
# Write your prediction as comments first.
# Then paste the program below and compare.


# ### P04. Two ends
# Intermediate / 3 marks / about 4 minutes / Strings and string manipulation
#
# Write exactly what this program prints.
#
# ```python
# word = 'cobalt'
# print(word[-2] + word[0])
# ```

# %%
# Write your prediction as comments first.
# Then paste the program below and compare.


# ### P05. Reverse stride
# Foundational / 2 marks / about 3 minutes / Indexing and slicing
#
# Write exactly what this program prints.
#
# ```python
# print('windmill'[6:0:-2])
# ```

# %%
# Write your prediction as comments first.
# Then paste the program below and compare.


# ### P06. Nested admission
# Intermediate / 3 marks / about 4 minutes / If, elif and else statements
#
# Write exactly what this program prints.
#
# ```python
# age = 18
# if age >= 16:
#     if age > 18:
#         print('adult')
#     else:
#         print('junior')
# ```

# %%
# Write your prediction as comments first.
# Then paste the program below and compare.


# ### P07. Accumulated fare
# Intermediate / 3 marks / about 4 minutes / For loops
#
# Write exactly what this program prints.
#
# ```python
# s = 1
# for fare in [2, 3, 4]:
#     s = s * fare - 1
# print(s)
# ```

# %%
# Write your prediction as comments first.
# Then paste the program below and compare.


# ### P08. Halving counter
# Foundational / 2 marks / about 3 minutes / While loops
#
# Write exactly what this program prints.
#
# ```python
# n = 19
# while n > 2:
#     n //= 2
#     print(n)
# ```

# %%
# Write your prediction as comments first.
# Then paste the program below and compare.


# ### P09. Triangle count
# Intermediate / 3 marks / about 4 minutes / Nested loops
#
# Write exactly what this program prints.
#
# ```python
# k = 0
# for r in range(4):
#     for c in range(r):
#         k += 1
# print(k)
# ```

# %%
# Write your prediction as comments first.
# Then paste the program below and compare.


# ### P10. First marker
# Intermediate / 3 marks / about 4 minutes / Break and continue
#
# Write exactly what this program prints.
#
# ```python
# for s in 'a.b!c':
#     if s == '.':
#         continue
#     if s == '!':
#         break
#     print(s)
# ```

# %%
# Write your prediction as comments first.
# Then paste the program below and compare.


# ### P11. In-place insert
# Intermediate / 3 marks / about 4 minutes / Lists
#
# Write exactly what this program prints.
#
# ```python
# a = [8, 9]
# a.insert(1, a.pop())
# print(a)
# ```

# %%
# Write your prediction as comments first.
# Then paste the program below and compare.


# ### P12. Overwrite a key
# Intermediate / 3 marks / about 4 minutes / Dictionaries
#
# Write exactly what this program prints.
#
# ```python
# d = {'x': 2}
# d.update(x=5, y=1)
# print(len(d), d['x'])
# ```

# %%
# Write your prediction as comments first.
# Then paste the program below and compare.


# ### P13. Starred unpacking
# Intermediate / 3 marks / about 4 minutes / Tuples
#
# Write exactly what this program prints.
#
# ```python
# first, *mid, last = (4, 6, 8, 9)
# print(mid, first + last)
# ```

# %%
# Write your prediction as comments first.
# Then paste the program below and compare.


# ### P14. Falling through
# Foundational / 2 marks / about 3 minutes / Return values
#
# Write exactly what this program prints.
#
# ```python
# def show(v):
#     if v:
#         return 3
# print(show(0))
# ```

# %%
# Write your prediction as comments first.
# Then paste the program below and compare.


# ### P15. Two bindings
# Intermediate / 3 marks / about 4 minutes / Local and global scope
#
# Write exactly what this program prints.
#
# ```python
# rate = 4
#
# def price(rate):
#     rate += 1
#     return rate
# print(price(rate), rate)
# ```

# %%
# Write your prediction as comments first.
# Then paste the program below and compare.


# ### P16. Digit sum
# Challenging / 4 marks / about 6 minutes / Recursion
#
# Write exactly what this program prints.
#
# ```python
# def digits(n):
#     if n < 10:
#         return n
#     return n % 10 + digits(n // 10)
# print(digits(302))
# ```

# %%
# Write your prediction as comments first.
# Then paste the program below and compare.


# ### P17. Shared label
# Challenging / 4 marks / about 6 minutes / Attributes and methods
#
# Write exactly what this program prints.
#
# ```python
# class Box:
#     unit = 'kg'
# a, b = (Box(), Box())
# a.unit = 'g'
# Box.unit = 't'
# print(a.unit, b.unit)
# ```

# %%
# Write your prediction as comments first.
# Then paste the program below and compare.


# ### P18. Recovered parse
# Intermediate / 3 marks / about 4 minutes / Try and except
#
# Write exactly what this program prints.
#
# ```python
# try:
#     print(int('8.0'))
# except ValueError:
#     print('retry')
# finally:
#     print('closed')
# ```

# %%
# Write your prediction as comments first.
# Then paste the program below and compare.


# ### P19. Simultaneous change
# Intermediate / 3 marks / about 4 minutes / Variables and assignment
#
# Write exactly what this program prints.
#
# ```python
# a, b = (2, 9)
# a, b = (b - a, a + b)
# print(a, b)
# ```

# %%
# Write your prediction as comments first.
# Then paste the program below and compare.


# ### P20. Spacing control
# Foundational / 2 marks / about 3 minutes / Input and output
#
# Write exactly what this program prints.
#
# ```python
# print('A', 'B', sep=':', end='!')
# print(3)
# ```

# %%
# Write your prediction as comments first.
# Then paste the program below and compare.


# ### P21. Truncate then add
# Foundational / 2 marks / about 3 minutes / Type conversion
#
# Write exactly what this program prints.
#
# ```python
# print(int(-2.9) + int('03'))
# ```

# %%
# Write your prediction as comments first.
# Then paste the program below and compare.


# ### P22. Descending stop
# Foundational / 2 marks / about 3 minutes / Range
#
# Write exactly what this program prints.
#
# ```python
# print(list(range(9, 1, -3)))
# ```

# %%
# Write your prediction as comments first.
# Then paste the program below and compare.


# ### P23. Set membership
# Intermediate / 3 marks / about 4 minutes / Sets
#
# Write exactly what this program prints.
#
# ```python
# a = {2, 3, 5}
# print(len(a ^ {3, 7}), 3 in a)
# ```

# %%
# Write your prediction as comments first.
# Then paste the program below and compare.


# ### P24. Filtered pairs
# Intermediate / 3 marks / about 4 minutes / List comprehensions
#
# Write exactly what this program prints.
#
# ```python
# print([(i, j) for i in range(3) for j in range(i) if j == 0])
# ```

# %%
# Write your prediction as comments first.
# Then paste the program below and compare.


# ### P25. Shared row
# Intermediate / 3 marks / about 4 minutes / Mutability and immutability
#
# Write exactly what this program prints.
#
# ```python
# rows = [[0]] * 3
# rows[1][0] = 4
# print(rows)
# ```

# %%
# Write your prediction as comments first.
# Then paste the program below and compare.


# ### P26. Keyword override
# Intermediate / 3 marks / about 4 minutes / Parameters and arguments
#
# Write exactly what this program prints.
#
# ```python
# def quote(q, fee=4):
#     return q * 2 + fee
# print(quote(fee=0, q=6))
# ```

# %%
# Write your prediction as comments first.
# Then paste the program below and compare.


# ### P27. A function as data
# Intermediate / 3 marks / about 4 minutes / Defining and calling functions
#
# Write exactly what this program prints.
#
# ```python
# def inc(n):
#     return n + 1
# f = inc
# print(f(f(3)))
# ```

# %%
# Write your prediction as comments first.
# Then paste the program below and compare.


# ### P28. Closure state
# Challenging / 4 marks / about 6 minutes / Local and global scope
#
# Write exactly what this program prints.
#
# ```python
# def counter():
#     n = 0
#
#     def tick():
#         nonlocal n
#         n += 2
#         return n
#     return tick
# f = counter()
# print(f(), f())
# ```

# %%
# Write your prediction as comments first.
# Then paste the program below and compare.


# ### P29. Return order
# Intermediate / 3 marks / about 4 minutes / Recursion
#
# Write exactly what this program prints.
#
# ```python
# def unwind(k):
#     if k:
#         unwind(k - 1)
#         print(k)
# unwind(3)
# ```

# %%
# Write your prediction as comments first.
# Then paste the program below and compare.


# ### P30. Cursor position
# Intermediate / 3 marks / about 4 minutes / Reading and writing files
#
# Write exactly what this program prints.
#
# ```python
# from io import StringIO
# f = StringIO('abcde')
# print(f.read(2), f.read(2), f.tell())
# ```

# %%
# Write your prediction as comments first.
# Then paste the program below and compare.


# ### P31. Subclass matching
# Intermediate / 3 marks / about 4 minutes / Exceptions
#
# Write exactly what this program prints.
#
# ```python
# try:
#     print({}['a'])
# except LookupError:
#     print('lookup')
# except KeyError:
#     print('key')
# ```

# %%
# Write your prediction as comments first.
# Then paste the program below and compare.


# ### P32. Check failure
# Foundational / 2 marks / about 3 minutes / Testing and assertions
#
# Write exactly what this program prints.
#
# ```python
# try:
#     assert 3 % 2 == 0, 'odd'
# except AssertionError as e:
#     print(e)
# ```

# %%
# Write your prediction as comments first.
# Then paste the program below and compare.


# ### P33. Object identity
# Intermediate / 3 marks / about 4 minutes / Classes and objects
#
# Write exactly what this program prints.
#
# ```python
# class Row:
#     pass
# a = Row()
# b = a
# c = Row()
# print(a is b, a is c)
# ```

# %%
# Write your prediction as comments first.
# Then paste the program below and compare.


# ### P34. Initializer count
# Challenging / 4 marks / about 6 minutes / Constructors
#
# Write exactly what this program prints.
#
# ```python
# class Ticket:
#     issued = 0
#
#     def __init__(self):
#         Ticket.issued += 1
#         self.n = Ticket.issued
# a, b = (Ticket(), Ticket())
# print(b.n, a.n)
# ```

# %%
# Write your prediction as comments first.
# Then paste the program below and compare.


# ### P35. Method chaining
# Challenging / 4 marks / about 6 minutes / Self
#
# Write exactly what this program prints.
#
# ```python
# class Meter:
#
#     def add(self, v):
#         self.n += v
#         return self
# m = Meter()
# m.n = 1
# print(m.add(2).add(4).n)
# ```

# %%
# Write your prediction as comments first.
# Then paste the program below and compare.


# ### P36. Loop else
# Intermediate / 3 marks / about 4 minutes / Break and continue
#
# Write exactly what this program prints.
#
# ```python
# for n in [1, 3, 5]:
#     if n % 2 == 0:
#         break
# else:
#     print('none')
# ```

# %%
# Write your prediction as comments first.
# Then paste the program below and compare.


# ### P37. Tuple contents
# Intermediate / 3 marks / about 4 minutes / Mutability and immutability
#
# Write exactly what this program prints.
#
# ```python
# a = ([1], 2)
# a[0].extend([4])
# print(a)
# ```

# %%
# Write your prediction as comments first.
# Then paste the program below and compare.


# ### P38. Slice assignment
# Intermediate / 3 marks / about 4 minutes / Indexing and slicing
#
# Write exactly what this program prints.
#
# ```python
# v = list('abcd')
# v[1:3] = ['z']
# print(''.join(v))
# ```

# %%
# Write your prediction as comments first.
# Then paste the program below and compare.


# ### P39. Nested cleanup
# Intermediate / 3 marks / about 4 minutes / Try and except
#
# Write exactly what this program prints.
#
# ```python
# def result():
#     try:
#         return 'ready'
#     finally:
#         print('cleanup')
# print(result())
# ```

# %%
# Write your prediction as comments first.
# Then paste the program below and compare.


# ### P40. Sentinel sum
# Intermediate / 3 marks / about 4 minutes / While loops
#
# Write exactly what this program prints.
#
# ```python
# q = [0, 4, 2]
# s = 0
# while q and q[-1]:
#     s += q.pop()
# print(s, q)
# ```

# %%
# Write your prediction as comments first.
# Then paste the program below and compare.


# ## Self-assessment
# - Which task took the longest, and which rule would have helped?
# - Repeat every task you could not finish without looking at the solution, on a different day.
# - Move on when you can solve four out of five tasks unaided.

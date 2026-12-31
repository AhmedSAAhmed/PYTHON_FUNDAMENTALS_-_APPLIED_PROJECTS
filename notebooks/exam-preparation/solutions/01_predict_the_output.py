# # Predict the output
# **Ahmed Salama | Python Fundamentals & Applied Projects**
#
# Solution notebook. Try the student notebook first.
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
#
# **Expected output**
#
# ```text
# 1
# ```
#
# **Why.** Exponentiation produces eight. Multiplication doubles it before subtraction.
#
# **Step by step**
# - Line 1 prints '1'.
#
# **Watch out.** Working from left to right and subtracting before the power and the multiplication.

# %%
print(17 - 2 ** 3 * 2)

# ### P02. Negative floor
# Foundational / 2 marks / about 3 minutes / Integers and floats
#
# Write exactly what this program prints.
#
# ```python
# print(-13 // 5, -13 % 5)
# ```
#
# **Expected output**
#
# ```text
# -3 2
# ```
#
# **Why.** Floor division rounds toward negative infinity. The remainder restores the identity quotient times five plus remainder equals minus thirteen.
#
# **Step by step**
# - Line 1 prints '-3 2'.
#
# **Watch out.** Rounding -2.6 towards zero to get -2. Floor division always goes down.

# %%
print(-13 // 5, -13 % 5)

# ### P03. Short circuit
# Intermediate / 3 marks / about 4 minutes / Booleans
#
# Write exactly what this program prints.
#
# ```python
# n = 0
# print(n != 0 and 9 / n > 1)
# ```
#
# **Expected output**
#
# ```text
# False
# ```
#
# **Why.** A false first operand stops and before division. No exception occurs.
#
# **Step by step**
# - Line 1: n becomes 0.
# - Line 2 prints 'False'.
#
# **Watch out.** Expecting a ZeroDivisionError. The right side of and is never evaluated.

# %%
n = 0
print(n != 0 and 9 / n > 1)

# ### P04. Two ends
# Intermediate / 3 marks / about 4 minutes / Strings and string manipulation
#
# Write exactly what this program prints.
#
# ```python
# word = 'cobalt'
# print(word[-2] + word[0])
# ```
#
# **Expected output**
#
# ```text
# lc
# ```
#
# **Why.** The penultimate letter comes before the first in the concatenation.
#
# **Step by step**
# - Line 1: word becomes 'cobalt'.
# - Line 2 prints 'lc'.
#
# **Watch out.** Counting word[-2] as the third letter from the end. Position -1 is the last letter.

# %%
word = 'cobalt'
print(word[-2] + word[0])

# ### P05. Reverse stride
# Foundational / 2 marks / about 3 minutes / Indexing and slicing
#
# Write exactly what this program prints.
#
# ```python
# print('windmill'[6:0:-2])
# ```
#
# **Expected output**
#
# ```text
# lmn
# ```
#
# **Why.** Visit indices six, four and two. Index zero is excluded.
#
# **Step by step**
# - Line 1 prints 'lmn'.
#
# **Watch out.** Including index 0. The stop position of a slice is always left out.

# %%
print('windmill'[6:0:-2])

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
#
# **Expected output**
#
# ```text
# junior
# ```
#
# **Why.** The outer branch includes eighteen. The strict inner comparison excludes it.
#
# **Step by step**
# - Line 1: age becomes 18.
# - Line 2: the condition is True.
# - Line 3: the condition is False.
# - Line 6 prints 'junior'.
#
# **Watch out.** Choosing adult because 18 satisfies the outer test. The inner test is strict.

# %%
age = 18
if age >= 16:
    if age > 18:
        print('adult')
    else:
        print('junior')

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
#
# **Expected output**
#
# ```text
# 7
# ```
#
# **Why.** Subtract one after each multiplication. Each pass consumes the preceding result.
#
# **Step by step**
# - Line 1: s becomes 1.
# - Line 2: fare becomes 2.
# - Line 2: fare becomes 3.
# - Line 3: s becomes 2.
# - Line 2: fare becomes 4.
# - Line 3: s becomes 7.
# - Line 4 prints '7'.
#
# **Watch out.** Adding up the fares. Each pass reuses the previous value of s.

# %%
s = 1
for fare in [2, 3, 4]:
    s = s * fare - 1
print(s)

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
#
# **Expected output**
#
# ```text
# 9
# 4
# 2
# ```
#
# **Why.** The print follows the update. The last printed value fails the next guard.
#
# **Step by step**
# - Line 1: n becomes 19.
# - Line 2: the condition is True.
# - Line 3: n becomes 9.
# - Line 4 prints '9'.
# - Line 2: the condition is True.
# - Line 3: n becomes 4.
# - Line 4 prints '4'.
# - Line 2: the condition is True.
# - Line 3: n becomes 2.
# - Line 4 prints '2'.
# - Line 2: the condition is False.
#
# **Watch out.** Printing the starting value 19. The division happens before the print.

# %%
n = 19
while n > 2:
    n //= 2
    print(n)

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
#
# **Expected output**
#
# ```text
# 6
# ```
#
# **Why.** The inner range lengths are zero through three. Add those lengths.
#
# **Step by step**
# - Line 1: k becomes 0.
# - Line 2: r becomes 0.
# - Line 2: r becomes 1.
# - Line 3: c becomes 0.
# - Line 4: k becomes 1.
# - Line 2: r becomes 2.
# - Line 4: k becomes 2.
# - Line 3: c becomes 1.
# - Line 4: k becomes 3.
# - Line 2: r becomes 3.
# - Line 3: c becomes 0.
# - Line 4: k becomes 4.
# - The same pattern continues for 4 more steps.
# - Line 5 prints '6'.
#
# **Watch out.** Multiplying 4 by 4. The inner range grows with r and is empty at first.

# %%
k = 0
for r in range(4):
    for c in range(r):
        k += 1
print(k)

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
#
# **Expected output**
#
# ```text
# a
# b
# ```
#
# **Why.** The dot skips one print. The exclamation point prevents the last letter being visited.
#
# **Step by step**
# - Line 1: s becomes 'a'.
# - Line 2: the condition is False.
# - Line 4: the condition is False.
# - Line 6 prints 'a'.
# - Line 1: s becomes '.'.
# - Line 2: the condition is True.
# - Line 1: s becomes 'b'.
# - Line 2: the condition is False.
# - Line 4: the condition is False.
# - Line 6 prints 'b'.
# - Line 1: s becomes '!'.
# - Line 2: the condition is False.
# - Line 4: the condition is True.
#
# **Watch out.** Printing the dot. continue leaves the pass before print is reached.

# %%
for s in 'a.b!c':
    if s == '.':
        continue
    if s == '!':
        break
    print(s)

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
#
# **Expected output**
#
# ```text
# [8, 9]
# ```
#
# **Why.** The pop removes the last element before inserting it at position one.
#
# **Step by step**
# - Line 1: a becomes [8, 9].
# - Line 3 prints '[8, 9]'.
#
# **Watch out.** Expecting three items. pop removes 9 before insert puts it back.

# %%
a = [8, 9]
a.insert(1, a.pop())
print(a)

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
#
# **Expected output**
#
# ```text
# 2 5
# ```
#
# **Why.** Updating x replaces its value. Only y adds a key.
#
# **Step by step**
# - Line 1: d becomes {'x': 2}.
# - Line 2: d becomes {'x': 5, 'y': 1}.
# - Line 3 prints '2 5'.
#
# **Watch out.** Counting x twice. Updating an existing key does not add an entry.

# %%
d = {'x': 2}
d.update(x=5, y=1)
print(len(d), d['x'])

# ### P13. Starred unpacking
# Intermediate / 3 marks / about 4 minutes / Tuples
#
# Write exactly what this program prints.
#
# ```python
# first, *mid, last = (4, 6, 8, 9)
# print(mid, first + last)
# ```
#
# **Expected output**
#
# ```text
# [6, 8] 13
# ```
#
# **Why.** The starred target collects the interior values into a list.
#
# **Step by step**
# - Line 1: first becomes 4.
# - Line 1: mid becomes [6, 8].
# - Line 1: last becomes 9.
# - Line 2 prints '[6, 8] 13'.
#
# **Watch out.** Writing mid as a tuple. A starred target always collects a list.

# %%
first, *mid, last = (4, 6, 8, 9)
print(mid, first + last)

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
#
# **Expected output**
#
# ```text
# None
# ```
#
# **Why.** Zero is false. Reaching the end returns None.
#
# **Step by step**
# - Call show() with v = 0.
# - Line 2: the condition is False.
# - show() returns None.
#
# **Watch out.** Answering 3. The condition is false for 0, so that return never runs.

# %%
def show(v):
    if v:
        return 3
print(show(0))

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
#
# **Expected output**
#
# ```text
# 5 4
# ```
#
# **Why.** The parameter is local and initially receives four. Rebinding it cannot change the module value.
#
# **Step by step**
# - Line 1: rate becomes 4.
# - Call price() with rate = 4.
# - Line 4: rate becomes 5.
# - price() returns 5.
#
# **Watch out.** Changing the global rate to 5. The parameter is a separate local variable.

# %%
rate = 4

def price(rate):
    rate += 1
    return rate
print(price(rate), rate)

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
#
# **Expected output**
#
# ```text
# 5
# ```
#
# **Why.** Each call peels off the last digit. Add two, zero and three on the way back.
#
# **Step by step**
# - Call digits() with n = 302.
# - Line 2: the condition is False.
# - Call digits() with n = 30.
# - Line 2: the condition is False.
# - Call digits() with n = 3.
# - Line 2: the condition is True.
# - digits() returns 3.
# - digits() returns 5.
#
# **Watch out.** Forgetting that the digit 0 also makes a call, although it adds nothing.

# %%
def digits(n):
    if n < 10:
        return n
    return n % 10 + digits(n // 10)
print(digits(302))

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
#
# **Expected output**
#
# ```text
# g t
# ```
#
# **Why.** The attribute on a hides the class field. The other instance sees the new class value.
#
# **Step by step**
# - Line 2: unit becomes 'kg'.
# - Line 3: a becomes Box().
# - Line 3: b becomes Box().
# - Line 4: a becomes Box(unit='g').
# - Line 6 prints 'g t'.
#
# **Watch out.** Giving b the unit kg. It reads the class attribute when it is printed, after the change.

# %%
class Box:
    unit = 'kg'
a, b = (Box(), Box())
a.unit = 'g'
Box.unit = 't'
print(a.unit, b.unit)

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
#
# **Expected output**
#
# ```text
# retry
# closed
# ```
#
# **Why.** Integer parsing rejects the decimal point before print runs. Cleanup follows the handler.
#
# **Step by step**
# - Line 2 raises ValueError: invalid literal for int() with base 10: '8.0'.
# - Line 4 prints 'retry'.
# - Line 6 prints 'closed'.
#
# **Watch out.** Omitting closed. finally runs after the handler as well.

# %%
try:
    print(int('8.0'))
except ValueError:
    print('retry')
finally:
    print('closed')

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
#
# **Expected output**
#
# ```text
# 7 11
# ```
#
# **Why.** Both expressions read the original pair before either name is updated.
#
# **Step by step**
# - Line 1: a becomes 2.
# - Line 1: b becomes 9.
# - Line 2: a becomes 7.
# - Line 2: b becomes 11.
# - Line 3 prints '7 11'.
#
# **Watch out.** Using the new a while working out b. The whole right side is evaluated first.

# %%
a, b = (2, 9)
a, b = (b - a, a + b)
print(a, b)

# ### P20. Spacing control
# Foundational / 2 marks / about 3 minutes / Input and output
#
# Write exactly what this program prints.
#
# ```python
# print('A', 'B', sep=':', end='!')
# print(3)
# ```
#
# **Expected output**
#
# ```text
# A:B!3
# ```
#
# **Why.** The separator joins the letters and the custom ending keeps the number on the same line.
#
# **Step by step**
# - Line 1 prints 'A:B!'.
# - Line 2 prints '3'.
#
# **Watch out.** Putting 3 on a new line. end replaced the newline with an exclamation mark.

# %%
print('A', 'B', sep=':', end='!')
print(3)

# ### P21. Truncate then add
# Foundational / 2 marks / about 3 minutes / Type conversion
#
# Write exactly what this program prints.
#
# ```python
# print(int(-2.9) + int('03'))
# ```
#
# **Expected output**
#
# ```text
# 1
# ```
#
# **Why.** Conversion truncates toward zero. The leading zero in the text does not change the base.
#
# **Step by step**
# - Line 1 prints '1'.
#
# **Watch out.** Rounding -2.9 to -3. int removes the decimal part and moves towards zero.

# %%
print(int(-2.9) + int('03'))

# ### P22. Descending stop
# Foundational / 2 marks / about 3 minutes / Range
#
# Write exactly what this program prints.
#
# ```python
# print(list(range(9, 1, -3)))
# ```
#
# **Expected output**
#
# ```text
# [9, 6, 3]
# ```
#
# **Why.** Starting at nine, subtract three while strictly above one.
#
# **Step by step**
# - Line 1 prints '[9, 6, 3]'.
#
# **Watch out.** Including 1 or stopping at 0. The stop value is excluded and the steps are of 3.

# %%
print(list(range(9, 1, -3)))

# ### P23. Set membership
# Intermediate / 3 marks / about 4 minutes / Sets
#
# Write exactly what this program prints.
#
# ```python
# a = {2, 3, 5}
# print(len(a ^ {3, 7}), 3 in a)
# ```
#
# **Expected output**
#
# ```text
# 3 True
# ```
#
# **Why.** Symmetric difference drops the shared value. The original set survives.
#
# **Step by step**
# - Line 1: a becomes {2, 3, 5}.
# - Line 2 prints '3 True'.
#
# **Watch out.** Counting 3 in the result. ^ removes members found in both sets.

# %%
a = {2, 3, 5}
print(len(a ^ {3, 7}), 3 in a)

# ### P24. Filtered pairs
# Intermediate / 3 marks / about 4 minutes / List comprehensions
#
# Write exactly what this program prints.
#
# ```python
# print([(i, j) for i in range(3) for j in range(i) if j == 0])
# ```
#
# **Expected output**
#
# ```text
# [(1, 0), (2, 0)]
# ```
#
# **Why.** Read loops from left to right. Empty ranges contribute nothing.
#
# **Step by step**
# - Line 1: i becomes 0.
# - Line 1: i becomes 1.
# - Line 1: j becomes 0.
# - Line 1: i becomes 2.
# - Line 1: j becomes 1.
#
# **Watch out.** Including (0, 0). range(0) is empty, so i = 0 gives no pairs.

# %%
print([(i, j) for i in range(3) for j in range(i) if j == 0])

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
#
# **Expected output**
#
# ```text
# [[4], [4], [4]]
# ```
#
# **Why.** Repetition copies three references to one inner list, so every row reflects the mutation.
#
# **Step by step**
# - Line 1: rows becomes [[0], [0], [0]].
# - Line 2: rows becomes [[4], [4], [4]].
# - Line 3 prints '[[4], [4], [4]]'.
#
# **Watch out.** Changing only the middle row. All three positions hold the same list.

# %%
rows = [[0]] * 3
rows[1][0] = 4
print(rows)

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
#
# **Expected output**
#
# ```text
# 12
# ```
#
# **Why.** Names route arguments to parameters regardless of order. Zero replaces the default.
#
# **Step by step**
# - Call quote() with q = 6, fee = 0.
# - quote() returns 12.
#
# **Watch out.** Reading 0 as fee missing. An explicit 0 replaces the default of 4.

# %%
def quote(q, fee=4):
    return q * 2 + fee
print(quote(fee=0, q=6))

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
#
# **Expected output**
#
# ```text
# 5
# ```
#
# **Why.** Assignment preserves the callable. Evaluate the inner call before the outer one.
#
# **Step by step**
# - Call inc() with n = 3.
# - inc() returns 4.
# - Call inc() with n = 4.
# - inc() returns 5.
#
# **Watch out.** Calling inc once. The outer call receives the result of the inner one.

# %%
def inc(n):
    return n + 1
f = inc
print(f(f(3)))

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
#
# **Expected output**
#
# ```text
# 2 4
# ```
#
# **Why.** Both calls refer to the same enclosing binding. The second starts at two.
#
# **Step by step**
# - Call counter().
# - Line 2: n becomes 0.
# - counter() returns function tick().
# - Call tick() with n = 0.
# - Line 6: n becomes 2.
# - tick() returns 2.
# - Call tick() with n = 2.
# - Line 6: n becomes 4.
# - tick() returns 4.
#
# **Watch out.** Printing 2 2. nonlocal keeps the same n between the two calls.

# %%
def counter():
    n = 0

    def tick():
        nonlocal n
        n += 2
        return n
    return tick
f = counter()
print(f(), f())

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
#
# **Expected output**
#
# ```text
# 1
# 2
# 3
# ```
#
# **Why.** Printing occurs after the smaller call returns, so the smallest positive argument prints first.
#
# **Step by step**
# - Call unwind() with k = 3.
# - Line 2: the condition is True.
# - Call unwind() with k = 2.
# - Line 2: the condition is True.
# - Call unwind() with k = 1.
# - Line 2: the condition is True.
# - Call unwind() with k = 0.
# - Line 2: the condition is False.
# - unwind() returns None.
# - Line 4 prints '1'.
# - unwind() returns None.
# - Line 4 prints '2'.
# - The same pattern continues for 2 more steps.
# - unwind() returns None.
#
# **Watch out.** Printing 3 first. Each call prints only after the smaller call has finished.

# %%
def unwind(k):
    if k:
        unwind(k - 1)
        print(k)
unwind(3)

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
#
# **Expected output**
#
# ```text
# ab cd 4
# ```
#
# **Why.** Reading advances the cursor. The second read starts after the first pair.
#
# **Step by step**
# - Line 2: f becomes _io.StringIO object.
# - Line 3 prints 'ab cd 4'.
#
# **Watch out.** Answering 2 for the position. Two reads of two characters move it to 4.

# %%
from io import StringIO
f = StringIO('abcde')
print(f.read(2), f.read(2), f.tell())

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
#
# **Expected output**
#
# ```text
# lookup
# ```
#
# **Why.** KeyError is a LookupError. The first compatible handler wins.
#
# **Step by step**
# - Line 2 raises KeyError: 'a'.
# - Line 4 prints 'lookup'.
#
# **Watch out.** Choosing key because it is more specific. Python takes the first handler that matches.

# %%
try:
    print({}['a'])
except LookupError:
    print('lookup')
except KeyError:
    print('key')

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
#
# **Expected output**
#
# ```text
# odd
# ```
#
# **Why.** With assertions enabled, the failed comparison constructs an exception carrying the supplied message.
#
# **Step by step**
# - Line 2 raises AssertionError: odd.
# - Line 3: e becomes AssertionError('odd').
# - Line 4 prints 'odd'.
#
# **Watch out.** Printing the word AssertionError. str(e) is only the message.

# %%
try:
    assert 3 % 2 == 0, 'odd'
except AssertionError as e:
    print(e)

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
#
# **Expected output**
#
# ```text
# True False
# ```
#
# **Why.** Assignment aliases the first object. The next constructor creates another.
#
# **Step by step**
# - Line 3: a becomes Row().
# - Line 4: b becomes Row().
# - Line 5: c becomes Row().
# - Line 6 prints 'True False'.
#
# **Watch out.** Thinking that equal-looking objects are the same object. Each call to Row makes a new one.

# %%
class Row:
    pass
a = Row()
b = a
c = Row()
print(a is b, a is c)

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
#
# **Expected output**
#
# ```text
# 2 1
# ```
#
# **Why.** The shared counter advances on construction. Each stored number remains fixed.
#
# **Step by step**
# - Line 2: issued becomes 0.
# - Call __init__() with self = Ticket().
# - Line 6: self becomes Ticket(n=1).
# - Call __init__() with self = Ticket().
# - Line 6: self becomes Ticket(n=2).
# - Line 8 prints '2 1'.
#
# **Watch out.** Printing 2 2. Each instance stored the counter at the moment it was created.

# %%
class Ticket:
    issued = 0

    def __init__(self):
        Ticket.issued += 1
        self.n = Ticket.issued
a, b = (Ticket(), Ticket())
print(b.n, a.n)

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
#
# **Expected output**
#
# ```text
# 7
# ```
#
# **Why.** Returning self allows both updates to affect the same instance.
#
# **Step by step**
# - Line 6: m becomes Meter().
# - Line 7: m becomes Meter(n=1).
# - Call add() with self = Meter(n=1), v = 2.
# - Line 4: self becomes Meter(n=3).
# - add() returns Meter(n=3).
# - Call add() with self = Meter(n=3), v = 4.
# - Line 4: self becomes Meter(n=7).
# - add() returns Meter(n=7).
#
# **Watch out.** Answering 5 by forgetting the first add. Both calls change the same object.

# %%
class Meter:

    def add(self, v):
        self.n += v
        return self
m = Meter()
m.n = 1
print(m.add(2).add(4).n)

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
#
# **Expected output**
#
# ```text
# none
# ```
#
# **Why.** Finishing the iterator without a break runs the loop else.
#
# **Step by step**
# - Line 1: n becomes 1.
# - Line 2: the condition is False.
# - Line 1: n becomes 3.
# - Line 2: the condition is False.
# - Line 1: n becomes 5.
# - Line 2: the condition is False.
# - Line 5 prints 'none'.
#
# **Watch out.** Attaching the else to the if. It is aligned with for and runs when there is no break.

# %%
for n in [1, 3, 5]:
    if n % 2 == 0:
        break
else:
    print('none')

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
#
# **Expected output**
#
# ```text
# ([1, 4], 2)
# ```
#
# **Why.** A tuple fixes its references. Its embedded list can still grow.
#
# **Step by step**
# - Line 1: a becomes ([1], 2).
# - Line 2: a becomes ([1, 4], 2).
# - Line 3 prints '([1, 4], 2)'.
#
# **Watch out.** Expecting a TypeError because a tuple cannot change. The list inside it can.

# %%
a = ([1], 2)
a[0].extend([4])
print(a)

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
#
# **Expected output**
#
# ```text
# azd
# ```
#
# **Why.** Two old characters are replaced by one, leaving a shorter list.
#
# **Step by step**
# - Line 1: v becomes ['a', 'b', 'c', 'd'].
# - Line 2: v becomes ['a', 'z', 'd'].
# - Line 3 prints 'azd'.
#
# **Watch out.** Keeping one of the removed letters. The slice covers positions 1 and 2, both replaced by z.

# %%
v = list('abcd')
v[1:3] = ['z']
print(''.join(v))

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
#
# **Expected output**
#
# ```text
# cleanup
# ready
# ```
#
# **Why.** Cleanup runs before the pending return delivers its value to the outer print.
#
# **Step by step**
# - Call result().
# - Line 5 prints 'cleanup'.
# - result() returns 'ready'.
#
# **Watch out.** Printing ready first. finally runs before the value reaches print.

# %%
def result():
    try:
        return 'ready'
    finally:
        print('cleanup')
print(result())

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
#
# **Expected output**
#
# ```text
# 6 [0]
# ```
#
# **Why.** Pop from the end until the last element is false. The sentinel remains inside the list.
#
# **Step by step**
# - Line 1: q becomes [0, 4, 2].
# - Line 2: s becomes 0.
# - Line 3: the condition is True.
# - Line 4: q becomes [0, 4].
# - Line 4: s becomes 2.
# - Line 3: the condition is True.
# - Line 4: q becomes [0].
# - Line 4: s becomes 6.
# - Line 3: the condition is False.
# - Line 5 prints '6 [0]'.
#
# **Watch out.** Adding all the numbers and leaving an empty list. The loop stops when the last item is 0.

# %%
q = [0, 4, 2]
s = 0
while q and q[-1]:
    s += q.pop()
print(s, q)

# ## Self-assessment
# - Which task took the longest, and which rule would have helped?
# - Repeat every task you could not finish without looking at the solution, on a different day.
# - Move on when you can solve four out of five tasks unaided.

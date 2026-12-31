# # Complete the code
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

# ### C01. Compute a cube
# Foundational / 2 marks / about 3 minutes / Arithmetic and logical operators
#
# Replace the blank so that the program does this: compute a cube.
#
# ```python
# print(3 ____ 3)
# ```
#
# Expected output:
#
# ```text
# 27
# ```
#
# **Missing part:** `**`
#
# **Why.** Exponentiation uses two stars. A single star multiplies once.
#
# **Step by step**
# - Line 1 prints '27'.
#
# **Watch out.** Using ^, which is a bitwise operator in Python and not a power.

# %%
print(3 ** 3)

# ### C02. Admit ages from 12 through 17
# Foundational / 2 marks / about 3 minutes / If, elif and else statements
#
# Replace the blank so that the program does this: admit ages from 12 through 17.
#
# ```python
# age=17
# if ____: print('teen')
# ```
#
# Expected output:
#
# ```text
# teen
# ```
#
# **Missing part:** `12<=age<=17`
#
# **Why.** Both endpoints belong to the interval.
#
# **Step by step**
# - Line 1: age becomes 17.
# - Line 2 prints 'teen'.
# - Line 2: the condition is True.
#
# **Watch out.** Writing age > 12, which excludes the endpoint 12.

# %%
age=17
if 12<=age<=17: print('teen')

# ### C03. Visit names with one-based tickets
# Foundational / 2 marks / about 3 minutes / For loops
#
# Replace the blank so that the program does this: visit names with one-based tickets.
#
# ```python
# ____
#     print(k,name)
# ```
#
# Expected output:
#
# ```text
# 1 Ana
# 2 Min
# ```
#
# **Missing part:** `for k,name in enumerate(['Ana','Min'],1):`
#
# **Why.** Enumerate supplies pairs. Its start parameter sets the first ticket.
#
# **Step by step**
# - Line 1: k becomes 1.
# - Line 1: name becomes 'Ana'.
# - Line 2 prints '1 Ana'.
# - Line 1: k becomes 2.
# - Line 1: name becomes 'Min'.
# - Line 2 prints '2 Min'.
#
# **Watch out.** Looping over the names alone and leaving k undefined.

# %%
for k,name in enumerate(['Ana','Min'],1):
    print(k,name)

# ### C04. Double until the first power above ten
# Foundational / 2 marks / about 3 minutes / While loops
#
# Replace the blank so that the program does this: double until the first power above ten.
#
# ```python
# n=1
# while n<=10:
#     ____
# print(n)
# ```
#
# Expected output:
#
# ```text
# 16
# ```
#
# **Missing part:** `n*=2`
#
# **Why.** Multiply the current value on each pass to ensure growth.
#
# **Step by step**
# - Line 1: n becomes 1.
# - Line 2: the condition is True.
# - Line 3: n becomes 2.
# - Line 2: the condition is True.
# - Line 3: n becomes 4.
# - Line 2: the condition is True.
# - Line 3: n becomes 8.
# - Line 2: the condition is True.
# - Line 3: n becomes 16.
# - Line 2: the condition is False.
# - Line 4 prints '16'.
#
# **Watch out.** Writing n + 2, which grows but does not double.

# %%
n=1
while n<=10:
    n*=2
print(n)

# ### C05. List diagonal coordinates
# Intermediate / 3 marks / about 4 minutes / Nested loops
#
# Replace the blank so that the program does this: list diagonal coordinates.
#
# ```python
# for i in range(3):
#     for j in range(3):
#         if ____: print(i,j)
# ```
#
# Expected output:
#
# ```text
# 0 0
# 1 1
# 2 2
# ```
#
# **Missing part:** `i==j`
#
# **Why.** A diagonal entry has matching row and column indices.
#
# **Step by step**
# - Line 1: i becomes 0.
# - Line 2: j becomes 0.
# - Line 3 prints '0 0'.
# - Line 3: the condition is True.
# - Line 2: j becomes 1.
# - Line 3: the condition is False.
# - Line 2: j becomes 2.
# - Line 3: the condition is False.
# - Line 1: i becomes 1.
# - Line 2: j becomes 0.
# - Line 3: the condition is False.
# - Line 2: j becomes 1.
# - The same pattern continues for 11 more steps.
# - Line 3: the condition is True.
#
# **Watch out.** Comparing i with 1, which selects the whole middle row.

# %%
for i in range(3):
    for j in range(3):
        if i==j: print(i,j)

# ### C06. Stop at the empty token
# Foundational / 2 marks / about 3 minutes / Break and continue
#
# Replace the blank so that the program does this: stop at the empty token.
#
# ```python
# for t in ['A','','B']:
#     if not t: ____
#     print(t)
# ```
#
# Expected output:
#
# ```text
# A
# ```
#
# **Missing part:** `break`
#
# **Why.** The first empty value ends this input stream.
#
# **Step by step**
# - Line 1: t becomes 'A'.
# - Line 2: the condition is False.
# - Line 3 prints 'A'.
# - Line 1: t becomes ''.
# - Line 2: the condition is True.
#
# **Watch out.** Using continue, which would skip the blank and go on to print B.

# %%
for t in ['A','','B']:
    if not t: break
    print(t)

# ### C07. Build positive multiples of four below fifteen
# Foundational / 2 marks / about 3 minutes / Range
#
# Replace the blank so that the program does this: build positive multiples of four below fifteen.
#
# ```python
# print(list(____))
# ```
#
# Expected output:
#
# ```text
# [4, 8, 12]
# ```
#
# **Missing part:** `range(4,15,4)`
#
# **Why.** The start and step are both four. Fifteen is excluded.
#
# **Step by step**
# - Line 1 prints '[4, 8, 12]'.
#
# **Watch out.** Writing range(4, 15), which steps by one.

# %%
print(list(range(4,15,4)))

# ### C08. Remove the next waiting ticket
# Foundational / 2 marks / about 3 minutes / Lists
#
# Replace the blank so that the program does this: remove the next waiting ticket.
#
# ```python
# q=['X','Y']
# print(____,q)
# ```
#
# Expected output:
#
# ```text
# X ['Y']
# ```
#
# **Missing part:** `q.pop(0)`
#
# **Why.** Pop returns the removed entry and updates the queue.
#
# **Step by step**
# - Line 1: q becomes ['X', 'Y'].
# - Line 2: q becomes ['Y'].
# - Line 2 prints "X ['Y']".
#
# **Watch out.** Calling q.pop() without 0, which removes the newest ticket.

# %%
q=['X','Y']
print(q.pop(0),q)

# ### C09. Exchange the fields of a pair
# Foundational / 2 marks / about 3 minutes / Tuples
#
# Replace the blank so that the program does this: exchange the fields of a pair.
#
# ```python
# p=('tea',2)
# n,label=____
# print(n,label)
# ```
#
# Expected output:
#
# ```text
# 2 tea
# ```
#
# **Missing part:** `p[::-1]`
#
# **Why.** A reversed sequence unpacks amount before label.
#
# **Step by step**
# - Line 1: p becomes ('tea', 2).
# - Line 2: n becomes 2.
# - Line 2: label becomes 'tea'.
# - Line 3 prints '2 tea'.
#
# **Watch out.** Assigning p directly, which leaves the values in their old order.

# %%
p=('tea',2)
n,label=p[::-1]
print(n,label)

# ### C10. Check that two groups have no common members
# Foundational / 2 marks / about 3 minutes / Sets
#
# Replace the blank so that the program does this: check that two groups have no common members.
#
# ```python
# print({2,3}.____({4,5}))
# ```
#
# Expected output:
#
# ```text
# True
# ```
#
# **Missing part:** `isdisjoint`
#
# **Why.** The disjointness test is true only for an empty intersection.
#
# **Step by step**
# - Line 1 prints 'True'.
#
# **Watch out.** Using intersection, which returns the shared members and not a yes or no.

# %%
print({2,3}.isdisjoint({4,5}))

# ### C11. Group repeated initials
# Intermediate / 3 marks / about 4 minutes / Dictionaries
#
# Replace the blank so that the program does this: group repeated initials.
#
# ```python
# groups={}
# for w in ['Ali','Ada','Bo']:
#     groups.____.append(w)
# print(groups)
# ```
#
# Expected output:
#
# ```text
# {'A': ['Ali', 'Ada'], 'B': ['Bo']}
# ```
#
# **Missing part:** `setdefault(w[0],[])`
#
# **Why.** Create a fresh list for a new key. Append through the returned reference.
#
# **Step by step**
# - Line 1: groups becomes {}.
# - Line 2: w becomes 'Ali'.
# - Line 3: groups becomes {'A': ['Ali']}.
# - Line 2: w becomes 'Ada'.
# - Line 3: groups becomes {'A': ['Ali', 'Ada']}.
# - Line 2: w becomes 'Bo'.
# - Line 3: groups becomes {'A': ['Ali', 'Ada'], 'B': ['Bo']}.
# - Line 4 prints "{'A': ['Ali', 'Ada'], 'B': ['Bo']}".
#
# **Watch out.** Using get, which returns a new list without storing it in the dictionary.

# %%
groups={}
for w in ['Ali','Ada','Bo']:
    groups.setdefault(w[0],[]).append(w)
print(groups)

# ### C12. Take the middle of an odd string
# Foundational / 2 marks / about 3 minutes / Indexing and slicing
#
# Replace the blank so that the program does this: take the middle of an odd string.
#
# ```python
# s='radar'
# print(s[____])
# ```
#
# Expected output:
#
# ```text
# d
# ```
#
# **Missing part:** `len(s)//2`
#
# **Why.** Integer division gives the center index for odd lengths.
#
# **Step by step**
# - Line 1: s becomes 'radar'.
# - Line 2 prints 'd'.
#
# **Watch out.** Using /, which gives a float that cannot be used as an index.

# %%
s='radar'
print(s[len(s)//2])

# ### C13. Collect lengths of nonblank words
# Foundational / 2 marks / about 3 minutes / List comprehensions
#
# Replace the blank so that the program does this: collect lengths of nonblank words.
#
# ```python
# print([____ for w in ['a','','sky'] if w])
# ```
#
# Expected output:
#
# ```text
# [1, 3]
# ```
#
# **Missing part:** `len(w)`
#
# **Why.** Filter before taking the length of each surviving word.
#
# **Step by step**
# - Line 1: w becomes 'a'.
# - Line 1: w becomes ''.
# - Line 1: w becomes 'sky'.
#
# **Watch out.** Returning w itself instead of its length.

# %%
print([len(w) for w in ['a','','sky'] if w])

# ### C14. Declare a reusable tax rule
# Foundational / 2 marks / about 3 minutes / Defining and calling functions
#
# Replace the blank so that the program does this: declare a reusable tax rule.
#
# ```python
# ____
#     return round(price*0.05,2)
# print(tax(90))
# ```
#
# Expected output:
#
# ```text
# 4.5
# ```
#
# **Missing part:** `def tax(price):`
#
# **Why.** The definition must introduce the name being called and bind price.
#
# **Step by step**
# - Call tax() with price = 90.
# - tax() returns 4.5.
#
# **Watch out.** Leaving out the parameter or the colon.

# %%
def tax(price):
    return round(price*0.05,2)
print(tax(90))

# ### C15. Provide a default multiplier of two
# Foundational / 2 marks / about 3 minutes / Parameters and arguments
#
# Replace the blank so that the program does this: provide a default multiplier of two.
#
# ```python
# def scale(x,____): return x*factor
# print(scale(5),scale(5,3))
# ```
#
# Expected output:
#
# ```text
# 10 15
# ```
#
# **Missing part:** `factor=2`
#
# **Why.** Default arguments apply only when no override is supplied.
#
# **Step by step**
# - Call scale() with x = 5, factor = 2.
# - scale() returns 10.
# - Call scale() with x = 5, factor = 3.
# - scale() returns 15.
#
# **Watch out.** Putting the parameter with a default before x.

# %%
def scale(x,factor=2): return x*factor
print(scale(5),scale(5,3))

# ### C16. Return both extremes
# Foundational / 2 marks / about 3 minutes / Return values
#
# Replace the blank so that the program does this: return both extremes.
#
# ```python
# def bounds(a):
#     ____
# print(bounds([4,8,1]))
# ```
#
# Expected output:
#
# ```text
# (1, 8)
# ```
#
# **Missing part:** `return min(a),max(a)`
#
# **Why.** A comma packs the two returned values into a tuple.
#
# **Step by step**
# - Call bounds() with a = [4, 8, 1].
# - bounds() returns (1, 8).
#
# **Watch out.** Returning a list when a pair is expected.

# %%
def bounds(a):
    return min(a),max(a)
print(bounds([4,8,1]))

# ### C17. Read a module setting with a local override
# Foundational / 2 marks / about 3 minutes / Local and global scope
#
# Replace the blank so that the program does this: read a module setting with a local override.
#
# ```python
# theme='day'
# def view(theme): print(theme)
# view(____)
# print(theme)
# ```
#
# Expected output:
#
# ```text
# night
# day
# ```
#
# **Missing part:** `'night'`
#
# **Why.** The supplied argument binds the local parameter without modifying the module.
#
# **Step by step**
# - Line 1: theme becomes 'day'.
# - Call view() with theme = 'night'.
# - Line 2 prints 'night'.
# - view() returns None.
# - Line 4 prints 'day'.
#
# **Watch out.** Assigning to theme inside the function, which does not match the call shown.

# %%
theme='day'
def view(theme): print(theme)
view('night')
print(theme)

# ### C18. Supply a recursive product step
# Intermediate / 3 marks / about 4 minutes / Recursion
#
# Replace the blank so that the program does this: supply a recursive product step.
#
# ```python
# def product(xs):
#     if not xs: return 1
#     return ____
# print(product([2,3,4]))
# ```
#
# Expected output:
#
# ```text
# 24
# ```
#
# **Missing part:** `xs[0]*product(xs[1:])`
#
# **Why.** Multiply the first member by the result for a shorter suffix.
#
# **Step by step**
# - Call product() with xs = [2, 3, 4].
# - Line 2: the condition is False.
# - Call product() with xs = [3, 4].
# - Line 2: the condition is False.
# - Call product() with xs = [4].
# - Line 2: the condition is False.
# - Call product() with xs = [].
# - Line 2: the condition is True.
# - product() returns 1.
# - product() returns 4.
# - product() returns 12.
# - product() returns 24.
#
# **Watch out.** Forgetting to shorten the list, so the base case is never reached.

# %%
def product(xs):
    if not xs: return 1
    return xs[0]*product(xs[1:])
print(product([2,3,4]))

# ### C19. Write UTF-8 labels
# Foundational / 2 marks / about 3 minutes / Reading and writing files
#
# Replace the blank so that the program does this: write UTF-8 labels.
#
# ```python
# with open('labels.txt','w',encoding='utf8') as f:
#     ____
# print(f.closed)
# ```
#
# Expected output:
#
# ```text
# True
# ```
#
# **Missing part:** `f.write('Desk')`
#
# **Why.** Inside the context write the label. On exit the handle closes.
#
# **Step by step**
# - Line 1: f becomes <_io.TextIOWrapper name='labels.txt' mode='w' encoding='utf8'>.
# - Line 3 prints 'True'.
#
# **Watch out.** Writing to the file after the with block, when it is already closed.

# %%
with open('labels.txt','w',encoding='utf8') as f:
    f.write('Desk')
print(f.closed)

# ### C20. Reject a negative price
# Foundational / 2 marks / about 3 minutes / Exceptions
#
# Replace the blank so that the program does this: reject a negative price.
#
# ```python
# try:
#     price=-2
#     if price<0: ____
# except ValueError as e: print(e)
# ```
#
# Expected output:
#
# ```text
# negative
# ```
#
# **Missing part:** `raise ValueError('negative')`
#
# **Why.** Raise the agreed exception with a diagnostic message.
#
# **Step by step**
# - Line 2: price becomes -2.
# - Line 3: the condition is True.
# - Line 3 raises ValueError: negative.
# - Line 4 prints 'negative'.
#
# **Watch out.** Printing the message instead of raising it, so the handler never runs.

# %%
try:
    price=-2
    if price<0: raise ValueError('negative')
except ValueError as e: print(e)

# ### C21. Recover from both invalid text and zero
# Intermediate / 3 marks / about 4 minutes / Try and except
#
# Replace the blank so that the program does this: recover from both invalid text and zero.
#
# ```python
# for v in ['0','a']:
#     try: print(1/int(v))
#     except ____: print('retry')
# ```
#
# Expected output:
#
# ```text
# retry
# retry
# ```
#
# **Missing part:** `(ZeroDivisionError,ValueError)`
#
# **Why.** A tuple groups exception classes sharing one recovery.
#
# **Step by step**
# - Line 1: v becomes '0'.
# - Line 2 raises ZeroDivisionError: division by zero.
# - Line 3 prints 'retry'.
# - Line 1: v becomes 'a'.
# - Line 2 raises ValueError: invalid literal for int() with base 10: 'a'.
# - Line 3 prints 'retry'.
#
# **Watch out.** Naming the two types without parentheses.

# %%
for v in ['0','a']:
    try: print(1/int(v))
    except (ZeroDivisionError,ValueError): print('retry')

# ### C22. Check a list is already sorted
# Foundational / 2 marks / about 3 minutes / Testing and assertions
#
# Replace the blank so that the program does this: check a list is already sorted.
#
# ```python
# a=[1,2,2]
# assert ____
# print('ordered')
# ```
#
# Expected output:
#
# ```text
# ordered
# ```
#
# **Missing part:** `a==sorted(a)`
#
# **Why.** Compare against a new sorted list to avoid changing the evidence.
#
# **Step by step**
# - Line 1: a becomes [1, 2, 2].
# - Line 3 prints 'ordered'.
#
# **Watch out.** Calling a.sort(), which changes the list and returns None.

# %%
a=[1,2,2]
assert a==sorted(a)
print('ordered')

# ### C23. Build a class instance
# Foundational / 2 marks / about 3 minutes / Classes and objects
#
# Replace the blank so that the program does this: build a class instance.
#
# ```python
# class Seat: pass
# s=____
# s.code='A1'
# print(s.code)
# ```
#
# Expected output:
#
# ```text
# A1
# ```
#
# **Missing part:** `Seat()`
#
# **Why.** Call the class to create an individual seat.
#
# **Step by step**
# - Line 2: s becomes Seat().
# - Line 3: s becomes Seat(code='A1').
# - Line 4 prints 'A1'.
#
# **Watch out.** Forgetting the parentheses, which stores the class and not an instance.

# %%
class Seat: pass
s=Seat()
s.code='A1'
print(s.code)

# ### C24. Supply a method calculating area
# Foundational / 2 marks / about 3 minutes / Attributes and methods
#
# Replace the blank so that the program does this: supply a method calculating area.
#
# ```python
# class Square:
#     side=5
#     def area(self): ____
# print(Square().area())
# ```
#
# Expected output:
#
# ```text
# 25
# ```
#
# **Missing part:** `return self.side**2`
#
# **Why.** Read the side through the receiver and square it.
#
# **Step by step**
# - Line 2: side becomes 5.
# - Call area() with self = Square().
# - area() returns 25.
#
# **Watch out.** Writing side without self, which raises a NameError.

# %%
class Square:
    side=5
    def area(self): return self.side**2
print(Square().area())

# ### C25. Define the initializer for a named student
# Foundational / 2 marks / about 3 minutes / Constructors
#
# Replace the blank so that the program does this: define the initializer for a named student.
#
# ```python
# class Student:
#     ____
#         self.name=name
# print(Student('Li').name)
# ```
#
# Expected output:
#
# ```text
# Li
# ```
#
# **Missing part:** `def __init__(self,name):`
#
# **Why.** The first parameter receives the new instance and the second receives the name.
#
# **Step by step**
# - Call __init__() with self = Student(), name = 'Li'.
# - Line 3: self becomes Student(name='Li').
#
# **Watch out.** Leaving out self, so the name takes the place of the instance.

# %%
class Student:
    def __init__(self,name):
        self.name=name
print(Student('Li').name)

# ### C26. Enable chained updates
# Intermediate / 3 marks / about 4 minutes / Self
#
# Replace the blank so that the program does this: enable chained updates.
#
# ```python
# class Count:
#     n=0
#     def add(self):
#         self.n+=1
#         return ____
# print(Count().add().add().n)
# ```
#
# Expected output:
#
# ```text
# 2
# ```
#
# **Missing part:** `self`
#
# **Why.** The next call needs the updated receiver.
#
# **Step by step**
# - Line 2: n becomes 0.
# - Call add() with self = Count().
# - Line 4: self becomes Count(n=1).
# - add() returns Count(n=1).
# - Call add() with self = Count(n=1).
# - Line 4: self becomes Count(n=2).
# - add() returns Count(n=2).
#
# **Watch out.** Returning self.n, which is a number and has no add method.

# %%
class Count:
    n=0
    def add(self):
        self.n+=1
        return self
print(Count().add().add().n)

# ### C27. Format an invoice number with three digits
# Foundational / 2 marks / about 3 minutes / Input and output
#
# Replace the blank so that the program does this: format an invoice number with three digits.
#
# ```python
# n=8
# print(f'INV-{n:____}')
# ```
#
# Expected output:
#
# ```text
# INV-008
# ```
#
# **Missing part:** `03d`
#
# **Why.** Pad an integer with leading zeros up to the field width.
#
# **Step by step**
# - Line 1: n becomes 8.
# - Line 2 prints 'INV-008'.
#
# **Watch out.** Writing 3d, which pads with spaces instead of zeros.

# %%
n=8
print(f'INV-{n:03d}')

# ### C28. Accept exactly one permission
# Foundational / 2 marks / about 3 minutes / Booleans
#
# Replace the blank so that the program does this: accept exactly one permission.
#
# ```python
# read=True; write=False
# print(read ____ write)
# ```
#
# Expected output:
#
# ```text
# True
# ```
#
# **Missing part:** `!=`
#
# **Why.** Two Boolean flags differ precisely when one is true.
#
# **Step by step**
# - Line 1: read becomes True.
# - Line 1: write becomes False.
# - Line 2 prints 'True'.
#
# **Watch out.** Using or, which is also true when both flags are true.

# %%
read=True; write=False
print(read != write)

# ### C29. Create an independent list for every row
# Intermediate / 3 marks / about 4 minutes / Mutability and immutability
#
# Replace the blank so that the program does this: create an independent list for every row.
#
# ```python
# rows=[____ for i in range(3)]
# rows[1].append(9)
# print(rows)
# ```
#
# Expected output:
#
# ```text
# [[], [9], []]
# ```
#
# **Missing part:** `[]`
#
# **Why.** A list literal inside the expression allocates on every pass.
#
# **Step by step**
# - Line 1: i becomes 0.
# - Line 1: i becomes 1.
# - Line 1: i becomes 2.
# - Line 2: rows becomes [[], [9], []].
# - Line 3 prints '[[], [9], []]'.
#
# **Watch out.** Writing rows[0], which does not exist while the list is still being built.

# %%
rows=[[] for i in range(3)]
rows[1].append(9)
print(rows)

# ### C30. Supply guaranteed cleanup
# Foundational / 2 marks / about 3 minutes / Debugging
#
# Replace the blank so that the program does this: supply guaranteed cleanup.
#
# ```python
# try: print('work')
# ____: print('close')
# ```
#
# Expected output:
#
# ```text
# work
# close
# ```
#
# **Missing part:** `finally`
#
# **Why.** The cleanup suite belongs after the protected code.
#
# **Step by step**
# - Line 1 prints 'work'.
# - Line 2 prints 'close'.
#
# **Watch out.** Using except, which would run only after a failure.

# %%
try: print('work')
finally: print('close')

# ## Self-assessment
# - Which task took the longest, and which rule would have helped?
# - Repeat every task you could not finish without looking at the solution, on a different day.
# - Move on when you can solve four out of five tasks unaided.

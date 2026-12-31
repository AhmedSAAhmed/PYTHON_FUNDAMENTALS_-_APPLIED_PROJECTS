# # Complete the code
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

# %%
# Completed program:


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

# %%
# Completed program:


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

# %%
# Completed program:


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

# %%
# Completed program:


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

# %%
# Completed program:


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

# %%
# Completed program:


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

# %%
# Completed program:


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

# %%
# Completed program:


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

# %%
# Completed program:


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

# %%
# Completed program:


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

# %%
# Completed program:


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

# %%
# Completed program:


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

# %%
# Completed program:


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

# %%
# Completed program:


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

# %%
# Completed program:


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

# %%
# Completed program:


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

# %%
# Completed program:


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

# %%
# Completed program:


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

# %%
# Completed program:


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

# %%
# Completed program:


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

# %%
# Completed program:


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

# %%
# Completed program:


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

# %%
# Completed program:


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

# %%
# Completed program:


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

# %%
# Completed program:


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

# %%
# Completed program:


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

# %%
# Completed program:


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

# %%
# Completed program:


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

# %%
# Completed program:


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

# %%
# Completed program:


# ## Self-assessment
# - Which task took the longest, and which rule would have helped?
# - Repeat every task you could not finish without looking at the solution, on a different day.
# - Move on when you can solve four out of five tasks unaided.

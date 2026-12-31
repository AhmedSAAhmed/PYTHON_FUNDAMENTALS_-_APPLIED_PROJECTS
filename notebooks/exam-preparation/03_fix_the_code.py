# # Fix the code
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

# ### K01. Swap a pair without losing either value
# Intermediate / 3 marks / about 4 minutes / Variables and assignment
#
# Correct the program. Goal: swap a pair without losing either value.
#
# ```python
# a,b='x','y'
# a=b;b=a
# print(a,b)
# ```
#
# Expected output:
#
# ```text
# y x
# ```

# %%
# Corrected program:


# ### K02. Calculate a two-score average
# Foundational / 2 marks / about 3 minutes / Arithmetic and logical operators
#
# Correct the program. Goal: calculate a two-score average.
#
# ```python
# print(5+9/2)
# ```
#
# Expected output:
#
# ```text
# 7.0
# ```

# %%
# Corrected program:


# ### K03. Extract just the postal prefix
# Foundational / 2 marks / about 3 minutes / Strings and string manipulation
#
# Correct the program. Goal: extract just the postal prefix.
#
# ```python
# print('DXB-09'[:4])
# ```
#
# Expected output:
#
# ```text
# DXB
# ```

# %%
# Corrected program:


# ### K04. Join two fields on one line
# Foundational / 2 marks / about 3 minutes / Input and output
#
# Correct the program. Goal: join two fields on one line.
#
# ```python
# print('A',end='\n')
# print('B')
# ```
#
# Expected output:
#
# ```text
# A-B
# ```

# %%
# Corrected program:


# ### K05. Read a binary number
# Foundational / 2 marks / about 3 minutes / Type conversion
#
# Correct the program. Goal: read a binary number.
#
# ```python
# print(int('101'))
# ```
#
# Expected output:
#
# ```text
# 5
# ```

# %%
# Corrected program:


# ### K06. Assign the highest applicable band
# Intermediate / 3 marks / about 4 minutes / If, elif and else statements
#
# Correct the program. Goal: assign the highest applicable band.
#
# ```python
# n=95
# if n>=70: print('pass')
# elif n>=90: print('star')
# ```
#
# Expected output:
#
# ```text
# star
# ```

# %%
# Corrected program:


# ### K07. Remove every zero without skipping neighbors
# Intermediate / 3 marks / about 4 minutes / For loops
#
# Correct the program. Goal: remove every zero without skipping neighbors.
#
# ```python
# a=[0,0,1]
# for n in a:
#     if n==0: a.remove(n)
# print(a)
# ```
#
# Expected output:
#
# ```text
# [1]
# ```

# %%
# Corrected program:


# ### K08. Use up a retry on every invalid answer
# Intermediate / 3 marks / about 4 minutes / While loops
#
# Correct the program. Goal: use up a retry on every invalid answer.
#
# ```python
# tries=0
# while tries<2:
#     pass
#     if True: continue
# print(tries)
# ```
#
# Expected output:
#
# ```text
# 2
# ```

# %%
# Corrected program:


# ### K09. Print one combined pair per row and column
# Intermediate / 3 marks / about 4 minutes / Nested loops
#
# Correct the program. Goal: print one combined pair per row and column.
#
# ```python
# for r in 'AB':
#     for c in '12': print(c+c)
# ```
#
# Expected output:
#
# ```text
# A1
# A2
# B1
# B2
# ```

# %%
# Corrected program:


# ### K10. Stop the outer search after the first match
# Intermediate / 3 marks / about 4 minutes / Break and continue
#
# Correct the program. Goal: stop the outer search after the first match.
#
# ```python
# for row in ['abc','bcd']:
#     for ch in row:
#         if ch=='b': print(row); break
#     pass
# ```
#
# Expected output:
#
# ```text
# abc
# ```

# %%
# Corrected program:


# ### K11. Count down every second number
# Foundational / 2 marks / about 3 minutes / Range
#
# Correct the program. Goal: count down every second number.
#
# ```python
# print(list(range(7,0,2)))
# ```
#
# Expected output:
#
# ```text
# [7, 5, 3, 1]
# ```

# %%
# Corrected program:


# ### K12. Append three labels individually
# Intermediate / 3 marks / about 4 minutes / Lists
#
# Correct the program. Goal: append three labels individually.
#
# ```python
# a=['x']
# a.append(['a','b','c'])
# print(len(a))
# ```
#
# Expected output:
#
# ```text
# 4
# ```

# %%
# Corrected program:


# ### K13. Unpack the first and remaining fields
# Foundational / 2 marks / about 3 minutes / Tuples
#
# Correct the program. Goal: unpack the first and remaining fields.
#
# ```python
# head,tail=(2,4,6)
# print(head,tail)
# ```
#
# Expected output:
#
# ```text
# 2 [4, 6]
# ```

# %%
# Corrected program:


# ### K14. Find members exclusive to the first club
# Intermediate / 3 marks / about 4 minutes / Sets
#
# Correct the program. Goal: find members exclusive to the first club.
#
# ```python
# a={1,2}; b={2,3}
# print(sorted(a&b))
# ```
#
# Expected output:
#
# ```text
# [1]
# ```

# %%
# Corrected program:


# ### K15. Count repeated purchases
# Intermediate / 3 marks / about 4 minutes / Dictionaries
#
# Correct the program. Goal: count repeated purchases.
#
# ```python
# d={}
# for k in 'aab': d[k]=1
# print(d)
# ```
#
# Expected output:
#
# ```text
# {'a': 2, 'b': 1}
# ```

# %%
# Corrected program:


# ### K16. Read every second character starting at position one
# Foundational / 2 marks / about 3 minutes / Indexing and slicing
#
# Correct the program. Goal: read every second character starting at position one.
#
# ```python
# print('012345'[::2])
# ```
#
# Expected output:
#
# ```text
# 135
# ```

# %%
# Corrected program:


# ### K17. Keep nested histories independent
# Challenging / 4 marks / about 6 minutes / Mutability and immutability
#
# Correct the program. Goal: keep nested histories independent.
#
# ```python
# a=[[3]]
# b=a[:]
# b[0].append(5)
# print(a)
# ```
#
# Expected output:
#
# ```text
# [[3]]
# ```

# %%
# Corrected program:


# ### K18. Execute the conversion callback
# Foundational / 2 marks / about 3 minutes / Defining and calling functions
#
# Correct the program. Goal: execute the conversion callback.
#
# ```python
# def label(): return 'A'
# print(label=='A')
# ```
#
# Expected output:
#
# ```text
# True
# ```

# %%
# Corrected program:


# ### K19. Pass the required keyword-only fee
# Foundational / 2 marks / about 3 minutes / Parameters and arguments
#
# Correct the program. Goal: pass the required keyword-only fee.
#
# ```python
# def bill(x,*,fee): return x+fee
# print(bill(4,2))
# ```
#
# Expected output:
#
# ```text
# 6
# ```

# %%
# Corrected program:


# ### K20. Sum all entries before returning
# Intermediate / 3 marks / about 4 minutes / Return values
#
# Correct the program. Goal: sum all entries before returning.
#
# ```python
# def total(xs):
#     n=0
#     for x in xs:
#         n+=x
#         return n
# print(total([2,3]))
# ```
#
# Expected output:
#
# ```text
# 5
# ```

# %%
# Corrected program:


# ### K21. Preserve a running closure count
# Intermediate / 3 marks / about 4 minutes / Local and global scope
#
# Correct the program. Goal: preserve a running closure count.
#
# ```python
# def make():
#     n=0
#     def tick():
#         global n
#         n+=1
#         return n
#     return tick
# f=make()
# print(f(),f())
# ```
#
# Expected output:
#
# ```text
# 1 2
# ```

# %%
# Corrected program:


# ### K22. Stop recursion on odd inputs
# Intermediate / 3 marks / about 4 minutes / Recursion
#
# Correct the program. Goal: stop recursion on odd inputs.
#
# ```python
# def steps(n):
#     if n==0: return 0
#     return 1+steps(n-2)
# print(steps(5))
# ```
#
# Expected output:
#
# ```text
# 3
# ```

# %%
# Corrected program:


# ### K23. Keep the first log record
# Challenging / 4 marks / about 6 minutes / Reading and writing files
#
# Correct the program. Goal: keep the first log record.
#
# ```python
# from pathlib import Path
# p=Path('events.txt')
# p.write_text('A')
# with p.open('w') as f: f.write('B')
# print(p.read_text())
# ```
#
# Expected output:
#
# ```text
# AB
# ```

# %%
# Corrected program:


# ### K24. Catch a missing mapping entry before its parent
# Intermediate / 3 marks / about 4 minutes / Exceptions
#
# Correct the program. Goal: catch a missing mapping entry before its parent.
#
# ```python
# try: print({}['k'])
# except LookupError: print('general')
# except KeyError: print('key')
# ```
#
# Expected output:
#
# ```text
# key
# ```

# %%
# Corrected program:


# ### K25. Convert an invalid value inside the protected region
# Intermediate / 3 marks / about 4 minutes / Try and except
#
# Correct the program. Goal: convert an invalid value inside the protected region.
#
# ```python
# v=int('bad')
# try: print(v)
# except ValueError: print('invalid')
# ```
#
# Expected output:
#
# ```text
# invalid
# ```

# %%
# Corrected program:


# ### K26. Test the empty collection correctly
# Foundational / 2 marks / about 3 minutes / Testing and assertions
#
# Correct the program. Goal: test the empty collection correctly.
#
# ```python
# items=[]
# assert items
# print('empty')
# ```
#
# Expected output:
#
# ```text
# empty
# ```

# %%
# Corrected program:


# ### K27. Give two customers independent records
# Intermediate / 3 marks / about 4 minutes / Classes and objects
#
# Correct the program. Goal: give two customers independent records.
#
# ```python
# class C: pass
# a=C(); b=a
# print(a is b)
# ```
#
# Expected output:
#
# ```text
# False
# ```

# %%
# Corrected program:


# ### K28. Store a separate event list on each instance
# Intermediate / 3 marks / about 4 minutes / Attributes and methods
#
# Correct the program. Goal: store a separate event list on each instance.
#
# ```python
# class Log:
#     events=[]
# a=Log(); b=Log(); a.events.append(1)
# print(b.events)
# ```
#
# Expected output:
#
# ```text
# []
# ```

# %%
# Corrected program:


# ### K29. Let construction finish normally
# Foundational / 2 marks / about 3 minutes / Constructors
#
# Correct the program. Goal: let construction finish normally.
#
# ```python
# class ID:
#     def __init__(self,x):
#         self.x=x
#         return x
# print(ID(3).x)
# ```
#
# Expected output:
#
# ```text
# 3
# ```

# %%
# Corrected program:


# ### K30. Read the receiver’s title
# Foundational / 2 marks / about 3 minutes / Self
#
# Correct the program. Goal: read the receiver’s title.
#
# ```python
# class Page:
#     title='Menu'
#     def show(self): return title
# print(Page().show())
# ```
#
# Expected output:
#
# ```text
# Menu
# ```

# %%
# Corrected program:


# ## Self-assessment
# - Which task took the longest, and which rule would have helped?
# - Repeat every task you could not finish without looking at the solution, on a different day.
# - Move on when you can solve four out of five tasks unaided.

# # Identify errors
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

# ### I01. Print the subtotal
# Foundational / 3 marks / about 4 minutes / Input and output
#
# Name the faulty line and the kind of error, then correct the program. Goal: print the subtotal.
#
# ```python
# print(12+8 
# ```
#
# Expected output:
#
# ```text
# 20
# ```

# %%
# Line number:
# Kind of error (syntax, runtime or logical):
# Cause:

# Corrected program:


# ### I02. Print the accepted label
# Foundational / 3 marks / about 4 minutes / If, elif and else statements
#
# Name the faulty line and the kind of error, then correct the program. Goal: print the accepted label.
#
# ```python
# if 4>1:
# print('accepted')
# ```
#
# Expected output:
#
# ```text
# accepted
# ```

# %%
# Line number:
# Kind of error (syntax, runtime or logical):
# Cause:

# Corrected program:


# ### I03. Define a constant fee
# Foundational / 3 marks / about 4 minutes / Defining and calling functions
#
# Name the faulty line and the kind of error, then correct the program. Goal: define a constant fee.
#
# ```python
# def fee()
#     return 7
# print(fee())
# ```
#
# Expected output:
#
# ```text
# 7
# ```

# %%
# Line number:
# Kind of error (syntax, runtime or logical):
# Cause:

# Corrected program:


# ### I04. Compare a PIN
# Foundational / 3 marks / about 4 minutes / If, elif and else statements
#
# Name the faulty line and the kind of error, then correct the program. Goal: compare a PIN.
#
# ```python
# pin=42
# if pin = 42: print('ok')
# ```
#
# Expected output:
#
# ```text
# ok
# ```

# %%
# Line number:
# Kind of error (syntax, runtime or logical):
# Cause:

# Corrected program:


# ### I05. Parse a fractional distance
# Foundational / 3 marks / about 4 minutes / Type conversion
#
# Name the faulty line and the kind of error, then correct the program. Goal: parse a fractional distance.
#
# ```python
# print(int('3.25'))
# ```
#
# Expected output:
#
# ```text
# 3.25
# ```

# %%
# Line number:
# Kind of error (syntax, runtime or logical):
# Cause:

# Corrected program:


# ### I06. Print all floors one through four
# Foundational / 3 marks / about 4 minutes / Range
#
# Name the faulty line and the kind of error, then correct the program. Goal: print all floors one through four.
#
# ```python
# for n in range(1,4): print(n)
# ```
#
# Expected output:
#
# ```text
# 1
# 2
# 3
# 4
# ```

# %%
# Line number:
# Kind of error (syntax, runtime or logical):
# Cause:

# Corrected program:


# ### I07. Terminate a countdown at zero
# Intermediate / 3 marks / about 4 minutes / While loops
#
# Name the faulty line and the kind of error, then correct the program. Goal: terminate a countdown at zero.
#
# ```python
# n=2
# while n>0:
#     n+=1
# print(n)
# ```
#
# Expected output:
#
# ```text
# 0
# ```

# %%
# Line number:
# Kind of error (syntax, runtime or logical):
# Cause:

# Corrected program:


# ### I08. Read the final seat
# Foundational / 3 marks / about 4 minutes / Indexing and slicing
#
# Name the faulty line and the kind of error, then correct the program. Goal: read the final seat.
#
# ```python
# seats=['L','R']
# print(seats[2])
# ```
#
# Expected output:
#
# ```text
# R
# ```

# %%
# Line number:
# Kind of error (syntax, runtime or logical):
# Cause:

# Corrected program:


# ### I09. Return zero for an unknown product
# Foundational / 3 marks / about 4 minutes / Dictionaries
#
# Name the faulty line and the kind of error, then correct the program. Goal: return zero for an unknown product.
#
# ```python
# stock={}
# print(stock['Z'])
# ```
#
# Expected output:
#
# ```text
# 0
# ```

# %%
# Line number:
# Kind of error (syntax, runtime or logical):
# Cause:

# Corrected program:


# ### I10. Multiply two dimensions
# Foundational / 3 marks / about 4 minutes / Parameters and arguments
#
# Name the faulty line and the kind of error, then correct the program. Goal: multiply two dimensions.
#
# ```python
# def area(w,h): return w*h
# print(area(3))
# ```
#
# Expected output:
#
# ```text
# 12
# ```

# %%
# Line number:
# Kind of error (syntax, runtime or logical):
# Cause:

# Corrected program:


# ### I11. Double then add one
# Foundational / 3 marks / about 4 minutes / Return values
#
# Name the faulty line and the kind of error, then correct the program. Goal: double then add one.
#
# ```python
# def twice(n):
#     n*2
# print(twice(4)+1)
# ```
#
# Expected output:
#
# ```text
# 9
# ```

# %%
# Line number:
# Kind of error (syntax, runtime or logical):
# Cause:

# Corrected program:


# ### I12. Increase a shared total
# Intermediate / 3 marks / about 4 minutes / Local and global scope
#
# Name the faulty line and the kind of error, then correct the program. Goal: increase a shared total.
#
# ```python
# total=1
# def add():
#     pass
#     total+=2
# add()
# print(total)
# ```
#
# Expected output:
#
# ```text
# 3
# ```

# %%
# Line number:
# Kind of error (syntax, runtime or logical):
# Cause:

# Corrected program:


# ### I13. End recursive descent
# Intermediate / 3 marks / about 4 minutes / Recursion
#
# Name the faulty line and the kind of error, then correct the program. Goal: end recursive descent.
#
# ```python
# def depth(n):
#     pass
#     return 1+depth(n-1)
# print(depth(4))
# ```
#
# Expected output:
#
# ```text
# 4
# ```

# %%
# Line number:
# Kind of error (syntax, runtime or logical):
# Cause:

# Corrected program:


# ### I14. Call an instance method
# Foundational / 3 marks / about 4 minutes / Self
#
# Name the faulty line and the kind of error, then correct the program. Goal: call an instance method.
#
# ```python
# class Bell:
#     def ring(): return 'ding'
# print(Bell().ring())
# ```
#
# Expected output:
#
# ```text
# ding
# ```

# %%
# Line number:
# Kind of error (syntax, runtime or logical):
# Cause:

# Corrected program:


# ### I15. Initialize the code attribute
# Intermediate / 3 marks / about 4 minutes / Constructors
#
# Name the faulty line and the kind of error, then correct the program. Goal: initialize the code attribute.
#
# ```python
# class Tag:
#     def _init_(self,key): self.key=key
# print(Tag('Q').key)
# ```
#
# Expected output:
#
# ```text
# Q
# ```

# %%
# Line number:
# Kind of error (syntax, runtime or logical):
# Cause:

# Corrected program:


# ### I16. Create a fresh report
# Foundational / 3 marks / about 4 minutes / Reading and writing files
#
# Name the faulty line and the kind of error, then correct the program. Goal: create a fresh report.
#
# ```python
# with open('new.txt','r') as f:
#     print(f.write('end'))
# ```
#
# Expected output:
#
# ```text
# 3
# ```

# %%
# Line number:
# Kind of error (syntax, runtime or logical):
# Cause:

# Corrected program:


# ### I17. Recover from zero division
# Intermediate / 3 marks / about 4 minutes / Try and except
#
# Name the faulty line and the kind of error, then correct the program. Goal: recover from zero division.
#
# ```python
# try: print(3/0)
# except ValueError: print('empty')
# ```
#
# Expected output:
#
# ```text
# empty
# ```

# %%
# Line number:
# Kind of error (syntax, runtime or logical):
# Cause:

# Corrected program:


# ### I18. Keep a queue after adding a ticket
# Intermediate / 3 marks / about 4 minutes / Lists
#
# Name the faulty line and the kind of error, then correct the program. Goal: keep a queue after adding a ticket.
#
# ```python
# q=[2]
# q=q.append(3)
# print(len(q))
# ```
#
# Expected output:
#
# ```text
# 2
# ```

# %%
# Line number:
# Kind of error (syntax, runtime or logical):
# Cause:

# Corrected program:


# ### I19. Make a one-member tuple
# Intermediate / 3 marks / about 4 minutes / Tuples
#
# Name the faulty line and the kind of error, then correct the program. Goal: make a one-member tuple.
#
# ```python
# t=('tea')
# print(type(t).__name__)
# ```
#
# Expected output:
#
# ```text
# tuple
# ```

# %%
# Line number:
# Kind of error (syntax, runtime or logical):
# Cause:

# Corrected program:


# ### I20. Add a unique user
# Intermediate / 3 marks / about 4 minutes / Sets
#
# Name the faulty line and the kind of error, then correct the program. Goal: add a unique user.
#
# ```python
# users={}
# users.add('Jo')
# print(len(users))
# ```
#
# Expected output:
#
# ```text
# 1
# ```

# %%
# Line number:
# Kind of error (syntax, runtime or logical):
# Cause:

# Corrected program:


# ### I21. Reject a code outside A and B
# Intermediate / 3 marks / about 4 minutes / Booleans
#
# Name the faulty line and the kind of error, then correct the program. Goal: reject a code outside A and B.
#
# ```python
# code='C'
# print(code=='A' or 'B')
# ```
#
# Expected output:
#
# ```text
# False
# ```

# %%
# Line number:
# Kind of error (syntax, runtime or logical):
# Cause:

# Corrected program:


# ### I22. Save uppercase text
# Intermediate / 3 marks / about 4 minutes / Strings and string manipulation
#
# Name the faulty line and the kind of error, then correct the program. Goal: save uppercase text.
#
# ```python
# s='desk'
# s.upper()
# print(s)
# ```
#
# Expected output:
#
# ```text
# DESK
# ```

# %%
# Line number:
# Kind of error (syntax, runtime or logical):
# Cause:

# Corrected program:


# ### I23. Calculate precise unit cost
# Foundational / 3 marks / about 4 minutes / Integers and floats
#
# Name the faulty line and the kind of error, then correct the program. Goal: calculate precise unit cost.
#
# ```python
# print(11//4)
# ```
#
# Expected output:
#
# ```text
# 2.75
# ```

# %%
# Line number:
# Kind of error (syntax, runtime or logical):
# Cause:

# Corrected program:


# ### I24. Count all votes
# Intermediate / 3 marks / about 4 minutes / For loops
#
# Name the faulty line and the kind of error, then correct the program. Goal: count all votes.
#
# ```python
# n=0
# for vote in 'aba':
#     n=+1
# print(n)
# ```
#
# Expected output:
#
# ```text
# 3
# ```

# %%
# Line number:
# Kind of error (syntax, runtime or logical):
# Cause:

# Corrected program:


# ### I25. Count six desks in two rows
# Intermediate / 3 marks / about 4 minutes / Nested loops
#
# Name the faulty line and the kind of error, then correct the program. Goal: count six desks in two rows.
#
# ```python
# total=0
# for row in range(2):
#     for col in range(row): total+=1
# print(total)
# ```
#
# Expected output:
#
# ```text
# 6
# ```

# %%
# Line number:
# Kind of error (syntax, runtime or logical):
# Cause:

# Corrected program:


# ### I26. Skip negative charges only
# Intermediate / 3 marks / about 4 minutes / Break and continue
#
# Name the faulty line and the kind of error, then correct the program. Goal: skip negative charges only.
#
# ```python
# for n in [1,-2,4]:
#     if n<0: break
#     print(n)
# ```
#
# Expected output:
#
# ```text
# 1
# 4
# ```

# %%
# Line number:
# Kind of error (syntax, runtime or logical):
# Cause:

# Corrected program:


# ### I27. Collect even squares
# Intermediate / 3 marks / about 4 minutes / List comprehensions
#
# Name the faulty line and the kind of error, then correct the program. Goal: collect even squares.
#
# ```python
# print([i*i for i in range(5) if i%2])
# ```
#
# Expected output:
#
# ```text
# [0, 4, 16]
# ```

# %%
# Line number:
# Kind of error (syntax, runtime or logical):
# Cause:

# Corrected program:


# ### I28. Preserve a backup list
# Intermediate / 3 marks / about 4 minutes / Mutability and immutability
#
# Name the faulty line and the kind of error, then correct the program. Goal: preserve a backup list.
#
# ```python
# a=[3]
# b=a
# b.clear()
# print(a)
# ```
#
# Expected output:
#
# ```text
# [3]
# ```

# %%
# Line number:
# Kind of error (syntax, runtime or logical):
# Cause:

# Corrected program:


# ### I29. Check a negative balance
# Foundational / 3 marks / about 4 minutes / Testing and assertions
#
# Name the faulty line and the kind of error, then correct the program. Goal: check a negative balance.
#
# ```python
# left=-4
# assert left>0
# print('over')
# ```
#
# Expected output:
#
# ```text
# over
# ```

# %%
# Line number:
# Kind of error (syntax, runtime or logical):
# Cause:

# Corrected program:


# ### I30. Read a numeric label
# Foundational / 3 marks / about 4 minutes / Debugging
#
# Name the faulty line and the kind of error, then correct the program. Goal: read a numeric label.
#
# ```python
# units=6
# print('Stock '+units)
# ```
#
# Expected output:
#
# ```text
# Stock 6
# ```

# %%
# Line number:
# Kind of error (syntax, runtime or logical):
# Cause:

# Corrected program:


# ## Self-assessment
# - Which task took the longest, and which rule would have helped?
# - Repeat every task you could not finish without looking at the solution, on a different day.
# - Move on when you can solve four out of five tasks unaided.

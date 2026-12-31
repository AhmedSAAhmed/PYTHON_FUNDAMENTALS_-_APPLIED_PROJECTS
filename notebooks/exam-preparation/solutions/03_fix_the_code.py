# # Fix the code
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
#
# **Line 2.** The program prints 'y y' and no error appears.
#
# **Why.** The first assignment destroys the original a. Evaluate both values before rebinding.
#
# **Step by step**
# - The program prints 'y y' and no error appears.
# - The cause is on line 2: 'a=b;b=a'.
# - Change it to 'a,b=b,a'.
# - Run the corrected program and compare it with the expected output 'y x'.
#
# **Watch out.** Changing the printed result instead of the instruction that produced the wrong value.

# %%
a,b='x','y'
a,b=b,a
print(a,b)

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
#
# **Line 1.** The program prints '9.5' and no error appears.
#
# **Why.** Group the entire numerator before dividing.
#
# **Step by step**
# - The program prints '9.5' and no error appears.
# - The cause is on line 1: 'print(5+9/2)'.
# - Change it to 'print((5+9)/2)'.
# - Run the corrected program and compare it with the expected output '7.0'.
#
# **Watch out.** Changing the printed result instead of the instruction that produced the wrong value.

# %%
print((5+9)/2)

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
#
# **Line 1.** The program prints 'DXB-' and no error appears.
#
# **Why.** A slice ending at three keeps the first three letters and omits the separator.
#
# **Step by step**
# - The program prints 'DXB-' and no error appears.
# - The cause is on line 1: "print('DXB-09'[:4])".
# - Change it to "print('DXB-09'[:3])".
# - Run the corrected program and compare it with the expected output 'DXB'.
#
# **Watch out.** Changing the printed result instead of the instruction that produced the wrong value.

# %%
print('DXB-09'[:3])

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
#
# **Line 1.** The program prints 'A\nB' and no error appears.
#
# **Why.** The end argument controls the boundary between consecutive print calls.
#
# **Step by step**
# - The program prints 'A\nB' and no error appears.
# - The cause is on line 1: "print('A',end='\\n')".
# - Change it to "print('A',end='-')".
# - Run the corrected program and compare it with the expected output 'A-B'.
#
# **Watch out.** Changing the printed result instead of the instruction that produced the wrong value.

# %%
print('A',end='-')
print('B')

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
#
# **Line 1.** The program prints '101' and no error appears.
#
# **Why.** Base ten gives a different quantity. Specify base two.
#
# **Step by step**
# - The program prints '101' and no error appears.
# - The cause is on line 1: "print(int('101'))".
# - Change it to "print(int('101',2))".
# - Run the corrected program and compare it with the expected output '5'.
#
# **Watch out.** Changing the printed result instead of the instruction that produced the wrong value.

# %%
print(int('101',2))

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
#
# **Line 2.** The program prints 'pass' and no error appears.
#
# **Why.** The first true clause wins. Check the harder threshold first.
#
# **Step by step**
# - The program prints 'pass' and no error appears.
# - The cause is on line 2: "if n>=70: print('pass')".
# - Change it to "if n>=90: print('star')".
# - Run the corrected program and compare it with the expected output 'star'.
#
# **Watch out.** Changing the printed result instead of the instruction that produced the wrong value.

# %%
n=95
if n>=90: print('star')
elif n>=70: print('pass')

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
#
# **Line 2.** The program prints '[0, 1]' and no error appears.
#
# **Why.** Removing a member shifts indices under the iterator. Walk a snapshot instead.
#
# **Step by step**
# - The program prints '[0, 1]' and no error appears.
# - The cause is on line 2: 'for n in a:'.
# - Change it to 'for n in a.copy():'.
# - Run the corrected program and compare it with the expected output '[1]'.
#
# **Watch out.** Changing the printed result instead of the instruction that produced the wrong value.

# %%
a=[0,0,1]
for n in a.copy():
    if n==0: a.remove(n)
print(a)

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
#
# **Line 3.** The program never finishes.
#
# **Why.** The update must execute before the skip. Otherwise no retry is consumed.
#
# **Step by step**
# - The program never finishes.
# - The cause is on line 3: 'pass'.
# - Change it to 'tries+=1'.
# - Run the corrected program and compare it with the expected output '2'.
#
# **Watch out.** Changing the printed result instead of the instruction that produced the wrong value.

# %%
tries=0
while tries<2:
    tries+=1
    if True: continue
print(tries)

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
#
# **Line 2.** The program prints '11\n22\n11\n22' and no error appears.
#
# **Why.** Use both loop variables to distinguish rows.
#
# **Step by step**
# - The program prints '11\n22\n11\n22' and no error appears.
# - The cause is on line 2: "for c in '12': print(c+c)".
# - Change it to "for c in '12': print(r+c)".
# - Run the corrected program and compare it with the expected output 'A1\nA2\nB1\nB2'.
#
# **Watch out.** Changing the printed result instead of the instruction that produced the wrong value.

# %%
for r in 'AB':
    for c in '12': print(r+c)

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
#
# **Line 4.** The program prints 'abc\nbcd' and no error appears.
#
# **Why.** An inner break leaves the outer iteration active. Test the successful row outside the inner loop.
#
# **Step by step**
# - The program prints 'abc\nbcd' and no error appears.
# - The cause is on line 4: 'pass'.
# - Change it to "if 'b' in row: break".
# - Run the corrected program and compare it with the expected output 'abc'.
#
# **Watch out.** Changing the printed result instead of the instruction that produced the wrong value.

# %%
for row in ['abc','bcd']:
    for ch in row:
        if ch=='b': print(row); break
    if 'b' in row: break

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
#
# **Line 1.** The program prints '[]' and no error appears.
#
# **Why.** A positive step cannot approach a smaller stop.
#
# **Step by step**
# - The program prints '[]' and no error appears.
# - The cause is on line 1: 'print(list(range(7,0,2)))'.
# - Change it to 'print(list(range(7,0,-2)))'.
# - Run the corrected program and compare it with the expected output '[7, 5, 3, 1]'.
#
# **Watch out.** Changing the printed result instead of the instruction that produced the wrong value.

# %%
print(list(range(7,0,-2)))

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
#
# **Line 2.** The program prints '2' and no error appears.
#
# **Why.** Extending iterates over labels. Appending stores the whole list in one slot.
#
# **Step by step**
# - The program prints '2' and no error appears.
# - The cause is on line 2: "a.append(['a','b','c'])".
# - Change it to "a.extend(['a','b','c'])".
# - Run the corrected program and compare it with the expected output '4'.
#
# **Watch out.** Changing the printed result instead of the instruction that produced the wrong value.

# %%
a=['x']
a.extend(['a','b','c'])
print(len(a))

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
#
# **Line 1.** Python reports ValueError: too many values to unpack (expected 2)
#
# **Why.** A starred target collects multiple remaining values.
#
# **Step by step**
# - Python reports ValueError: too many values to unpack (expected 2)
# - The cause is on line 1: 'head,tail=(2,4,6)'.
# - Change it to 'head,*tail=(2,4,6)'.
# - Run the corrected program and compare it with the expected output '2 [4, 6]'.
#
# **Watch out.** Hiding the ValueError with a broad try block instead of removing its cause.

# %%
head,*tail=(2,4,6)
print(head,tail)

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
#
# **Line 2.** The program prints '[2]' and no error appears.
#
# **Why.** Intersection returns shared members. Difference excludes the second group.
#
# **Step by step**
# - The program prints '[2]' and no error appears.
# - The cause is on line 2: 'print(sorted(a&b))'.
# - Change it to 'print(sorted(a-b))'.
# - Run the corrected program and compare it with the expected output '[1]'.
#
# **Watch out.** Changing the printed result instead of the instruction that produced the wrong value.

# %%
a={1,2}; b={2,3}
print(sorted(a-b))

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
#
# **Line 2.** The program prints "{'a': 1, 'b': 1}" and no error appears.
#
# **Why.** Read the previous count and add one rather than assigning a constant.
#
# **Step by step**
# - The program prints "{'a': 1, 'b': 1}" and no error appears.
# - The cause is on line 2: "for k in 'aab': d[k]=1".
# - Change it to "for k in 'aab': d[k]=d.get(k,0)+1".
# - Run the corrected program and compare it with the expected output "{'a': 2, 'b': 1}".
#
# **Watch out.** Changing the printed result instead of the instruction that produced the wrong value.

# %%
d={}
for k in 'aab': d[k]=d.get(k,0)+1
print(d)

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
#
# **Line 1.** The program prints '024' and no error appears.
#
# **Why.** An omitted start defaults to the first character for a positive stride.
#
# **Step by step**
# - The program prints '024' and no error appears.
# - The cause is on line 1: "print('012345'[::2])".
# - Change it to "print('012345'[1::2])".
# - Run the corrected program and compare it with the expected output '135'.
#
# **Watch out.** Changing the printed result instead of the instruction that produced the wrong value.

# %%
print('012345'[1::2])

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
#
# **Line 2.** The program prints '[[3, 5]]' and no error appears.
#
# **Why.** Copying just the outer list retains the row references.
#
# **Step by step**
# - The program prints '[[3, 5]]' and no error appears.
# - The cause is on line 2: 'b=a[:]'.
# - Change it to 'b=[row[:] for row in a]'.
# - Run the corrected program and compare it with the expected output '[[3]]'.
#
# **Watch out.** Changing the printed result instead of the instruction that produced the wrong value.

# %%
a=[[3]]
b=[row[:] for row in a]
b[0].append(5)
print(a)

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
#
# **Line 2.** The program prints 'False' and no error appears.
#
# **Why.** A name without parentheses denotes the function itself.
#
# **Step by step**
# - The program prints 'False' and no error appears.
# - The cause is on line 2: "print(label=='A')".
# - Change it to "print(label()=='A')".
# - Run the corrected program and compare it with the expected output 'True'.
#
# **Watch out.** Changing the printed result instead of the instruction that produced the wrong value.

# %%
def label(): return 'A'
print(label()=='A')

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
#
# **Line 2.** Python reports TypeError: bill() takes 1 positional argument but 2 were given
#
# **Why.** Arguments after the bare star must be named.
#
# **Step by step**
# - Python reports TypeError: bill() takes 1 positional argument but 2 were given
# - The cause is on line 2: 'print(bill(4,2))'.
# - Change it to 'print(bill(4,fee=2))'.
# - Run the corrected program and compare it with the expected output '6'.
#
# **Watch out.** Hiding the TypeError with a broad try block instead of removing its cause.

# %%
def bill(x,*,fee): return x+fee
print(bill(4,fee=2))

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
#
# **Line 5.** The program prints '2' and no error appears.
#
# **Why.** Return at function indentation after the loop finishes.
#
# **Step by step**
# - The program prints '2' and no error appears.
# - The cause is on line 5: 'return n'.
# - Change it to 'return n'.
# - Run the corrected program and compare it with the expected output '5'.
#
# **Watch out.** Changing the printed result instead of the instruction that produced the wrong value.

# %%
def total(xs):
    n=0
    for x in xs:
        n+=x
    return n
print(total([2,3]))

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
#
# **Line 4.** Python reports NameError: name 'n' is not defined
#
# **Why.** The nearest binding lives in make rather than the module.
#
# **Step by step**
# - Python reports NameError: name 'n' is not defined
# - The cause is on line 4: 'global n'.
# - Change it to 'nonlocal n'.
# - Run the corrected program and compare it with the expected output '1 2'.
#
# **Watch out.** Hiding the NameError with a broad try block instead of removing its cause.

# %%
def make():
    n=0
    def tick():
        nonlocal n
        n+=1
        return n
    return tick
f=make()
print(f(),f())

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
#
# **Line 2.** Python reports RecursionError: maximum recursion depth exceeded
#
# **Why.** Subtracting two from an odd number skips zero. Cover negative values too.
#
# **Step by step**
# - Python reports RecursionError: maximum recursion depth exceeded
# - The cause is on line 2: 'if n==0: return 0'.
# - Change it to 'if n<=0: return 0'.
# - Run the corrected program and compare it with the expected output '3'.
#
# **Watch out.** Hiding the RecursionError with a broad try block instead of removing its cause.

# %%
def steps(n):
    if n<=0: return 0
    return 1+steps(n-2)
print(steps(5))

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
#
# **Line 4.** The program prints 'B' and no error appears.
#
# **Why.** Write mode truncates immediately. Append sends the next record to the end.
#
# **Step by step**
# - The program prints 'B' and no error appears.
# - The cause is on line 4: "with p.open('w') as f: f.write('B')".
# - Change it to "with p.open('a') as f: f.write('B')".
# - Run the corrected program and compare it with the expected output 'AB'.
#
# **Watch out.** Changing the printed result instead of the instruction that produced the wrong value.

# %%
from pathlib import Path
p=Path('events.txt')
p.write_text('A')
with p.open('a') as f: f.write('B')
print(p.read_text())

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
#
# **Line 2.** The program prints 'general' and no error appears.
#
# **Why.** A parent handler intercepts subclasses, so place the narrower recovery first.
#
# **Step by step**
# - The program prints 'general' and no error appears.
# - The cause is on line 2: "except LookupError: print('general')".
# - Change it to "except KeyError: print('key')".
# - Run the corrected program and compare it with the expected output 'key'.
#
# **Watch out.** Changing the printed result instead of the instruction that produced the wrong value.

# %%
try: print({}['k'])
except KeyError: print('key')
except LookupError: print('general')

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
#
# **Line 1.** Python reports ValueError: invalid literal for int() with base 10: 'bad'
#
# **Why.** A handler cannot intercept an earlier unprotected conversion.
#
# **Step by step**
# - Python reports ValueError: invalid literal for int() with base 10: 'bad'
# - The cause is on line 1: "v=int('bad')".
# - Change it to "try: print(int('bad'))".
# - Run the corrected program and compare it with the expected output 'invalid'.
#
# **Watch out.** Hiding the ValueError with a broad try block instead of removing its cause.

# %%
try: print(int('bad'))
except ValueError: print('invalid')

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
#
# **Line 2.** Python reports AssertionError: 
#
# **Why.** An empty collection is false. The check must express emptiness.
#
# **Step by step**
# - Python reports AssertionError: 
# - The cause is on line 2: 'assert items'.
# - Change it to 'assert not items'.
# - Run the corrected program and compare it with the expected output 'empty'.
#
# **Watch out.** Hiding the AssertionError with a broad try block instead of removing its cause.

# %%
items=[]
assert not items
print('empty')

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
#
# **Line 2.** The program prints 'True' and no error appears.
#
# **Why.** One new instance per customer prevents accidental aliasing.
#
# **Step by step**
# - The program prints 'True' and no error appears.
# - The cause is on line 2: 'a=C(); b=a'.
# - Change it to 'a=C(); b=C()'.
# - Run the corrected program and compare it with the expected output 'False'.
#
# **Watch out.** Changing the printed result instead of the instruction that produced the wrong value.

# %%
class C: pass
a=C(); b=C()
print(a is b)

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
#
# **Line 2.** The program prints '[1]' and no error appears.
#
# **Why.** Class-level lists are shared until an instance attribute replaces them.
#
# **Step by step**
# - The program prints '[1]' and no error appears.
# - The cause is on line 2: 'events=[]'.
# - Change it to 'def __init__(self): self.events=[]'.
# - Run the corrected program and compare it with the expected output '[]'.
#
# **Watch out.** Changing the printed result instead of the instruction that produced the wrong value.

# %%
class Log:
    def __init__(self): self.events=[]
a=Log(); b=Log(); a.events.append(1)
print(b.events)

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
#
# **Line 4.** Python reports TypeError: __init__() should return None, not 'int'
#
# **Why.** An initializer must finish with None. Keep data on the instance.
#
# **Step by step**
# - Python reports TypeError: __init__() should return None, not 'int'
# - The cause is on line 4: 'return x'.
# - Change it to 'return'.
# - Run the corrected program and compare it with the expected output '3'.
#
# **Watch out.** Hiding the TypeError with a broad try block instead of removing its cause.

# %%
class ID:
    def __init__(self,x):
        self.x=x
        return
print(ID(3).x)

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
#
# **Line 3.** Python reports NameError: name 'title' is not defined
#
# **Why.** Method scope does not automatically search the class body for bare names.
#
# **Step by step**
# - Python reports NameError: name 'title' is not defined
# - The cause is on line 3: 'def show(self): return title'.
# - Change it to 'def show(self): return self.title'.
# - Run the corrected program and compare it with the expected output 'Menu'.
#
# **Watch out.** Hiding the NameError with a broad try block instead of removing its cause.

# %%
class Page:
    title='Menu'
    def show(self): return self.title
print(Page().show())

# ## Self-assessment
# - Which task took the longest, and which rule would have helped?
# - Repeat every task you could not finish without looking at the solution, on a different day.
# - Move on when you can solve four out of five tasks unaided.

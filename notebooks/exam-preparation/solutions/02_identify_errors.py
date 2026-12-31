# # Identify errors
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
#
# **Line 1. Syntax error.** Python reports SyntaxError: '(' was never closed
#
# **Why.** A call needs a closing parenthesis before the statement ends.
#
# **Step by step**
# - Python reports SyntaxError: '(' was never closed
# - The cause is on line 1: 'print(12+8'.
# - Change it to 'print(12+8)'.
# - Run the corrected program and compare it with the expected output '20'.
#
# **Watch out.** Editing the line after the fault. Python often reports the point where it became confused, which can be later than the cause.

# %%
print(12+8)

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
#
# **Line 2. Syntax error.** Python reports IndentationError: expected an indented block after 'if' statement on line 1
#
# **Why.** Indent the suite so the parser can associate it with the condition.
#
# **Step by step**
# - Python reports IndentationError: expected an indented block after 'if' statement on line 1
# - The cause is on line 2: "print('accepted')".
# - Change it to "print('accepted')".
# - Run the corrected program and compare it with the expected output 'accepted'.
#
# **Watch out.** Editing the line after the fault. Python often reports the point where it became confused, which can be later than the cause.

# %%
if 4>1:
    print('accepted')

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
#
# **Line 1. Syntax error.** Python reports SyntaxError: expected ':'
#
# **Why.** The colon introduces a function body.
#
# **Step by step**
# - Python reports SyntaxError: expected ':'
# - The cause is on line 1: 'def fee()'.
# - Change it to 'def fee():'.
# - Run the corrected program and compare it with the expected output '7'.
#
# **Watch out.** Editing the line after the fault. Python often reports the point where it became confused, which can be later than the cause.

# %%
def fee():
    return 7
print(fee())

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
#
# **Line 2. Syntax error.** Python reports SyntaxError: invalid syntax. Maybe you meant '==' or ':=' instead of '='?
#
# **Why.** Assignment cannot replace an equality comparison here.
#
# **Step by step**
# - Python reports SyntaxError: invalid syntax. Maybe you meant '==' or ':=' instead of '='?
# - The cause is on line 2: "if pin = 42: print('ok')".
# - Change it to "if pin == 42: print('ok')".
# - Run the corrected program and compare it with the expected output 'ok'.
#
# **Watch out.** Editing the line after the fault. Python often reports the point where it became confused, which can be later than the cause.

# %%
pin=42
if pin == 42: print('ok')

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
#
# **Line 1. Runtime error.** Python reports ValueError: invalid literal for int() with base 10: '3.25'
#
# **Why.** The decimal point requires a real-valued parser.
#
# **Step by step**
# - Python reports ValueError: invalid literal for int() with base 10: '3.25'
# - The cause is on line 1: "print(int('3.25'))".
# - Change it to "print(float('3.25'))".
# - Run the corrected program and compare it with the expected output '3.25'.
#
# **Watch out.** Hiding the ValueError with a broad try block instead of removing its cause.

# %%
print(float('3.25'))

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
#
# **Line 1. Logical error.** The program prints '1\n2\n3' and no error appears.
#
# **Why.** The upper bound is excluded, so include a stop one above the last floor.
#
# **Step by step**
# - The program prints '1\n2\n3' and no error appears.
# - The cause is on line 1: 'for n in range(1,4): print(n)'.
# - Change it to 'for n in range(1,5): print(n)'.
# - Run the corrected program and compare it with the expected output '1\n2\n3\n4'.
#
# **Watch out.** Changing the printed result instead of the instruction that produced the wrong value.

# %%
for n in range(1,5): print(n)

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
#
# **Line 3. Logical error.** The program never finishes.
#
# **Why.** Increasing a positive counter cannot reach a nonpositive guard. Trace two iterations on paper.
#
# **Step by step**
# - The program never finishes.
# - The cause is on line 3: 'n+=1'.
# - Change it to 'n-=1'.
# - Run the corrected program and compare it with the expected output '0'.
#
# **Watch out.** Changing the printed result instead of the instruction that produced the wrong value.

# %%
n=2
while n>0:
    n-=1
print(n)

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
#
# **Line 2. Runtime error.** Python reports IndexError: list index out of range
#
# **Why.** Two entries occupy positions zero and one. A negative index selects the tail.
#
# **Step by step**
# - Python reports IndexError: list index out of range
# - The cause is on line 2: 'print(seats[2])'.
# - Change it to 'print(seats[-1])'.
# - Run the corrected program and compare it with the expected output 'R'.
#
# **Watch out.** Hiding the IndexError with a broad try block instead of removing its cause.

# %%
seats=['L','R']
print(seats[-1])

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
#
# **Line 2. Runtime error.** Python reports KeyError: 'Z'
#
# **Why.** Bracket lookup raises for missing keys. A fallback expresses the empty-stock rule.
#
# **Step by step**
# - Python reports KeyError: 'Z'
# - The cause is on line 2: "print(stock['Z'])".
# - Change it to "print(stock.get('Z',0))".
# - Run the corrected program and compare it with the expected output '0'.
#
# **Watch out.** Hiding the KeyError with a broad try block instead of removing its cause.

# %%
stock={}
print(stock.get('Z',0))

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
#
# **Line 2. Runtime error.** Python reports TypeError: area() missing 1 required positional argument: 'h'
#
# **Why.** The height parameter needs a value of four in this example.
#
# **Step by step**
# - Python reports TypeError: area() missing 1 required positional argument: 'h'
# - The cause is on line 2: 'print(area(3))'.
# - Change it to 'print(area(3,4))'.
# - Run the corrected program and compare it with the expected output '12'.
#
# **Watch out.** Hiding the TypeError with a broad try block instead of removing its cause.

# %%
def area(w,h): return w*h
print(area(3,4))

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
#
# **Line 2. Runtime error.** Python reports TypeError: unsupported operand type(s) for +: 'NoneType' and 'int'
#
# **Why.** A discarded expression leaves the caller with None.
#
# **Step by step**
# - Python reports TypeError: unsupported operand type(s) for +: 'NoneType' and 'int'
# - The cause is on line 2: 'n*2'.
# - Change it to 'return n*2'.
# - Run the corrected program and compare it with the expected output '9'.
#
# **Watch out.** Hiding the TypeError with a broad try block instead of removing its cause.

# %%
def twice(n):
    return n*2
print(twice(4)+1)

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
#
# **Line 3. Runtime error.** Python reports UnboundLocalError: cannot access local variable 'total' where it is not associated with a value
#
# **Why.** Augmented assignment reads a local before binding it unless the module binding is declared.
#
# **Step by step**
# - Python reports UnboundLocalError: cannot access local variable 'total' where it is not associated with a value
# - The cause is on line 3: 'pass'.
# - Change it to 'global total'.
# - Run the corrected program and compare it with the expected output '3'.
#
# **Watch out.** Hiding the UnboundLocalError with a broad try block instead of removing its cause.

# %%
total=1
def add():
    global total
    total+=2
add()
print(total)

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
#
# **Line 2. Runtime error.** Python reports RecursionError: maximum recursion depth exceeded
#
# **Why.** Decreasing alone is insufficient. A base case must return before the next call.
#
# **Step by step**
# - Python reports RecursionError: maximum recursion depth exceeded
# - The cause is on line 2: 'pass'.
# - Change it to 'if n==0: return 0'.
# - Run the corrected program and compare it with the expected output '4'.
#
# **Watch out.** Hiding the RecursionError with a broad try block instead of removing its cause.

# %%
def depth(n):
    if n==0: return 0
    return 1+depth(n-1)
print(depth(4))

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
#
# **Line 2. Runtime error.** Python reports TypeError: Bell.ring() takes 0 positional arguments but 1 was given
#
# **Why.** A bound call supplies its instance as the first argument.
#
# **Step by step**
# - Python reports TypeError: Bell.ring() takes 0 positional arguments but 1 was given
# - The cause is on line 2: "def ring(): return 'ding'".
# - Change it to "def ring(self): return 'ding'".
# - Run the corrected program and compare it with the expected output 'ding'.
#
# **Watch out.** Hiding the TypeError with a broad try block instead of removing its cause.

# %%
class Bell:
    def ring(self): return 'ding'
print(Bell().ring())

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
#
# **Line 2. Runtime error.** Python reports TypeError: Tag() takes no arguments
#
# **Why.** Both sides of the initializer name need double underscores.
#
# **Step by step**
# - Python reports TypeError: Tag() takes no arguments
# - The cause is on line 2: 'def _init_(self,key): self.key=key'.
# - Change it to 'def __init__(self,key): self.key=key'.
# - Run the corrected program and compare it with the expected output 'Q'.
#
# **Watch out.** Hiding the TypeError with a broad try block instead of removing its cause.

# %%
class Tag:
    def __init__(self,key): self.key=key
print(Tag('Q').key)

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
#
# **Line 1. Runtime error.** Python reports FileNotFoundError: [Errno 2] No such file or directory: 'new.txt'
#
# **Why.** Reading a nonexistent file fails. Write mode creates the file for this fresh export.
#
# **Step by step**
# - Python reports FileNotFoundError: [Errno 2] No such file or directory: 'new.txt'
# - The cause is on line 1: "with open('new.txt','r') as f:".
# - Change it to "with open('new.txt','w') as f:".
# - Run the corrected program and compare it with the expected output '3'.
#
# **Watch out.** Hiding the FileNotFoundError with a broad try block instead of removing its cause.

# %%
with open('new.txt','w') as f:
    print(f.write('end'))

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
#
# **Line 2. Runtime error.** Python reports ZeroDivisionError: division by zero
#
# **Why.** The selected handler must match the raised arithmetic exception.
#
# **Step by step**
# - Python reports ZeroDivisionError: division by zero
# - The cause is on line 2: "except ValueError: print('empty')".
# - Change it to "except ZeroDivisionError: print('empty')".
# - Run the corrected program and compare it with the expected output 'empty'.
#
# **Watch out.** Hiding the ZeroDivisionError with a broad try block instead of removing its cause.

# %%
try: print(3/0)
except ZeroDivisionError: print('empty')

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
#
# **Line 2. Runtime error.** Python reports TypeError: object of type 'NoneType' has no len()
#
# **Why.** Append mutates its receiver and returns None. Preserve the list binding.
#
# **Step by step**
# - Python reports TypeError: object of type 'NoneType' has no len()
# - The cause is on line 2: 'q=q.append(3)'.
# - Change it to 'q.append(3)'.
# - Run the corrected program and compare it with the expected output '2'.
#
# **Watch out.** Hiding the TypeError with a broad try block instead of removing its cause.

# %%
q=[2]
q.append(3)
print(len(q))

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
#
# **Line 1. Logical error.** The program prints 'str' and no error appears.
#
# **Why.** A comma constructs the tuple. Parentheses alone only group the string.
#
# **Step by step**
# - The program prints 'str' and no error appears.
# - The cause is on line 1: "t=('tea')".
# - Change it to "t=('tea',)".
# - Run the corrected program and compare it with the expected output 'tuple'.
#
# **Watch out.** Changing the printed result instead of the instruction that produced the wrong value.

# %%
t=('tea',)
print(type(t).__name__)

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
#
# **Line 1. Runtime error.** Python reports AttributeError: 'dict' object has no attribute 'add'
#
# **Why.** Empty braces produce a dictionary which has no add method.
#
# **Step by step**
# - Python reports AttributeError: 'dict' object has no attribute 'add'
# - The cause is on line 1: 'users={}'.
# - Change it to 'users=set()'.
# - Run the corrected program and compare it with the expected output '1'.
#
# **Watch out.** Hiding the AttributeError with a broad try block instead of removing its cause.

# %%
users=set()
users.add('Jo')
print(len(users))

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
#
# **Line 2. Logical error.** The program prints 'B' and no error appears.
#
# **Why.** A nonempty string is truthy. Repeat the comparison or use membership.
#
# **Step by step**
# - The program prints 'B' and no error appears.
# - The cause is on line 2: "print(code=='A' or 'B')".
# - Change it to "print(code=='A' or code=='B')".
# - Run the corrected program and compare it with the expected output 'False'.
#
# **Watch out.** Changing the printed result instead of the instruction that produced the wrong value.

# %%
code='C'
print(code=='A' or code=='B')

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
#
# **Line 2. Logical error.** The program prints 'desk' and no error appears.
#
# **Why.** The transformed text is a new object, so bind it.
#
# **Step by step**
# - The program prints 'desk' and no error appears.
# - The cause is on line 2: 's.upper()'.
# - Change it to 's=s.upper()'.
# - Run the corrected program and compare it with the expected output 'DESK'.
#
# **Watch out.** Changing the printed result instead of the instruction that produced the wrong value.

# %%
s='desk'
s=s.upper()
print(s)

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
#
# **Line 1. Logical error.** The program prints '2' and no error appears.
#
# **Why.** Floor division loses the fractional dirhams needed for a quote.
#
# **Step by step**
# - The program prints '2' and no error appears.
# - The cause is on line 1: 'print(11//4)'.
# - Change it to 'print(11/4)'.
# - Run the corrected program and compare it with the expected output '2.75'.
#
# **Watch out.** Changing the printed result instead of the instruction that produced the wrong value.

# %%
print(11/4)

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
#
# **Line 3. Logical error.** The program prints '1' and no error appears.
#
# **Why.** An assignment to positive one resets the counter instead of accumulating.
#
# **Step by step**
# - The program prints '1' and no error appears.
# - The cause is on line 3: 'n=+1'.
# - Change it to 'n+=1'.
# - Run the corrected program and compare it with the expected output '3'.
#
# **Watch out.** Changing the printed result instead of the instruction that produced the wrong value.

# %%
n=0
for vote in 'aba':
    n+=1
print(n)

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
#
# **Line 3. Logical error.** The program prints '1' and no error appears.
#
# **Why.** The column count is fixed at three. Using the row index produces a triangle.
#
# **Step by step**
# - The program prints '1' and no error appears.
# - The cause is on line 3: 'for col in range(row): total+=1'.
# - Change it to 'for col in range(3): total+=1'.
# - Run the corrected program and compare it with the expected output '6'.
#
# **Watch out.** Changing the printed result instead of the instruction that produced the wrong value.

# %%
total=0
for row in range(2):
    for col in range(3): total+=1
print(total)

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
#
# **Line 2. Logical error.** The program prints '1' and no error appears.
#
# **Why.** A negative entry should skip a single iteration without discarding later sales.
#
# **Step by step**
# - The program prints '1' and no error appears.
# - The cause is on line 2: 'if n<0: break'.
# - Change it to 'if n<0: continue'.
# - Run the corrected program and compare it with the expected output '1\n4'.
#
# **Watch out.** Changing the printed result instead of the instruction that produced the wrong value.

# %%
for n in [1,-2,4]:
    if n<0: continue
    print(n)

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
#
# **Line 1. Logical error.** The program prints '[1, 9]' and no error appears.
#
# **Why.** A nonzero remainder selects odd values. Compare explicitly with zero.
#
# **Step by step**
# - The program prints '[1, 9]' and no error appears.
# - The cause is on line 1: 'print([i*i for i in range(5) if i%2])'.
# - Change it to 'print([i*i for i in range(5) if i%2==0])'.
# - Run the corrected program and compare it with the expected output '[0, 4, 16]'.
#
# **Watch out.** Changing the printed result instead of the instruction that produced the wrong value.

# %%
print([i*i for i in range(5) if i%2==0])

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
#
# **Line 2. Logical error.** The program prints '[]' and no error appears.
#
# **Why.** One assignment aliases the same list, so clearing one clears both.
#
# **Step by step**
# - The program prints '[]' and no error appears.
# - The cause is on line 2: 'b=a'.
# - Change it to 'b=a.copy()'.
# - Run the corrected program and compare it with the expected output '[3]'.
#
# **Watch out.** Changing the printed result instead of the instruction that produced the wrong value.

# %%
a=[3]
b=a.copy()
b.clear()
print(a)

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
#
# **Line 2. Runtime error.** Python reports AssertionError: 
#
# **Why.** The assertion must describe the expected negative sign.
#
# **Step by step**
# - Python reports AssertionError: 
# - The cause is on line 2: 'assert left>0'.
# - Change it to 'assert left<0'.
# - Run the corrected program and compare it with the expected output 'over'.
#
# **Watch out.** Hiding the AssertionError with a broad try block instead of removing its cause.

# %%
left=-4
assert left<0
print('over')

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
#
# **Line 2. Runtime error.** Python reports TypeError: can only concatenate str (not "int") to str
#
# **Why.** String concatenation requires text on both sides.
#
# **Step by step**
# - Python reports TypeError: can only concatenate str (not "int") to str
# - The cause is on line 2: "print('Stock '+units)".
# - Change it to "print('Stock '+str(units))".
# - Run the corrected program and compare it with the expected output 'Stock 6'.
#
# **Watch out.** Hiding the TypeError with a broad try block instead of removing its cause.

# %%
units=6
print('Stock '+str(units))

# ## Self-assessment
# - Which task took the longest, and which rule would have helped?
# - Repeat every task you could not finish without looking at the solution, on a different day.
# - Move on when you can solve four out of five tasks unaided.

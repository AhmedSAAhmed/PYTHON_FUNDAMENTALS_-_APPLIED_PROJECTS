# # Mock examination 1: Python Fundamentals and Control Flow
# **Ahmed Salama | Python Fundamentals & Applied Projects**
#
# Student notebook. Save a copy in Drive before you start.
#
# Files created here are temporary. Download anything you want to keep. Use invented data only.

# ## Learning objectives
# - Complete the paper in 60 minutes.
# - Total: 50 marks.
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
# ### M1-01. What is printed?
# Foundational / 1 marks / about 1 minutes / Arithmetic and logical operators
#
# ```python
# print(20 - 6 // 4)
# ```
#
# A. `19`  
# B. `3`  
# C. `18.5`  
# D. `3.5`  

# %%
answer = ''  # A, B, C or D

# ### M1-02. What is printed?
# Foundational / 1 marks / about 1 minutes / Integers and floats
#
# ```python
# print(type(8 / 2).__name__)
# ```
#
# A. `int`  
# B. `float`  
# C. `str`  
# D. `bool`  

# %%
answer = ''  # A, B, C or D

# ### M1-03. What is printed?
# Foundational / 1 marks / about 1 minutes / Type conversion
#
# ```python
# print(int("7") + int(7.9))
# ```
#
# A. `14.9`  
# B. `15`  
# C. `14`  
# D. `77`  

# %%
answer = ''  # A, B, C or D

# ### M1-04. What is printed?
# Foundational / 1 marks / about 1 minutes / Booleans
#
# ```python
# print(not (4 > 2) or 3 == 3.0)
# ```
#
# A. `False`  
# B. `True`  
# C. `3.0`  
# D. `None`  

# %%
answer = ''  # A, B, C or D

# ### M1-05. What is printed?
# Foundational / 1 marks / about 1 minutes / Strings and string manipulation
#
# ```python
# print("notebook"[4:])
# ```
#
# A. `book`  
# B. `tebook`  
# C. `ebook`  
# D. `ook`  

# %%
answer = ''  # A, B, C or D

# ### M1-06. Which call prints 3.50?
# Foundational / 1 marks / about 1 minutes / Input and output
#
# A. `print(f"{3.5:.2f}")`  
# B. `print(f"{3.5:2}")`  
# C. `print(round(3.5, 2))`  
# D. `print("3.5" + 0)`  

# %%
answer = ''  # A, B, C or D

# ### M1-07. A chain has the tests if mark >= 50, elif mark >= 80 and else. Which branch runs for a mark of 85?
# Foundational / 1 marks / about 1 minutes / If, elif and else statements
#
# A. `The if branch`  
# B. `The elif branch`  
# C. `Both of the first two`  
# D. `The else branch`  

# %%
answer = ''  # A, B, C or D

# ### M1-08. How many numbers are in range(3, 12, 3)?
# Foundational / 1 marks / about 1 minutes / Range
#
# A. `3`  
# B. `4`  
# C. `9`  
# D. `12`  

# %%
answer = ''  # A, B, C or D

# ### M1-09. What does continue do in a for loop?
# Foundational / 1 marks / about 1 minutes / Break and continue
#
# A. `Ends the loop`  
# B. `Moves to the next member`  
# C. `Restarts the loop from the first member`  
# D. `Ends the program`  

# %%
answer = ''  # A, B, C or D

# ### M1-10. How many times is the condition of this loop tested?
# Foundational / 1 marks / about 1 minutes / While loops
#
# ```python
# n = 0
# while n < 3:
#     n += 1
# print(n + 1)
# ```
#
# A. `3`  
# B. `4`  
# C. `5`  
# D. `2`  

# %%
answer = ''  # A, B, C or D

# ## Predict the output (10 marks)
#
# ### M1-11. Whole weeks
# Foundational / 2 marks / about 2 minutes / Arithmetic and logical operators
#
# Write exactly what this program prints.
#
# ```python
# days = 38
# print(days // 7, days % 7, days / 2)
# ```

# %%
# Write your prediction as comments first.
# Then paste the program below and compare.


# ### M1-12. A delivery charge
# Foundational / 2 marks / about 2 minutes / If, elif and else statements
#
# Write exactly what this program prints.
#
# ```python
# total = 150
# if total > 200:
#     fee = 0
# elif total >= 150:
#     fee = 5
# else:
#     fee = 15
# print('fee', fee)
# ```

# %%
# Write your prediction as comments first.
# Then paste the program below and compare.


# ### M1-13. A running word
# Foundational / 2 marks / about 2 minutes / For loops
#
# Write exactly what this program prints.
#
# ```python
# word = ''
# for ch in 'loop':
#     word = ch + word
# print(word)
# ```

# %%
# Write your prediction as comments first.
# Then paste the program below and compare.


# ### M1-14. Skipping and stopping
# Foundational / 2 marks / about 2 minutes / Break and continue
#
# Write exactly what this program prints.
#
# ```python
# for n in range(1, 10):
#     if n % 3 == 0:
#         continue
#     if n > 5:
#         break
#     print(n, end=' ')
# ```

# %%
# Write your prediction as comments first.
# Then paste the program below and compare.


# ### M1-15. A small triangle
# Foundational / 2 marks / about 2 minutes / Nested loops
#
# Write exactly what this program prints.
#
# ```python
# for r in range(3, 0, -1):
#     for c in range(r):
#         print(r, end='')
#     print()
# ```

# %%
# Write your prediction as comments first.
# Then paste the program below and compare.


# ## Error correction (10 marks)
#
# ### M1-16. Print the sum of two typed numbers
# Foundational / 2 marks / about 2 minutes / Input and output
#
# Correct the program. Goal: print the sum of two typed numbers.
#
# ```python
# a = "4"
# b = "5"
# print(a + b)
# ```
#
# Expected output:
#
# ```text
# 9
# ```

# %%
# Corrected program:


# ### M1-17. Give free entry to children under 6 and to visitors aged 65 or more
# Foundational / 2 marks / about 2 minutes / If, elif and else statements
#
# Correct the program. Goal: give free entry to children under 6 and to visitors aged 65 or more.
#
# ```python
# age = 70
# if age < 6 and age >= 65:
#     print("free")
# else:
#     print("pay")
# ```
#
# Expected output:
#
# ```text
# free
# ```

# %%
# Corrected program:


# ### M1-18. Add the numbers from 1 to 5
# Foundational / 2 marks / about 2 minutes / While loops
#
# Correct the program. Goal: add the numbers from 1 to 5.
#
# ```python
# total = 0
# n = 1
# while n < 5:
#     total += n
#     n += 1
# print(total)
# ```
#
# Expected output:
#
# ```text
# 15
# ```

# %%
# Corrected program:


# ### M1-19. Print the even numbers from 2 to 10 on one line
# Foundational / 2 marks / about 2 minutes / Range
#
# Correct the program. Goal: print the even numbers from 2 to 10 on one line.
#
# ```python
# for n in range(2, 10):
#     print(n, end=" ")
# ```
#
# Expected output:
#
# ```text
# 2 4 6 8 10 
# ```

# %%
# Corrected program:


# ### M1-20. Print the first name that starts with M
# Foundational / 2 marks / about 2 minutes / Break and continue
#
# Correct the program. Goal: print the first name that starts with M.
#
# ```python
# for name in ["Lina", "Mona", "Maya"]:
#     if name[0] == "M":
#         print(name)
#         continue
# ```
#
# Expected output:
#
# ```text
# Mona
# ```

# %%
# Corrected program:


# ## Complete the code (10 marks)
#
# ### M1-21. Show how many minutes are left after the whole hours are removed
# Foundational / 2 marks / about 2 minutes / Arithmetic and logical operators
#
# Replace the blank so that the program does this: show how many minutes are left after the whole hours are removed.
#
# ```python
# minutes = 135
# print(____)
# ```
#
# Expected output:
#
# ```text
# 15
# ```

# %%
# Completed program:


# ### M1-22. Print the initials in capitals
# Foundational / 2 marks / about 2 minutes / Strings and string manipulation
#
# Replace the blank so that the program does this: print the initials in capitals.
#
# ```python
# first, last = "lina", "saleh"
# print(____)
# ```
#
# Expected output:
#
# ```text
# LS
# ```

# %%
# Completed program:


# ### M1-23. Halve the number until it is below 5
# Foundational / 2 marks / about 2 minutes / While loops
#
# Replace the blank so that the program does this: halve the number until it is below 5.
#
# ```python
# n = 40
# while n >= 5:
#     ____
# print(n)
# ```
#
# Expected output:
#
# ```text
# 2
# ```

# %%
# Completed program:


# ### M1-24. Print the coordinates of the squares on the edge of a 3 by 3 board, except the centre
# Foundational / 2 marks / about 2 minutes / Nested loops
#
# Replace the blank so that the program does this: print the coordinates of the squares on the edge of a 3 by 3 board, except the centre.
#
# ```python
# for r in range(3):
#     for c in range(3):
#         if ____:
#             print(r, c, end="; ")
# ```
#
# Expected output:
#
# ```text
# 0 0; 0 1; 0 2; 1 0; 1 2; 2 0; 2 1; 2 2; 
# ```

# %%
# Completed program:


# ### M1-25. Count the capital letters
# Foundational / 2 marks / about 2 minutes / For loops
#
# Replace the blank so that the program does this: count the capital letters.
#
# ```python
# count = 0
# for ch in "Think Python 3":
#     if ____:
#         count += 1
# print(count)
# ```
#
# Expected output:
#
# ```text
# 2
# ```

# %%
# Completed program:


# ## Independent programming (10 marks)
#
# ### M1-26. Return the number of whole days a stock lasts when a fixed amount is used each day
# Foundational / 5 marks / about 6 minutes / While loops
#
# Return the number of whole days a stock lasts when a fixed amount is used each day. Return None if the daily use is not positive. A day counts only when there is enough stock for all of it.
#
# Signature: `days_left(stock, daily)`
#
# Argument types in the tests: int, int. Return the result and do not print it.
#
# Sample results:
# - `days_left(10, 3)` returns `3`
# - `days_left(9, 3)` returns `3`

# %%
def days_left(stock, daily):
    pass

# %%
check([
    ('days_left(10, 3)', 3),
    ('days_left(9, 3)', 3),
    ('days_left(0, 4)', 0),
    ('days_left(5, 0)', None),
    ('days_left(7, -1)', None),
    ('days_left(2, 5)', 0),
])

# ### M1-27. Read a list of commands
# Foundational / 5 marks / about 6 minutes / Break and continue
#
# Read a list of commands. up adds 1 to a level that starts at 0. down subtracts 1 but never goes below 0. stop ends the processing. Ignore any other command. Return the final level.
#
# Signature: `level(commands)`
#
# Argument types in the tests: list. Return the result and do not print it.
#
# Sample results:
# - `level(['up', 'up', 'down'])` returns `1`
# - `level(['down', 'up'])` returns `1`

# %%
def level(commands):
    pass

# %%
check([
    ("level(['up', 'up', 'down'])", 1),
    ("level(['down', 'up'])", 1),
    ("level(['up', 'stop', 'up'])", 1),
    ("level(['jump', 'up'])", 1),
    ('level([])', 0),
])

# ## Self-assessment
# - Which task took the longest, and which rule would have helped?
# - Repeat every task you could not finish without looking at the solution, on a different day.
# - Move on when you can solve four out of five tasks unaided.

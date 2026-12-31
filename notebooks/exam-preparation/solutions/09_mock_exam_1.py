# # Mock examination 1: Python Fundamentals and Control Flow
# **Ahmed Salama | Python Fundamentals & Applied Projects**
#
# Solution notebook. Try the student notebook first.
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
#
# **Answer: A.** Floor division comes first and gives 1. Then 20 - 1 is 19.
#
# **Watch out.** Subtracting before dividing.
#
# **Marking**
# - Full marks for the correct option.
# - No marks for more than one choice.
#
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
#
# **Answer: B.** The / operator always produces a float, even when the division is exact.
#
# **Watch out.** Assuming that a whole result has type int.
#
# **Marking**
# - Full marks for the correct option.
# - No marks for more than one choice.
#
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
#
# **Answer: C.** int("7") is 7 and int(7.9) drops the decimal part, giving another 7.
#
# **Watch out.** Rounding 7.9 up to 8.
#
# **Marking**
# - Full marks for the correct option.
# - No marks for more than one choice.
#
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
#
# **Answer: B.** The first part is False. 3 == 3.0 compares the values and is True, so or gives True.
#
# **Watch out.** Thinking that int and float values are never equal.
#
# **Marking**
# - Full marks for the correct option.
# - No marks for more than one choice.
#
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
#
# **Answer: A.** Position 4 holds the letter b. An open slice continues to the end.
#
# **Watch out.** Counting the first letter as position 1.
#
# **Marking**
# - Full marks for the correct option.
# - No marks for more than one choice.
#
# ### M1-06. Which call prints 3.50?
# Foundational / 1 marks / about 1 minutes / Input and output
#
# A. `print(f"{3.5:.2f}")`  
# B. `print(f"{3.5:2}")`  
# C. `print(round(3.5, 2))`  
# D. `print("3.5" + 0)`  
#
# **Answer: A.** The format .2f shows exactly two decimal places. round returns 3.5, which prints without the final zero.
#
# **Watch out.** Expecting round to add zeros to the display.
#
# **Marking**
# - Full marks for the correct option.
# - No marks for more than one choice.
#
# ### M1-07. A chain has the tests if mark >= 50, elif mark >= 80 and else. Which branch runs for a mark of 85?
# Foundational / 1 marks / about 1 minutes / If, elif and else statements
#
# A. `The if branch`  
# B. `The elif branch`  
# C. `Both of the first two`  
# D. `The else branch`  
#
# **Answer: A.** The first true condition wins, and 85 is at least 50. The stricter test should have been written first.
#
# **Watch out.** Expecting Python to pick the closest match.
#
# **Marking**
# - Full marks for the correct option.
# - No marks for more than one choice.
#
# ### M1-08. How many numbers are in range(3, 12, 3)?
# Foundational / 1 marks / about 1 minutes / Range
#
# A. `3`  
# B. `4`  
# C. `9`  
# D. `12`  
#
# **Answer: A.** The members are 3, 6 and 9. The stop value 12 is excluded.
#
# **Watch out.** Counting 12 as a member.
#
# **Marking**
# - Full marks for the correct option.
# - No marks for more than one choice.
#
# ### M1-09. What does continue do in a for loop?
# Foundational / 1 marks / about 1 minutes / Break and continue
#
# A. `Ends the loop`  
# B. `Moves to the next member`  
# C. `Restarts the loop from the first member`  
# D. `Ends the program`  
#
# **Answer: B.** continue skips the rest of the current pass only.
#
# **Watch out.** Confusing continue with break.
#
# **Marking**
# - Full marks for the correct option.
# - No marks for more than one choice.
#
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
#
# **Answer: B.** It is true for 0, 1 and 2 and false for 3. That is four tests, which is also the value printed.
#
# **Watch out.** Forgetting the final test that fails.
#
# **Marking**
# - Full marks for the correct option.
# - No marks for more than one choice.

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
#
# **Expected output**
#
# ```text
# 5 3 19.0
# ```
#
# **Why.** There are 5 whole weeks with 3 days over. The / operator gives a float.
#
# **Step by step**
# - Line 1: days becomes 38.
# - Line 2 prints '5 3 19.0'.
#
# **Watch out.** Writing 19 instead of 19.0.

# %%
days = 38
print(days // 7, days % 7, days / 2)

# **Marking**
# - Full marks for the exact output, including line breaks.
# - When marking by hand, allow half the marks if one line or one value is wrong and the working is correct.
#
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
#
# **Expected output**
#
# ```text
# fee 5
# ```
#
# **Why.** 150 is not above 200. It satisfies the second test because >= includes the boundary.
#
# **Step by step**
# - Line 1: total becomes 150.
# - Line 2: the condition is False.
# - Line 4: the condition is True.
# - Line 5: fee becomes 5.
# - Line 8 prints 'fee 5'.
#
# **Watch out.** Skipping the boundary and choosing 15.

# %%
total = 150
if total > 200:
    fee = 0
elif total >= 150:
    fee = 5
else:
    fee = 15
print('fee', fee)

# **Marking**
# - Full marks for the exact output, including line breaks.
# - When marking by hand, allow half the marks if one line or one value is wrong and the working is correct.
#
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
#
# **Expected output**
#
# ```text
# pool
# ```
#
# **Why.** Each new letter is placed in front of the earlier ones, so the word is reversed.
#
# **Step by step**
# - Line 1: word becomes ''.
# - Line 2: ch becomes 'l'.
# - Line 3: word becomes 'l'.
# - Line 2: ch becomes 'o'.
# - Line 3: word becomes 'ol'.
# - Line 3: word becomes 'ool'.
# - Line 2: ch becomes 'p'.
# - Line 3: word becomes 'pool'.
# - Line 4 prints 'pool'.
#
# **Watch out.** Adding the letters at the end.

# %%
word = ''
for ch in 'loop':
    word = ch + word
print(word)

# **Marking**
# - Full marks for the exact output, including line breaks.
# - When marking by hand, allow half the marks if one line or one value is wrong and the working is correct.
#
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
#
# **Expected output**
#
# ```text
# 1 2 4 5 
# ```
#
# **Why.** 3 is skipped. 1, 2, 4 and 5 are printed. 6 is a multiple of 3, so it is skipped too. 7 stops the loop.
#
# **Step by step**
# - Line 1: n becomes 1.
# - Line 2: the condition is False.
# - Line 4: the condition is False.
# - Line 6 prints '1 '.
# - Line 1: n becomes 2.
# - Line 2: the condition is False.
# - Line 4: the condition is False.
# - Line 6 prints '2 '.
# - Line 1: n becomes 3.
# - Line 2: the condition is True.
# - Line 1: n becomes 4.
# - Line 2: the condition is False.
# - The same pattern continues for 10 more steps.
# - Line 4: the condition is True.
#
# **Watch out.** Stopping at 6. The continue test comes before the break test.

# %%
for n in range(1, 10):
    if n % 3 == 0:
        continue
    if n > 5:
        break
    print(n, end=' ')

# **Marking**
# - Full marks for the exact output, including line breaks.
# - When marking by hand, allow half the marks if one line or one value is wrong and the working is correct.
#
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
#
# **Expected output**
#
# ```text
# 333
# 22
# 1
# ```
#
# **Why.** The outer value counts down from 3. Each row prints the row value that many times.
#
# **Step by step**
# - Line 1: r becomes 3.
# - Line 2: c becomes 0.
# - Line 3 prints '3'.
# - Line 2: c becomes 1.
# - Line 3 prints '3'.
# - Line 2: c becomes 2.
# - Line 3 prints '3'.
# - Line 1: r becomes 2.
# - Line 2: c becomes 0.
# - Line 3 prints '2'.
# - Line 2: c becomes 1.
# - Line 3 prints '2'.
# - The same pattern continues for 2 more steps.
# - Line 3 prints '1'.
#
# **Watch out.** Printing the column value instead of the row value.

# %%
for r in range(3, 0, -1):
    for c in range(r):
        print(r, end='')
    print()

# **Marking**
# - Full marks for the exact output, including line breaks.
# - When marking by hand, allow half the marks if one line or one value is wrong and the working is correct.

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
#
# **Line 3.** The program prints '45' and no error appears.
#
# **Why.** Both values are text, so + joins them. Convert each one before adding.
#
# **Step by step**
# - The program prints '45' and no error appears.
# - The cause is on line 3: 'print(a + b)'.
# - Change it to 'print(int(a) + int(b))'.
# - Run the corrected program and compare it with the expected output '9'.
#
# **Watch out.** Converting the joined result, which gives 45.

# %%
a = "4"
b = "5"
print(int(a) + int(b))

# **Marking**
# - Half the marks for removing the cause of the fault.
# - Half the marks for a program that prints exactly the expected output.
# - Award no marks for printing the answer as a fixed value.
#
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
#
# **Line 2.** The program prints 'pay' and no error appears.
#
# **Why.** No age satisfies both tests at once. Either one is enough, so use or.
#
# **Step by step**
# - The program prints 'pay' and no error appears.
# - The cause is on line 2: 'if age < 6 and age >= 65:'.
# - Change it to 'if age < 6 or age >= 65:'.
# - Run the corrected program and compare it with the expected output 'free'.
#
# **Watch out.** Translating the English word and directly into Python.

# %%
age = 70
if age < 6 or age >= 65:
    print("free")
else:
    print("pay")

# **Marking**
# - Half the marks for removing the cause of the fault.
# - Half the marks for a program that prints exactly the expected output.
# - Award no marks for printing the answer as a fixed value.
#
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
#
# **Line 3.** The program prints '10' and no error appears.
#
# **Why.** The strict test leaves the loop before 5 is added and gives 10.
#
# **Step by step**
# - The program prints '10' and no error appears.
# - The cause is on line 3: 'while n < 5:'.
# - Change it to 'while n <= 5:'.
# - Run the corrected program and compare it with the expected output '15'.
#
# **Watch out.** Changing the starting value instead of the boundary.

# %%
total = 0
n = 1
while n <= 5:
    total += n
    n += 1
print(total)

# **Marking**
# - Half the marks for removing the cause of the fault.
# - Half the marks for a program that prints exactly the expected output.
# - Award no marks for printing the answer as a fixed value.
#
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
#
# **Line 1.** The program prints '2 3 4 5 6 7 8 9 ' and no error appears.
#
# **Why.** Two faults: the step is missing and the stop value excludes 10.
#
# **Step by step**
# - The program prints '2 3 4 5 6 7 8 9 ' and no error appears.
# - The cause is on line 1: 'for n in range(2, 10):'.
# - Change it to 'for n in range(2, 11, 2):'.
# - Run the corrected program and compare it with the expected output '2 4 6 8 10 '.
#
# **Watch out.** Correcting the step and leaving 10 out.

# %%
for n in range(2, 11, 2):
    print(n, end=" ")

# **Marking**
# - Half the marks for removing the cause of the fault.
# - Half the marks for a program that prints exactly the expected output.
# - Award no marks for printing the answer as a fixed value.
#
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
#
# **Line 4.** The program prints 'Mona\nMaya' and no error appears.
#
# **Why.** The search should end at the first match. continue goes on and prints Maya as well.
#
# **Step by step**
# - The program prints 'Mona\nMaya' and no error appears.
# - The cause is on line 4: 'continue'.
# - Change it to 'break'.
# - Run the corrected program and compare it with the expected output 'Mona'.
#
# **Watch out.** Moving the print outside the loop.

# %%
for name in ["Lina", "Mona", "Maya"]:
    if name[0] == "M":
        print(name)
        break

# **Marking**
# - Half the marks for removing the cause of the fault.
# - Half the marks for a program that prints exactly the expected output.
# - Award no marks for printing the answer as a fixed value.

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
#
# **Missing part:** `minutes % 60`
#
# **Why.** The remainder after dividing by 60 is the part that does not fill an hour.
#
# **Step by step**
# - Line 1: minutes becomes 135.
# - Line 2 prints '15'.
#
# **Watch out.** Using //, which gives the number of hours.

# %%
minutes = 135
print(minutes % 60)

# **Marking**
# - Full marks for any code that makes the program behave as described.
# - When marking by hand, allow half the marks for the right idea with one syntax slip.
#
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
#
# **Missing part:** `first[0].upper() + last[0].upper()`
#
# **Why.** Take the first character of each name and convert it before joining.
#
# **Step by step**
# - Line 1: first becomes 'lina'.
# - Line 1: last becomes 'saleh'.
# - Line 2 prints 'LS'.
#
# **Watch out.** Calling upper on the whole name.

# %%
first, last = "lina", "saleh"
print(first[0].upper() + last[0].upper())

# **Marking**
# - Full marks for any code that makes the program behave as described.
# - When marking by hand, allow half the marks for the right idea with one syntax slip.
#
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
#
# **Missing part:** `n = n // 2`
#
# **Why.** The update must make n smaller on every pass: 40, 20, 10, 5, 2.
#
# **Step by step**
# - Line 1: n becomes 40.
# - Line 2: the condition is True.
# - Line 3: n becomes 20.
# - Line 2: the condition is True.
# - Line 3: n becomes 10.
# - Line 2: the condition is True.
# - Line 3: n becomes 5.
# - Line 2: the condition is True.
# - Line 3: n becomes 2.
# - Line 2: the condition is False.
# - Line 4 prints '2'.
#
# **Watch out.** Writing n // 2 without storing the result.

# %%
n = 40
while n >= 5:
    n = n // 2
print(n)

# **Marking**
# - Full marks for any code that makes the program behave as described.
# - When marking by hand, allow half the marks for the right idea with one syntax slip.
#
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
#
# **Missing part:** `(r, c) != (1, 1)`
#
# **Why.** Only the centre has both coordinates equal to 1. Comparing the pair rejects that one square.
#
# **Step by step**
# - Line 1: r becomes 0.
# - Line 2: c becomes 0.
# - Line 3: the condition is True.
# - Line 4 prints '0 0; '.
# - Line 2: c becomes 1.
# - Line 3: the condition is True.
# - Line 4 prints '0 1; '.
# - Line 2: c becomes 2.
# - Line 3: the condition is True.
# - Line 4 prints '0 2; '.
# - Line 1: r becomes 1.
# - Line 2: c becomes 0.
# - The same pattern continues for 16 more steps.
# - Line 4 prints '2 2; '.
#
# **Watch out.** Writing r != 1 and c != 1, which keeps the corners only.

# %%
for r in range(3):
    for c in range(3):
        if (r, c) != (1, 1):
            print(r, c, end="; ")

# **Marking**
# - Full marks for any code that makes the program behave as described.
# - When marking by hand, allow half the marks for the right idea with one syntax slip.
#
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
#
# **Missing part:** `ch.isupper()`
#
# **Why.** isupper is True only for capital letters. Spaces and digits give False.
#
# **Step by step**
# - Line 1: count becomes 0.
# - Line 2: ch becomes 'T'.
# - Line 3: the condition is True.
# - Line 4: count becomes 1.
# - Line 2: ch becomes 'h'.
# - Line 3: the condition is False.
# - Line 2: ch becomes 'i'.
# - Line 3: the condition is False.
# - Line 2: ch becomes 'n'.
# - Line 3: the condition is False.
# - Line 2: ch becomes 'k'.
# - Line 3: the condition is False.
# - The same pattern continues for 19 more steps.
# - Line 5 prints '2'.
#
# **Watch out.** Comparing ch with ch.upper(), which is also true for spaces and digits.

# %%
count = 0
for ch in "Think Python 3":
    if ch.isupper():
        count += 1
print(count)

# **Marking**
# - Full marks for any code that makes the program behave as described.
# - When marking by hand, allow half the marks for the right idea with one syntax slip.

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
    if daily <= 0:
        return None
    days = 0
    while stock >= daily:
        stock -= daily
        days += 1
    return days

# **Why it works.** Reject an impossible daily use first. Then remove one day at a time while a whole day can be supplied.
#
# **Steps for the first case**
# - Check the first case: days_left(10, 3).
# - Call days_left() with stock = 10, daily = 3.
# - Line 2: the condition is False.
# - Line 4: days becomes 0.
# - Line 5: the condition is True.
# - Line 6: stock becomes 7.
# - Line 7: days becomes 1.
# - Line 5: the condition is True.
# - Line 6: stock becomes 4.
# - Line 7: days becomes 2.
# - The same pattern continues for 4 more steps.
# - days_left() returns 3.
#
# **Watch out.** Letting the stock become negative and counting an incomplete day.

# %%
assert days_left(10, 3) == 3
assert days_left(9, 3) == 3
assert days_left(0, 4) == 0
assert days_left(5, 0) == None
assert days_left(7, -1) == None
assert days_left(2, 5) == 0
print('All 6 tests passed')

# **Marking**
# - Marks are shared equally between the test cases.
# - When marking by hand, allow up to a third for a correct plan that does not run.
# - Deduct one mark for printing the result instead of returning it.
#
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
    n = 0
    for c in commands:
        if c == 'stop':
            break
        if c == 'up':
            n += 1
        elif c == 'down' and n > 0:
            n -= 1
    return n

# **Why it works.** Handle stop first. The test n > 0 keeps the level at zero, and unknown commands match no branch.
#
# **Steps for the first case**
# - Check the first case: level(['up', 'up', 'down']).
# - Call level() with commands = ['up', 'up', 'down'].
# - Line 2: n becomes 0.
# - Line 3: c becomes 'up'.
# - Line 4: the condition is False.
# - Line 6: the condition is True.
# - Line 7: n becomes 1.
# - Line 4: the condition is False.
# - Line 6: the condition is True.
# - Line 7: n becomes 2.
# - The same pattern continues for 5 more steps.
# - level() returns 1.
#
# **Watch out.** Applying max only at the end, which gives the wrong level after a later up.

# %%
assert level(['up', 'up', 'down']) == 1
assert level(['down', 'up']) == 1
assert level(['up', 'stop', 'up']) == 1
assert level(['jump', 'up']) == 1
assert level([]) == 0
print('All 5 tests passed')

# **Marking**
# - Marks are shared equally between the test cases.
# - When marking by hand, allow up to a third for a correct plan that does not run.
# - Deduct one mark for printing the result instead of returning it.

# ## Self-assessment
# - Which task took the longest, and which rule would have helped?
# - Repeat every task you could not finish without looking at the solution, on a different day.
# - Move on when you can solve four out of five tasks unaided.

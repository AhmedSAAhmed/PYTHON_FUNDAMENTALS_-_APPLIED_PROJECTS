# # Git and clean code
# **Ahmed Salama | Python Fundamentals & Applied Projects**
#
# Solution notebook. Try the student notebook first.
#
# Files created here are temporary. Download anything you want to keep. Use invented data only.

# ## Learning objectives
# - Save versions of a project.
# - Write code that others can read.

# ## Git and GitHub basics
#
# ### In a nutshell
#
# Git saves versions of your project, so you can always go back. GitHub is a website that keeps a copy online and shows your work to others.
#
# ### Think of it like this
#
# In a video game you save before a difficult level. If you lose, you go back to the save. A commit is a save point for your code. GitHub is the safe place where your saves are stored.
#
# ### Set it up once
#
# Download Git from [git-scm.com](https://git-scm.com/downloads). Then tell it who you are.
#
# In the terminal:
#
# ```text
# git --version
# git config --global user.name "Your Name"
# git config --global user.email "you@example.com"
# ```
#
# This address becomes public when you publish your work. GitHub can give you a private one, under Settings and then Emails.
#
# ### Save your first version
#
# In the terminal:
#
# ```text
# cd python-course
# git init -b main
# git status --short
# git add .
# git commit -m "Add budget program"
# ```
#
# You should see something like this:
#
# ```text
# [main (root-commit) f4fa102] Add budget program
# ```
#
# - `git init` starts watching this folder.
# - `git add .` chooses what goes into the next save.
# - `git commit` makes the save, with a short message for your future self.
#
# ### See your history
#
# In the terminal:
#
# ```text
# git log --oneline
# ```
#
# You should see something like this:
#
# ```text
# da4ced7 Show the amount spent
# f4fa102 Add budget program
# ```
#
# `git diff` shows what you changed since the last save. `git restore budget.py` throws away unsaved changes in one file, so use it with care.
#
# ### Practise in Google Colab
#
# This makes a small project and saves it twice. Nothing leaves the notebook.

# !git init -q -b main demo
# %cd demo
# !git config user.name "Student"
# !git config user.email "student@example.com"
# !echo 'print("Budget: 500")' > budget.py
# !git add .
# !git commit -q -m "Add budget program"
# !echo 'print("Spent: 200")' >> budget.py
# !git commit -q -am "Show the amount spent"
# !git log --oneline
# %cd ..

# ### Leave some things out
#
# Create a file called `.gitignore` before your first save, with these lines:
#
# Example:
#
# ```text
# .venv/
# __pycache__/
# .env
# ```
#
# Never save passwords or secret keys. Once they are online, treat them as stolen, even if you delete them a minute later.
#
# ### Put it on GitHub
#
# Create an empty repository on [github.com](https://github.com/). Then connect your folder and send your work.
#
# In the terminal:
#
# ```text
# git remote add origin https://github.com/YOUR-NAME/python-course.git
# git push -u origin main
# ```
#
# After that, a normal day is three commands: `git add .`, `git commit -m "..."` and `git push`.
#
# ### Build a portfolio
#
# Your two course projects are a good start. Add a `README.md` that says what the program does, how to run it, and what you learned.
#
# **Common mistake.** Writing messages such as "update" or "fix". In a month you will not know what changed. Write what the change does.

# ## Clean code that others can read
#
# ### In a nutshell
#
# Code is read far more often than it is written. Good names and tidy spacing cost nothing and save hours.
#
# ### Think of it like this
#
# A tidy kitchen and a messy one can produce the same meal. Only in one of them can somebody else find the salt.
#
# ### Before and after

# %%
def f(x,y):
    z=x*y
    if z>100: return z-z*0.1
    return z
print(f(20,6))

# %%
DISCOUNT = 0.1
DISCOUNT_FROM = 100


def total_price(price, count):
    """Return the total, with a discount on large orders."""
    total = price * count
    if total > DISCOUNT_FROM:
        return total - total * DISCOUNT
    return total


print(total_price(20, 6))

# Both print 108.0. Only the second one tells you why.
#
# ### The rules people expect
#
# They come from a guide called PEP 8.
#
# - Variables and functions: `small_words_with_lines`.
# - Classes: `EachWordCapital`.
# - Values that never change: `ALL_CAPITALS`.
# - Four spaces for each level. Do not mix in tabs.
# - Spaces around `=` and other operators: `total = price * count`.
# - One job for each function.
#
# ### Comments explain why
#
# Example:
#
# ```text
# count = count + 1  # add one to count        <- says nothing new
# count = count + 1  # the first row is a header  <- useful
# ```
#
# ### Let a tool do the boring part
#
# Windows:
#
# ```text
# python -m pip install ruff
# python -m ruff format .
# python -m ruff check .
# ```
#
# Mac:
#
# ```text
# python3 -m pip install ruff
# python3 -m ruff format .
# python3 -m ruff check .
# ```
#
# `format` fixes the spacing in your files. `check` points out likely mistakes, such as an import you never use. Save a version with Git first, so you can see what it changed.
#
# **Common mistake.** Renaming everything at once in a program that works. Change one name, run it, and continue.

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

# ### T25. Put these in the right order for a normal day.
# Foundational / 3 marks / about 5 minutes / Input and output
#
# A. `git push, git add, git commit`  
# B. `git commit, git push, git add`  
# C. `git push, git commit, git add`  
# D. `git add, git commit, git push`  
#
# **Answer: D.** Choose the changes, save them on your computer, and then send them to GitHub.
#
# **Watch out.** Pushing before there is anything saved.
#
# ### T26. Which of these should go into .gitignore?
# Foundational / 3 marks / about 5 minutes / Input and output
#
# A. `Your test files`  
# B. `.venv/ and .env`  
# C. `README.md`  
# D. `budget.py`  
#
# **Answer: B.** The environment is large and can be rebuilt. The .env file often holds secret keys.
#
# **Watch out.** Publishing secret keys by accident.
#
# ### T27. A good commit message is not empty, has at most 50 characters and does not end with a full stop
# Foundational / 3 marks / about 5 minutes / Strings and string manipulation
#
# A good commit message is not empty, has at most 50 characters and does not end with a full stop. Return True or False. Ignore spaces at both ends.
#
# Signature: `good_message(text)`
#
# Argument types in the tests: str. Return the result and do not print it.
#
# Sample results:
# - `good_message('Add budget report')` returns `True`
# - `good_message('')` returns `False`

# %%
def good_message(text):
    text = text.strip()
    return 0 < len(text) <= 50 and (not text.endswith('.'))

# **Why it works.** Clean the text once. The three rules are joined with and, so all of them must hold.
#
# **Steps for the first case**
# - Check the first case: good_message('Add budget report').
# - Call good_message() with text = 'Add budget report'.
# - good_message() returns True.
#
# **Watch out.** Counting the spaces at the ends.

# %%
assert good_message('Add budget report') == True
assert good_message('') == False
assert good_message('Fix total.') == False
assert good_message('   ') == False
assert good_message('x') == True
print('All 5 tests passed')

# ### T28. Which function name follows the usual Python style?
# Foundational / 3 marks / about 5 minutes / Defining and calling functions
#
# A. `TotalPrice`  
# B. `totalprice1`  
# C. `TOTAL-PRICE`  
# D. `total_price`  
#
# **Answer: D.** Functions use small letters with an underscore between words. A minus sign is not allowed in a name.
#
# **Watch out.** Using the style of classes for functions.
#
# ### T29. Turn a normal phrase into a Python variable name: small letters, with one underscore between words
# Foundational / 3 marks / about 5 minutes / Strings and string manipulation
#
# Turn a normal phrase into a Python variable name: small letters, with one underscore between words. Ignore extra spaces.
#
# Signature: `variable_name(phrase)`
#
# Argument types in the tests: str. Return the result and do not print it.
#
# Sample results:
# - `variable_name('Total Price')` returns `'total_price'`
# - `variable_name('  Student   Mark ')` returns `'student_mark'`

# %%
def variable_name(phrase):
    return '_'.join(phrase.lower().split())

# **Why it works.** split without an argument removes all the extra spaces, and join puts one underscore between the words.
#
# **Steps for the first case**
# - Check the first case: variable_name('Total Price').
# - Call variable_name() with phrase = 'Total Price'.
# - variable_name() returns 'total_price'.
#
# **Watch out.** Using replace(' ', '_'), which leaves several underscores.

# %%
assert variable_name('Total Price') == 'total_price'
assert variable_name('  Student   Mark ') == 'student_mark'
assert variable_name('age') == 'age'
assert variable_name('') == ''
print('All 4 tests passed')

# ### T30. Give the function a default count, so that both calls work
# Foundational / 3 marks / about 5 minutes / Defining and calling functions
#
# Correct the program. Goal: give the function a default count, so that both calls work.
#
# ```python
# def total(price, count):
#     return price * count
# print(total(5), total(5, 3))
# ```
#
# Expected output:
#
# ```text
# 5 15
# ```
#
# **Line 1.** Python reports TypeError: total() missing 1 required positional argument: 'count'
#
# **Why.** A default value lets the caller leave the count out.
#
# **Step by step**
# - Python reports TypeError: total() missing 1 required positional argument: 'count'
# - The cause is on line 1: 'def total(price, count):'.
# - Change it to 'def total(price, count=1):'.
# - Run the corrected program and compare it with the expected output '5 15'.
#
# **Watch out.** Writing two almost identical functions.

# %%
def total(price, count=1):
    return price * count
print(total(5), total(5, 3))

# ## Quick checks
# - What is the difference between `commit` and `push`? **A commit saves on your own computer. A push sends your saves to GitHub.**
# - Which name is better for a list of student marks: `l`, `data` or `marks`? **`marks`. It says what is inside. A single `l` is also easy to confuse with the number 1.**

# ## Self-assessment
# - Which task took the longest, and which rule would have helped?
# - Repeat every task you could not finish without looking at the solution, on a different day.
# - Move on when you can solve four out of five tasks unaided.

# # Packages and virtual environments
# **Ahmed Salama | Python Fundamentals & Applied Projects**
#
# Solution notebook. Try the student notebook first.
#
# Files created here are temporary. Download anything you want to keep. Use invented data only.

# ## Learning objectives
# - Use the standard library.
# - Install a package safely.
# - Keep each project in its own environment.
# - Solve common setup problems.

# ## Tools that come with Python
#
# ### In a nutshell
#
# Python arrives with a large box of ready-made tools called the standard library. You only need `import`. There is nothing to install.
#
# ### Think of it like this
#
# A new phone already has a calculator, a clock and a camera. Look there first, before you visit the app store.

# %%
import random
import math

random.seed(7)
print(random.randint(1, 6))
print(random.choice(["tea", "coffee", "juice"]))
print(math.sqrt(81), math.ceil(4.2))

# `random.seed(7)` makes the same random choices come out each time. Use it when you test, and remove it for a real game.
#
# ### Three ways to import

# %%
import math
from math import sqrt
import statistics as st

print(math.sqrt(9))
print(sqrt(9))
print(st.mean([80, 90, 100]))

# The first way is the clearest, because the reader sees where `sqrt` comes from.
#
# ### Tools worth knowing
#
# - `random`: dice, shuffling, random choices.
# - `math`: roots, rounding up and down, pi.
# - `statistics`: mean and median.
# - `datetime`: dates and times.
# - `pathlib` and `os`: files, folders and the computer itself.
# - `csv` and `json`: data files.
# - `collections`: `Counter`, `deque` and `defaultdict`.
#
# ### Your own file is a module too
#
# Save a function in `prices.py`, and another file in the same folder can use it.
#
# Example:
#
# ```text
# # prices.py
# def add_tax(price):
#     return round(price * 1.05, 2)
#
# if __name__ == "__main__":
#     print(add_tax(100))
# ```
#
# Example:
#
# ```text
# # shop.py
# from prices import add_tax
# print(add_tax(40))
# ```
#
# The last part of `prices.py` runs only when you start that file yourself. It stays quiet when `shop.py` imports it.
#
# ### Ask Python for help

# %%
import math
print(math.gcd.__doc__)

# In the terminal, `help(math)` shows everything in a module. Press `q` to leave.
#
# **Common mistake.** Naming your own file `random.py` or `math.py`. Python then imports your file and not the real module.

# ## pip and packages
#
# ### In a nutshell
#
# A package is code that somebody else wrote and shared. `pip` downloads it for you from a website called PyPI.
#
# ### Think of it like this
#
# PyPI is the app store for Python, and `pip` is the install button. The words library and package are used for the same thing in everyday talk.
#
# ### Install, look, update, remove
#
# Windows:
#
# ```text
# python -m pip install requests
# python -m pip list
# python -m pip show requests
# python -m pip install --upgrade requests
# python -m pip uninstall requests
# ```
#
# Mac:
#
# ```text
# python3 -m pip install requests
# python3 -m pip list
# python3 -m pip show requests
# python3 -m pip install --upgrade requests
# python3 -m pip uninstall requests
# ```
#
# Many websites write only `pip install requests`. The longer form is safer, because it installs into the same Python that runs your program.
#
# ### In Google Colab
#
# Put a percent sign in front. Many popular packages are already there.

# %pip install rich

# ### Is this package safe?
#
# Anyone can publish on PyPI, so check before you install.
#
# - Copy the name from the official documentation. A wrong letter can lead you to a fake package.
# - Open its page on [pypi.org](https://pypi.org/). Look for recent releases and a link to its source code.
# - Be suspicious of a package that a stranger or an AI recommends and that you cannot find elsewhere.
#
# ### The install name can differ from the import name
#
# - `pip install beautifulsoup4`, then `import bs4`
# - `pip install pillow`, then `import PIL`
# - `pip install scikit-learn`, then `import sklearn`
#
# **Common mistake.** Typing `pip install` after `>>>`. It is a terminal command and not Python code, so you get a SyntaxError. Type `exit()` first.

# ## Virtual environments
#
# ### In a nutshell
#
# A virtual environment is a private box of packages for one project. What you install there does not affect your other projects.
#
# ### Think of it like this
#
# You would not keep the ingredients of every meal in one pot. Each project gets its own pot. If one goes wrong, throw it away and start again, and the others are safe.
#
# ### Four steps for every new project
#
# Windows:
#
# ```text
# cd python-course
# python -m venv .venv
# .venv\Scripts\Activate.ps1
# python -m pip install requests
# ```
#
# Mac:
#
# ```text
# cd python-course
# python3 -m venv .venv
# source .venv/bin/activate
# python -m pip install requests
# ```
#
# After the third step, `(.venv)` appears at the start of the line. It tells you that the box is open. Type `deactivate` to close it.
#
# ### If Windows refuses to activate
#
# You may see a message that running scripts is disabled on this system. Allow scripts for your own account, once:
#
# Windows:
#
# ```text
# Set-ExecutionPolicy -Scope CurrentUser RemoteSigned
# ```
#
# On a computer that belongs to a school or company, ask before changing this. In the older Command Prompt, use `.venv\Scripts\activate.bat`, which does not need it.
#
# ### Tell your IDE
#
# In VS Code or Antigravity IDE, choose Python: Select Interpreter and pick the one with `.venv` in its name.
#
# ### Share the list, not the box
#
# In the terminal:
#
# ```text
# python -m pip freeze > requirements.txt
# python -m pip install -r requirements.txt
# ```
#
# The first command writes the names and versions of your packages to a file. A friend uses the second one to install the same packages. Never send the `.venv` folder itself. It is large and will not work on another computer.
#
# **Common mistake.** Forgetting to activate the environment. Look for `(.venv)` before you install anything.

# ## "It does not work": setup problems
#
# ### In a nutshell
#
# Most setup problems come from three questions. Which Python is running? Which folder am I in? Is my environment active?
#
# ### Think of it like this
#
# When a lamp does not light up, you check the plug and the switch before you open the wall. Start with the simple checks here too.
#
# ### Three checks that solve most problems
#
# Windows:
#
# ```text
# python --version
# pwd
# python -c "import sys; print(sys.executable)"
# ```
#
# Mac:
#
# ```text
# python3 --version
# pwd
# python3 -c "import sys; print(sys.executable)"
# ```
#
# The last one prints the exact Python that is running. Inside an environment, its path contains `.venv`.
#
# ### Match the message
#
# **python is not recognized**, or the Microsoft Store opens. Python is not installed, or the terminal cannot find it. Open a new terminal. If that does not help, open Manage app execution aliases from the Start menu and switch on the entry for Python.
#
# **can't open file: No such file or directory.** You are in the wrong folder. Type `ls` and look for your file.
#
# **ModuleNotFoundError: No module named 'pandas'.** The package is not in the Python you are using. Activate your environment and run `python -m pip install pandas`.
#
# **No matching distribution found.** The package name is misspelled, or it does not support your Python version yet. Check the name on PyPI.
#
# **running scripts is disabled on this system.** See the lesson on virtual environments.
#
# **SyntaxError after `>>>`.** You typed a terminal command inside Python. Type `exit()`.
#
# **Nothing happens and the cursor blinks.** Your program may be waiting for `input()`. Type something and press Enter. If it is stuck in a loop, press Ctrl and C.
#
# ### Ask for help in a way that gets an answer
#
# - What did you type?
# - What did you expect?
# - What happened? Copy the full message as text.
# - Which system and which Python version do you have?
#
# **Common mistake.** Installing Python again and again. You then have several versions, which makes the problem worse. Find out which one is running first.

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

# ### T10. Three ways to import
# Foundational / 3 marks / about 5 minutes / Defining and calling functions
#
# Write exactly what this program prints.
#
# ```python
# import math
# from math import floor
# print(math.ceil(2.1), floor(2.9))
# ```
#
# **Expected output**
#
# ```text
# 3 2
# ```
#
# **Why.** ceil goes up to the next whole number and floor goes down.
#
# **Step by step**
# - Line 2: floor becomes <built-in function floor>.
# - Line 3 prints '3 2'.
#
# **Watch out.** Rounding 2.9 to 3 with floor.

# %%
import math
from math import floor
print(math.ceil(2.1), floor(2.9))

# ### T11. Return the median of a list of numbers, using a module that comes with Python
# Foundational / 3 marks / about 5 minutes / Defining and calling functions
#
# Return the median of a list of numbers, using a module that comes with Python. Return None for an empty list.
#
# Signature: `middle(numbers)`
#
# Argument types in the tests: list. Return the result and do not print it.
#
# Sample results:
# - `middle([3, 1, 2])` returns `2`
# - `middle([4, 1, 3, 2])` returns `2.5`

# %%
def middle(numbers):
    import statistics
    if not numbers:
        return None
    return statistics.median(numbers)

# **Why it works.** statistics.median sorts for you and handles an even number of values.
#
# **Steps for the first case**
# - Check the first case: middle([3, 1, 2]).
# - Call middle() with numbers = [3, 1, 2].
# - Line 3: the condition is False.
# - middle() returns 2.
#
# **Watch out.** Writing a long solution before looking in the standard library.

# %%
assert middle([3, 1, 2]) == 2
assert middle([4, 1, 3, 2]) == 2.5
assert middle([]) == None
assert middle([7]) == 7
print('All 4 tests passed')

# ### T12. Why should you not call your own file random.py?
# Foundational / 3 marks / about 5 minutes / Defining and calling functions
#
# A. `Python files may not contain that word`  
# B. `It makes the program slower`  
# C. `The file would run by itself`  
# D. `import random would load your file and not Python's module`  
#
# **Answer: D.** Python looks in your own folder first.
#
# **Watch out.** Naming a practice file after the module it practises.
#
# ### T13. What does python -m pip install requests do?
# Foundational / 3 marks / about 5 minutes / Input and output
#
# A. `Downloads the package from PyPI for the Python that runs your code`  
# B. `Updates Windows`  
# C. `Creates a file called requests.py in your folder`  
# D. `Runs a program named requests`  
#
# **Answer: A.** The -m option starts pip with that same Python, so the package ends up in the right place.
#
# **Watch out.** Using a plain pip that belongs to another version.
#
# ### T14. You ran pip install beautifulsoup4. How do you import it?
# Foundational / 3 marks / about 5 minutes / Input and output
#
# A. `import pip`  
# B. `import soup`  
# C. `import bs4`  
# D. `import beautifulsoup4`  
#
# **Answer: C.** The install name and the import name can be different. The documentation of the package shows both.
#
# **Watch out.** Guessing that the names are always equal.
#
# ### T15. Which sign should make you stop before installing a package?
# Foundational / 3 marks / about 5 minutes / Input and output
#
# A. `It has recent releases`  
# B. `Its source code is public`  
# C. `The name is one letter different from a famous one`  
# D. `It has clear documentation`  
#
# **Answer: C.** Fake packages often copy a popular name with a small spelling change.
#
# **Watch out.** Installing first and checking later.
#
# ### T16. How do you know that your virtual environment is active?
# Foundational / 3 marks / about 5 minutes / Input and output
#
# A. `(.venv) appears at the start of the line`  
# B. `The screen turns green`  
# C. `Python closes`  
# D. `A new file called active is created`  
#
# **Answer: A.** The name of the environment is shown before the folder.
#
# **Watch out.** Installing packages without looking.
#
# ### T17. What should you send to a friend who wants to run your project?
# Foundational / 3 marks / about 5 minutes / Input and output
#
# A. `The .venv folder`  
# B. `Your whole computer folder`  
# C. `Only the name of the packages`  
# D. `The code and requirements.txt`  
#
# **Answer: D.** Your friend creates a new environment and installs the same versions from the list.
#
# **Watch out.** Copying .venv, which does not work on another computer.
#
# ### T18. A requirements file has one package on each line, such as requests==2.34.2
# Intermediate / 4 marks / about 8 minutes / Strings and string manipulation
#
# A requirements file has one package on each line, such as requests==2.34.2. Return the package names only. Ignore blank lines and lines that start with #.
#
# Signature: `package_names(text)`
#
# Argument types in the tests: str. Return the result and do not print it.
#
# Sample results:
# - `package_names('requests==2.34.2\npandas==3.1.2')` returns `['requests', 'pandas']`
# - `package_names('')` returns `[]`

# %%
def package_names(text):
    names = []
    for line in text.splitlines():
        line = line.strip()
        if line and (not line.startswith('#')):
            names.append(line.split('==')[0])
    return names

# **Why it works.** Clean the line first, skip what is not a package, and keep the part before the two equals signs.
#
# **Steps for the first case**
# - Check the first case: package_names('requests==2.34.2\npandas==3.1.2').
# - Call package_names() with text = 'requests==2.34.2\npandas==3.1.2'.
# - Line 2: names becomes [].
# - Line 3: line becomes 'requests==2.34.2'.
# - Line 5: the condition is True.
# - Line 6: names becomes ['requests'].
# - Line 3: line becomes 'pandas==3.1.2'.
# - Line 5: the condition is True.
# - Line 6: names becomes ['requests', 'pandas'].
# - package_names() returns ['requests', 'pandas'].
#
# **Watch out.** Splitting a blank line, which adds an empty name.

# %%
assert package_names('requests==2.34.2\npandas==3.1.2') == ['requests', 'pandas']
assert package_names('') == []
assert package_names('# tools\n\nrich==15.0.0') == ['rich']
assert package_names('numpy') == ['numpy']
print('All 4 tests passed')

# ### T22. You see: ModuleNotFoundError: No module named 'pandas'. What is the best first step?
# Foundational / 3 marks / about 5 minutes / Debugging
#
# A. `Rename your file to pandas.py`  
# B. `Restart the internet`  
# C. `Activate your environment and install pandas with python -m pip`  
# D. `Install Python again`  
#
# **Answer: C.** The package is missing from the Python that is running.
#
# **Watch out.** Creating a file named pandas.py, which hides the real package later.
#
# ### T23. Return a short piece of advice for a message
# Foundational / 3 marks / about 5 minutes / Debugging
#
# Return a short piece of advice for a message. If it contains 'No module named', return 'install'. If it contains 'No such file', return 'folder'. If it contains 'not recognized', return 'path'. Otherwise return 'read'. Ignore capital letters.
#
# Signature: `advice(message)`
#
# Argument types in the tests: str. Return the result and do not print it.
#
# Sample results:
# - `advice("No module named 'x'")` returns `'install'`
# - `advice('NO SUCH FILE or directory')` returns `'folder'`

# %%
def advice(message):
    text = message.lower()
    for part, tip in (('no module named', 'install'), ('no such file', 'folder'), ('not recognized', 'path')):
        if part in text:
            return tip
    return 'read'

# **Why it works.** Make the message small once and compare with small text. The last line covers everything else.
#
# **Steps for the first case**
# - Check the first case: advice("No module named 'x'").
# - Call advice() with message = "No module named 'x'".
# - Line 2: text becomes "no module named 'x'".
# - Line 3: part becomes 'no module named'.
# - Line 3: tip becomes 'install'.
# - Line 4: the condition is True.
# - advice() returns 'install'.
#
# **Watch out.** Comparing the whole message with ==.

# %%
assert advice("No module named 'x'") == 'install'
assert advice('NO SUCH FILE or directory') == 'folder'
assert advice('python is not recognized') == 'path'
assert advice('ZeroDivisionError') == 'read'
print('All 4 tests passed')

# ### T24. Your program prints nothing and the cursor is blinking. What is a likely reason?
# Foundational / 3 marks / about 5 minutes / Debugging
#
# A. `It is waiting for input()`  
# B. `Python has been removed`  
# C. `The file is empty for ever`  
# D. `The screen is broken`  
#
# **Answer: A.** input() waits quietly if it has no message. Type something and press Enter.
#
# **Watch out.** Closing the terminal at once.

# ## Quick checks
# - Do you need the internet to use `import random`? **No. It was installed together with Python.**
# - You installed a package, but `import` says No module named. What is the likely reason? **It went into a different Python version. Install it again with `python -m pip install`, using the same `python` that runs your file.**
# - Can you delete the `.venv` folder? **Yes. Your own code is not in it. Create it again and install from `requirements.txt`.**
# - A program works for your friend but gives ModuleNotFoundError for you. What is different? **Your friend has the package installed and you do not. Ask for the `requirements.txt` file.**

# ## Self-assessment
# - Which task took the longest, and which rule would have helped?
# - Repeat every task you could not finish without looking at the solution, on a different day.
# - Move on when you can solve four out of five tasks unaided.

# # Install Python and use the command line
# **Ahmed Salama | Python Fundamentals & Applied Projects**
#
# Solution notebook. Try the student notebook first.
#
# Files created here are temporary. Download anything you want to keep. Use invented data only.

# ## Learning objectives
# - Check your Python installation.
# - Move between folders and run a program.
# - Choose and set up an IDE.

# ## Installing Python properly
#
# ### In a nutshell
#
# Python is a program that reads your code and carries it out. Install it once, check that it answers, and you are ready.
#
# ### Think of it like this
#
# Your code is a recipe. Python is the cook. The recipe does nothing until there is a cook in the kitchen.
#
# ### Install it on Windows
#
# - Open [python.org/downloads](https://www.python.org/downloads/) or search for Python install manager in the Microsoft Store.
# - Install the Python install manager. It is the method that the Python documentation recommends today.
# - Open a new terminal and type `python`. If no version is installed yet, the manager downloads the latest one.
#
# Older videos tell you to tick a box named Add Python to PATH. That belongs to the older installer, which is being retired. You may still meet it on older computers.
#
# ### Install it on a Mac
#
# Download the installer from [python.org/downloads](https://www.python.org/downloads/), open it and follow the steps. On a Mac the command is usually `python3`.
#
# ### Check that it works
#
# Windows:
#
# ```text
# python --version
# ```
#
# Mac:
#
# ```text
# python3 --version
# ```
#
# You should see something like this:
#
# ```text
# Python 3.14.0
# ```
#
# Your number may be different. Anything from 3.11 upwards is fine for this course.
#
# ### Talk to Python directly
#
# Windows:
#
# ```text
# python -c "print(2 + 3)"
# ```
#
# Mac:
#
# ```text
# python3 -c "print(2 + 3)"
# ```
#
# You should see something like this:
#
# ```text
# 5
# ```
#
# If you type only `python`, you see `>>>`. Python is now waiting for code. Type `exit()` to leave.
#
# ### Which versions do I have?
#
# Windows:
#
# ```text
# py list
# ```
#
# Mac:
#
# ```text
# which python3
# ```
#
# **Common mistake.** Typing `python` in the terminal that was already open during the installation. Close it and open a new one, so that it finds the new program.

# ## The command line
#
# ### In a nutshell
#
# The command line lets you control the computer by typing. For Python you need about eight commands.
#
# ### Think of it like this
#
# Using a mouse is like pointing at a menu in a restaurant. The command line is like speaking to the waiter. It feels strange on the first day, and then it is quicker.
#
# ### Open a terminal
#
# - Windows: press the Windows key, type `terminal` and press Enter. This course uses PowerShell, which opens by default.
# - Mac: press Command and Space, type `terminal` and press Enter.
# - In VS Code or Antigravity IDE: choose Terminal, then New Terminal.
#
# The text before your cursor shows the folder you are in. Everything you type happens in that folder.
#
# ### Where am I, and what is here?
#
# In the terminal:
#
# ```text
# pwd
# ls
# ```
#
# `pwd` prints the current folder. `ls` lists its contents.
#
# ### Make a folder and go into it
#
# In the terminal:
#
# ```text
# mkdir python-course
# cd python-course
# ```
#
# `cd` means change directory. `cd ..` goes up one level. Type the first letters of a name and press Tab, and the terminal completes it for you.
#
# ### Create a program and run it
#
# Windows:
#
# ```text
# New-Item hello.py
# notepad hello.py
# ```
#
# Mac:
#
# ```text
# touch hello.py
# open -e hello.py
# ```
#
# Type these two lines in the file and save it.

# %%
# Sample answers. Change ask( to input( to type your own.
answers = iter(['Mona'])
def ask(prompt=''):
    answer = next(answers)
    print(prompt + answer)
    return answer

name = ask("Your name: ")
print("Hello", name)

# Windows:
#
# ```text
# python hello.py
# ```
#
# Mac:
#
# ```text
# python3 hello.py
# ```
#
# You should see something like this:
#
# ```text
# Your name: Mona
# Hello Mona
# ```
#
# ### The commands to remember
#
# - `pwd` shows where you are.
# - `ls` shows what is here.
# - `cd name` goes into a folder, and `cd ..` goes back up.
# - `mkdir name` makes a folder.
# - `cat name` shows the text in a file.
# - `mv old new` renames a file.
# - `python file.py` runs a program.
# - `clear` cleans the screen.
#
# The up arrow brings back your last command. Ctrl and C stops a program that will not end.
#
# ### Giving a program its input
#
# Words after the file name are handed to your program in a list.
#
# Example:
#
# ```text
# import sys
# print("File:", sys.argv[0])
# print("Hello", sys.argv[1])
# ```
#
# Windows:
#
# ```text
# python greet.py Mona
# ```
#
# Mac:
#
# ```text
# python3 greet.py Mona
# ```
#
# You should see something like this:
#
# ```text
# File: greet.py
# Hello Mona
# ```
#
# ### Practise in Google Colab
#
# A Colab cell can run terminal commands too. Put `!` in front of a command, and use `%cd` to change folder. Colab runs Linux, so the commands are the same as on a Mac.

# !python --version
# !pwd
# !mkdir -p python-course
# %cd python-course

# %%writefile hello.py
# name = input("Your name: ")
# print("Hello", name)

# !ls
# !echo Mona | python hello.py
# %cd ..

# A printable list of these commands is on the course website, under Downloads.
#
# ### Be careful with delete
#
# `rm name` deletes a file at once. It does not go to the recycle bin. Check with `pwd` and `ls` first.
#
# **Common mistake.** Running a file from the wrong folder. The message is: can't open file, No such file or directory. Type `ls`. If your file is not in the list, use `cd` to go to it.

# ## Choosing and using an IDE
#
# ### In a nutshell
#
# An IDE is a program for writing code. It colours your code, warns you about mistakes, and runs and debugs your program in one window.
#
# ### Think of it like this
#
# You can cook with one knife and a pan. A kitchen with good light, sharp tools and everything within reach makes the same work easier. The recipe stays the same.
#
# ### Which one should I use?
#
# - **VS Code**: free, very popular, and good for almost everything. Start here if you are not sure.
# - **Antigravity IDE**: free to start, from Google. It works like VS Code and has an AI assistant built in.
# - **PyCharm**: made only for Python. It is powerful and a little heavier.
# - **IDLE**: comes with Python. It is simple and good for a first hour.
# - **Google Colab**: works in the browser with nothing to install. It is good for lessons and data, but not for programs that wait for commands.
#
# ### Set up VS Code
#
# - Download it from [code.visualstudio.com](https://code.visualstudio.com/) and install it.
# - Press Ctrl+Shift+X, search for Python, and install the extension published by Microsoft.
# - Choose File, then Open Folder, and open your `python-course` folder.
# - Press Ctrl+Shift+P, type Python: Select Interpreter, and choose your Python version.
# - Open `hello.py` and press the triangle at the top right to run it.
#
# On a Mac, use Command in place of Ctrl.
#
# ### Set up Antigravity IDE
#
# Google offers several products with this name. **Antigravity** is an app that directs AI agents. **Antigravity IDE** is the code editor. For this course you need the IDE.
#
# - Open [antigravity.google/download](https://antigravity.google/download) and choose Antigravity IDE for your computer.
# - Install it, open it and sign in with a Google account.
# - Install the Python extension from the Extensions panel, as in VS Code.
# - Choose File, then Open Folder, and select your interpreter in the same way.
#
# ### Open a folder from the terminal
#
# Windows:
#
# ```text
# code .
# antigravity-ide .
# ```
#
# Mac:
#
# ```text
# code .
# ```
#
# The dot means this folder. If a command is not found, use File and Open Folder.
#
# ### Learn first, then ask the AI
#
# An AI assistant can write your homework in five seconds, and you will learn nothing from it. Use it like a good tutor.
#
# - Try the exercise yourself for ten minutes first.
# - Ask it to explain an error, or to give you a hint without the answer.
# - Read every line it writes. If you cannot explain a line, do not keep it.
# - Do not paste passwords or private information.
# - Check the rules of your course before using it for graded work.
#
# ### Find a mistake with the debugger
#
# - Click to the left of a line number. A red dot appears. This is a breakpoint.
# - Press F5. The program stops at that line.
# - Look at the Variables panel to see every value.
# - Press F10 to run one line at a time, and F5 to continue.
#
# **Common mistake.** Opening a single file and not its folder. The IDE then cannot find your other files or your environment. Always open the folder.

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

# ### T01. Which command shows the installed Python version on Windows?
# Foundational / 3 marks / about 5 minutes / Input and output
#
# A. `python.version()`  
# B. `version python`  
# C. `print(python)`  
# D. `python --version`  
#
# **Answer: D.** The two dashes mark an option of the python program. You type it in the terminal, not inside Python.
#
# **Watch out.** Typing a terminal command after the >>> sign.
#
# ### T02. The terminal shows >>> at the start of the line. What does that mean?
# Foundational / 3 marks / about 5 minutes / Input and output
#
# A. `You are in the wrong folder`  
# B. `Python is waiting for Python code`  
# C. `The computer has crashed`  
# D. `A package is being installed`  
#
# **Answer: B.** You started Python without a file name. Type exit() to return to the terminal.
#
# **Watch out.** Trying to use cd there.
#
# ### T03. What does the program receive?
# Foundational / 3 marks / about 5 minutes / Input and output
#
# Write exactly what this program prints.
#
# ```python
# text = '3.14.0'
# parts = text.split('.')
# print(parts[0], int(parts[1]) >= 11)
# ```
#
# **Expected output**
#
# ```text
# 3 True
# ```
#
# **Why.** split cuts the version at the dots. The middle part is 14, which is at least 11 once it is a number.
#
# **Step by step**
# - Line 1: text becomes '3.14.0'.
# - Line 2: parts becomes ['3', '14', '0'].
# - Line 3 prints '3 True'.
#
# **Watch out.** Comparing the text '14' with a number.

# %%
text = '3.14.0'
parts = text.split('.')
print(parts[0], int(parts[1]) >= 11)

# ### T04. You type ls and your file hello.py is not in the list. What should you do?
# Foundational / 3 marks / about 5 minutes / Input and output
#
# A. `Install Python again`  
# B. `Rename the terminal`  
# C. `Add the word import`  
# D. `Use cd to go to the folder that contains it`  
#
# **Answer: D.** A program can only be started by its short name from the folder it is in.
#
# **Watch out.** Believing that Python is broken.
#
# ### T05. Which command goes up to the folder that contains the current one?
# Foundational / 3 marks / about 5 minutes / Input and output
#
# A. `cd ..`  
# B. `cd up`  
# C. `ls ..`  
# D. `mkdir ..`  
#
# **Answer: A.** Two dots always mean the folder above.
#
# **Watch out.** Forgetting the space after cd.
#
# ### T06. Words typed after a file name arrive in a list called sys.argv
# Foundational / 3 marks / about 5 minutes / Lists
#
# Words typed after a file name arrive in a list called sys.argv. The first item is the file name. Return the words after it joined by a space, or 'nobody' if there are none.
#
# Signature: `guest(argv)`
#
# Argument types in the tests: list. Return the result and do not print it.
#
# Sample results:
# - `guest(['hi.py', 'Mona'])` returns `'Mona'`
# - `guest(['hi.py'])` returns `'nobody'`

# %%
def guest(argv):
    if len(argv) < 2:
        return 'nobody'
    return ' '.join(argv[1:])

# **Why it works.** Position 0 is the file name, so the words begin at position 1. The length test covers an empty command.
#
# **Steps for the first case**
# - Check the first case: guest(['hi.py', 'Mona']).
# - Call guest() with argv = ['hi.py', 'Mona'].
# - Line 2: the condition is False.
# - guest() returns 'Mona'.
#
# **Watch out.** Reading argv[1] without checking that it exists.

# %%
assert guest(['hi.py', 'Mona']) == 'Mona'
assert guest(['hi.py']) == 'nobody'
assert guest(['hi.py', 'Mona', 'Ali']) == 'Mona Ali'
print('All 3 tests passed')

# ### T07. Which Google product is a code editor for writing and running Python files?
# Foundational / 3 marks / about 5 minutes / Input and output
#
# A. `Google Drive`  
# B. `Google Forms`  
# C. `Antigravity IDE`  
# D. `The Antigravity agent app`  
#
# **Answer: C.** Antigravity directs AI agents. Antigravity IDE is the editor, and it works much like VS Code.
#
# **Watch out.** Downloading the first result with a similar name.
#
# ### T08. What does a breakpoint do?
# Foundational / 3 marks / about 5 minutes / Debugging
#
# A. `Stops the program at a line so you can look at the values`  
# B. `Deletes the line`  
# C. `Ends the loop for ever`  
# D. `Saves the file`  
#
# **Answer: A.** The program pauses before that line. You can then continue one line at a time.
#
# **Watch out.** Confusing it with the break statement.
#
# ### T09. An AI assistant gives you a working answer that you do not understand. What is the best next step?
# Foundational / 3 marks / about 5 minutes / Input and output
#
# A. `Hand it in at once`  
# B. `Delete your project`  
# C. `Copy it into every file`  
# D. `Ask it to explain each line and then write it again yourself`  
#
# **Answer: D.** You learn by explaining and rebuilding. You must also be able to defend work that you hand in.
#
# **Watch out.** Collecting answers without learning from them.

# ## Quick checks
# - The terminal shows `>>>`. Can you type `cd` there? **No. You are inside Python, which only understands Python code. Type `exit()` first to return to the terminal.**
# - You are in `python-course` and want to return to the folder that contains it. What do you type? **`cd ..` with a space between `cd` and the two dots.**
# - Your program works in the terminal but not in the IDE. What is the first thing to check? **The selected interpreter. The IDE may be using a different Python version from the terminal.**

# ## Self-assessment
# - Which task took the longest, and which rule would have helped?
# - Repeat every task you could not finish without looking at the solution, on a different day.
# - Move on when you can solve four out of five tasks unaided.

=== K-1 | Installing Python properly | 1 | Essential instructor-led content | 20 | 6 | using/windows, using/mac | toolkit/01_command_line
## In a nutshell
Python is a program that reads your code and carries it out. Install it once, check that it answers, and you are ready.

## Think of it like this
Your code is a recipe. Python is the cook. The recipe does nothing until there is a cook in the kitchen.

## Install it on Windows
- Open [python.org/downloads](https://www.python.org/downloads/) or search for Python install manager in the Microsoft Store.
- Install the Python install manager. It is the method that the Python documentation recommends today.
- Open a new terminal and type `python`. If no version is installed yet, the manager downloads the latest one.

Older videos tell you to tick a box named Add Python to PATH. That belongs to the older installer, which is being retired. You may still meet it on older computers.

## Install it on a Mac
Download the installer from [python.org/downloads](https://www.python.org/downloads/), open it and follow the steps. On a Mac the command is usually `python3`.

## Check that it works
```cmd
win> python --version
mac> python3 --version
out> Python 3.14.0
```

Your number may be different. Anything from 3.11 upwards is fine for this course.

## Talk to Python directly
```cmd
win> python -c "print(2 + 3)"
mac> python3 -c "print(2 + 3)"
out> 5
```

If you type only `python`, you see `>>>`. Python is now waiting for code. Type `exit()` to leave.

## Which versions do I have?
```cmd
win> py list
mac> which python3
```

! Typing `python` in the terminal that was already open during the installation. Close it and open a new one, so that it finds the new program.
? The terminal shows `>>>`. Can you type `cd` there?
= No. You are inside Python, which only understands Python code. Type `exit()` first to return to the terminal.

=== K-2 | The command line | 1 | Essential instructor-led content | 35 | 6 | using/cmdline, https://learn.microsoft.com/en-us/windows/terminal/, https://developer.mozilla.org/en-US/docs/Learn_web_development/Getting_started/Environment_setup/Command_line, https://missing.csail.mit.edu/ | toolkit/01_command_line
## In a nutshell
The command line lets you control the computer by typing. For Python you need about eight commands.

## Think of it like this
Using a mouse is like pointing at a menu in a restaurant. The command line is like speaking to the waiter. It feels strange on the first day, and then it is quicker.

## Open a terminal
- Windows: press the Windows key, type `terminal` and press Enter. This course uses PowerShell, which opens by default.
- Mac: press Command and Space, type `terminal` and press Enter.
- In VS Code or Antigravity IDE: choose Terminal, then New Terminal.

The text before your cursor shows the folder you are in. Everything you type happens in that folder.

## Where am I, and what is here?
```cmd
win> pwd
win> ls
mac> pwd
mac> ls
```

`pwd` prints the current folder. `ls` lists its contents.

## Make a folder and go into it
```cmd
win> mkdir python-course
win> cd python-course
mac> mkdir python-course
mac> cd python-course
```

`cd` means change directory. `cd ..` goes up one level. Type the first letters of a name and press Tab, and the terminal completes it for you.

## Create a program and run it
```cmd
win> New-Item hello.py
win> notepad hello.py
mac> touch hello.py
mac> open -e hello.py
```

Type these two lines in the file and save it.

```run in=Mona
name = input("Your name: ")
print("Hello", name)
```

```cmd
win> python hello.py
mac> python3 hello.py
out> Your name: Mona
out> Hello Mona
```

## The commands to remember
- `pwd` shows where you are.
- `ls` shows what is here.
- `cd name` goes into a folder, and `cd ..` goes back up.
- `mkdir name` makes a folder.
- `cat name` shows the text in a file.
- `mv old new` renames a file.
- `python file.py` runs a program.
- `clear` cleans the screen.

The up arrow brings back your last command. Ctrl and C stops a program that will not end.

## Giving a program its input
Words after the file name are handed to your program in a list.

```show
import sys
print("File:", sys.argv[0])
print("Hello", sys.argv[1])
```

```cmd
win> python greet.py Mona
mac> python3 greet.py Mona
out> File: greet.py
out> Hello Mona
```

## Practise in Google Colab
A Colab cell can run terminal commands too. Put `!` in front of a command, and use `%cd` to change folder. Colab runs Linux, so the commands are the same as on a Mac.

```colab
!python --version
!pwd
!mkdir -p python-course
%cd python-course
```

```colab
%%writefile hello.py
name = input("Your name: ")
print("Hello", name)
```

```colab
!ls
!echo Mona | python hello.py
%cd ..
```

:::commands-pdf

## Be careful with delete
`rm name` deletes a file at once. It does not go to the recycle bin. Check with `pwd` and `ls` first.

! Running a file from the wrong folder. The message is: can't open file, No such file or directory. Type `ls`. If your file is not in the list, use `cd` to go to it.
? You are in `python-course` and want to return to the folder that contains it. What do you type?
= `cd ..` with a space between `cd` and the two dots.

=== K-3 | Choosing and using an IDE | 1 | Essential instructor-led content | 35 | 6 | https://code.visualstudio.com/docs/python/python-tutorial, https://code.visualstudio.com/docs/python/debugging, https://codelabs.developers.google.com/getting-started-agy-ide, https://antigravity.google/download | toolkit/01_command_line
## In a nutshell
An IDE is a program for writing code. It colours your code, warns you about mistakes, and runs and debugs your program in one window.

## Think of it like this
You can cook with one knife and a pan. A kitchen with good light, sharp tools and everything within reach makes the same work easier. The recipe stays the same.

## Which one should I use?
- **VS Code**: free, very popular, and good for almost everything. Start here if you are not sure.
- **Antigravity IDE**: free to start, from Google. It works like VS Code and has an AI assistant built in.
- **PyCharm**: made only for Python. It is powerful and a little heavier.
- **IDLE**: comes with Python. It is simple and good for a first hour.
- **Google Colab**: works in the browser with nothing to install. It is good for lessons and data, but not for programs that wait for commands.

## Set up VS Code
- Download it from [code.visualstudio.com](https://code.visualstudio.com/) and install it.
- Press Ctrl+Shift+X, search for Python, and install the extension published by Microsoft.
- Choose File, then Open Folder, and open your `python-course` folder.
- Press Ctrl+Shift+P, type Python: Select Interpreter, and choose your Python version.
- Open `hello.py` and press the triangle at the top right to run it.

On a Mac, use Command in place of Ctrl.

## Set up Antigravity IDE
Google offers several products with this name. **Antigravity** is an app that directs AI agents. **Antigravity IDE** is the code editor. For this course you need the IDE.

- Open [antigravity.google/download](https://antigravity.google/download) and choose Antigravity IDE for your computer.
- Install it, open it and sign in with a Google account.
- Install the Python extension from the Extensions panel, as in VS Code.
- Choose File, then Open Folder, and select your interpreter in the same way.

## Open a folder from the terminal
```cmd
win> code .
win> antigravity-ide .
mac> code .
```

The dot means this folder. If a command is not found, use File and Open Folder.

## Learn first, then ask the AI
An AI assistant can write your homework in five seconds, and you will learn nothing from it. Use it like a good tutor.

- Try the exercise yourself for ten minutes first.
- Ask it to explain an error, or to give you a hint without the answer.
- Read every line it writes. If you cannot explain a line, do not keep it.
- Do not paste passwords or private information.
- Check the rules of your course before using it for graded work.

## Find a mistake with the debugger
- Click to the left of a line number. A red dot appears. This is a breakpoint.
- Press F5. The program stops at that line.
- Look at the Variables panel to see every value.
- Press F10 to run one line at a time, and F5 to continue.

! Opening a single file and not its folder. The IDE then cannot find your other files or your environment. Always open the folder.
? Your program works in the terminal but not in the IDE. What is the first thing to check?
= The selected interpreter. The IDE may be using a different Python version from the terminal.

=== K-4 | Tools that come with Python | 2 | Guided classroom exercises | 25 | 21 | library/index, library/random, library/math, library/os | toolkit/02_packages_and_environments
## In a nutshell
Python arrives with a large box of ready-made tools called the standard library. You only need `import`. There is nothing to install.

## Think of it like this
A new phone already has a calculator, a clock and a camera. Look there first, before you visit the app store.

```run
import random
import math

random.seed(7)
print(random.randint(1, 6))
print(random.choice(["tea", "coffee", "juice"]))
print(math.sqrt(81), math.ceil(4.2))
```

`random.seed(7)` makes the same random choices come out each time. Use it when you test, and remove it for a real game.

## Three ways to import
```run
import math
from math import sqrt
import statistics as st

print(math.sqrt(9))
print(sqrt(9))
print(st.mean([80, 90, 100]))
```

The first way is the clearest, because the reader sees where `sqrt` comes from.

## Tools worth knowing
- `random`: dice, shuffling, random choices.
- `math`: roots, rounding up and down, pi.
- `statistics`: mean and median.
- `datetime`: dates and times.
- `pathlib` and `os`: files, folders and the computer itself.
- `csv` and `json`: data files.
- `collections`: `Counter`, `deque` and `defaultdict`.

## Your own file is a module too
Save a function in `prices.py`, and another file in the same folder can use it.

```show
# prices.py
def add_tax(price):
    return round(price * 1.05, 2)

if __name__ == "__main__":
    print(add_tax(100))
```

```show
# shop.py
from prices import add_tax
print(add_tax(40))
```

The last part of `prices.py` runs only when you start that file yourself. It stays quiet when `shop.py` imports it.

## Ask Python for help
```run
import math
print(math.gcd.__doc__)
```

In the terminal, `help(math)` shows everything in a module. Press `q` to leave.

! Naming your own file `random.py` or `math.py`. Python then imports your file and not the real module.
? Do you need the internet to use `import random`?
= No. It was installed together with Python.

=== K-5 | pip and packages | 2 | Essential instructor-led content | 30 | 6 | installing/index, https://packaging.python.org/en/latest/tutorials/installing-packages/, https://pip.pypa.io/en/stable/getting-started/, https://pypi.org/ | toolkit/02_packages_and_environments
## In a nutshell
A package is code that somebody else wrote and shared. `pip` downloads it for you from a website called PyPI.

## Think of it like this
PyPI is the app store for Python, and `pip` is the install button. The words library and package are used for the same thing in everyday talk.

## Install, look, update, remove
```cmd
win> python -m pip install requests
win> python -m pip list
win> python -m pip show requests
win> python -m pip install --upgrade requests
win> python -m pip uninstall requests
mac> python3 -m pip install requests
mac> python3 -m pip list
mac> python3 -m pip show requests
mac> python3 -m pip install --upgrade requests
mac> python3 -m pip uninstall requests
```

Many websites write only `pip install requests`. The longer form is safer, because it installs into the same Python that runs your program.

## In Google Colab
Put a percent sign in front. Many popular packages are already there.

```colab
%pip install rich
```

## Is this package safe?
Anyone can publish on PyPI, so check before you install.

- Copy the name from the official documentation. A wrong letter can lead you to a fake package.
- Open its page on [pypi.org](https://pypi.org/). Look for recent releases and a link to its source code.
- Be suspicious of a package that a stranger or an AI recommends and that you cannot find elsewhere.

## The install name can differ from the import name
- `pip install beautifulsoup4`, then `import bs4`
- `pip install pillow`, then `import PIL`
- `pip install scikit-learn`, then `import sklearn`

! Typing `pip install` after `>>>`. It is a terminal command and not Python code, so you get a SyntaxError. Type `exit()` first.
? You installed a package, but `import` says No module named. What is the likely reason?
= It went into a different Python version. Install it again with `python -m pip install`, using the same `python` that runs your file.

=== K-6 | Virtual environments | 2 | Essential instructor-led content | 25 | 6 | tutorial/venv, library/venv | toolkit/02_packages_and_environments
## In a nutshell
A virtual environment is a private box of packages for one project. What you install there does not affect your other projects.

## Think of it like this
You would not keep the ingredients of every meal in one pot. Each project gets its own pot. If one goes wrong, throw it away and start again, and the others are safe.

## Four steps for every new project
```cmd
win> cd python-course
win> python -m venv .venv
win> .venv\Scripts\Activate.ps1
win> python -m pip install requests
mac> cd python-course
mac> python3 -m venv .venv
mac> source .venv/bin/activate
mac> python -m pip install requests
```

After the third step, `(.venv)` appears at the start of the line. It tells you that the box is open. Type `deactivate` to close it.

## If Windows refuses to activate
You may see a message that running scripts is disabled on this system. Allow scripts for your own account, once:

```cmd
win> Set-ExecutionPolicy -Scope CurrentUser RemoteSigned
```

On a computer that belongs to a school or company, ask before changing this. In the older Command Prompt, use `.venv\Scripts\activate.bat`, which does not need it.

## Tell your IDE
In VS Code or Antigravity IDE, choose Python: Select Interpreter and pick the one with `.venv` in its name.

## Share the list, not the box
```cmd
win> python -m pip freeze > requirements.txt
win> python -m pip install -r requirements.txt
mac> python -m pip freeze > requirements.txt
mac> python -m pip install -r requirements.txt
```

The first command writes the names and versions of your packages to a file. A friend uses the second one to install the same packages. Never send the `.venv` folder itself. It is large and will not work on another computer.

! Forgetting to activate the environment. Look for `(.venv)` before you install anything.
? Can you delete the `.venv` folder?
= Yes. Your own code is not in it. Create it again and install from `requirements.txt`.

=== K-7 | Six packages worth knowing | 2 | Guided classroom exercises | 45 | 14 | https://requests.readthedocs.io/en/latest/, https://pandas.pydata.org/docs/user_guide/10min.html, https://matplotlib.org/stable/users/explain/quick_start.html, https://numpy.org/doc/stable/user/absolute_beginners.html, https://openpyxl.readthedocs.io/en/stable/, https://docs.pytest.org/en/stable/getting-started.html | toolkit/03_useful_packages
## In a nutshell
A few packages do most of the everyday work: data from the web, tables, charts, number crunching, Excel files and tests.

## Think of it like this
You could build a car from raw metal. Most people buy good parts and put them together. Packages are the good parts.

```cmd
win> python -m pip install requests pandas matplotlib numpy openpyxl pytest
mac> python3 -m pip install requests pandas matplotlib numpy openpyxl pytest
```

You can run every example below in the Colab notebook for this lesson.

```colab
%pip install -q requests pandas matplotlib numpy openpyxl pytest
```

## requests: get data from the web
```pkg
import requests

reply = requests.get("https://pypi.org/pypi/requests/json", timeout=20)
print(reply.status_code)
print(reply.json()["info"]["name"])
--
200
requests
```

A status of 200 means that everything went well. 404 means that the page was not found.

## pandas: tables, like Excel in Python
```pkg
import pandas as pd

table = pd.DataFrame({
    "name": ["Mona", "Omar", "Lina"],
    "mark": [82, 75, 91],
})
print(table["mark"].mean().round(1))
print(table[table["mark"] > 80]["name"].tolist())
--
82.7
['Mona', 'Lina']
```

Real projects start with `pd.read_csv("marks.csv")` or `pd.read_excel("marks.xlsx")`.

## matplotlib: charts
```pkg
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

plt.bar(["Mona", "Omar", "Lina"], [82, 75, 91])
plt.title("Marks")
plt.savefig("marks.png")
print("chart saved")
--
chart saved
```

The second line is needed only when a program saves a picture without a window. In Colab or on your laptop, leave it out and write `plt.show()`.

## numpy: fast work with many numbers
```pkg
import numpy as np

prices = np.array([10, 20, 30])
print((prices * 1.05).tolist())
print(int(prices.sum()))
--
[10.5, 21.0, 31.5]
60
```

One line changed every price, without a loop.

## openpyxl: Excel files
```pkg
from openpyxl import Workbook, load_workbook

book = Workbook()
sheet = book.active
sheet.append(["Item", "Price"])
sheet.append(["Pen", 2])
book.save("shop.xlsx")
print(load_workbook("shop.xlsx").active["A2"].value)
--
Pen
```

## pytest: test your own code
```show
# test_prices.py
from prices import add_tax

def test_tax():
    assert add_tax(100) == 105
```

```cmd
win> python -m pytest
mac> python3 -m pytest
out> 1 passed
```

## Where to go next
- `beautifulsoup4` reads web pages.
- `pillow` edits pictures.
- `streamlit` turns a script into a small web app.
- `flask` builds websites.
- `scikit-learn` is a first step into machine learning.

Choose a package because your project needs it, and not because it is famous.

! Learning pandas before lists, dictionaries and loops. When something goes wrong, you will not know why. Finish chapters 9 and 10 first.
? You need the average of five numbers. Do you need numpy?
= No. `sum(numbers) / len(numbers)` or the built-in `statistics` module is enough.

=== K-8 | "It does not work": setup problems | 2 | Independent homework | 25 | 29 | using/windows, installing/index, https://pip.pypa.io/en/stable/getting-started/ | toolkit/02_packages_and_environments
## In a nutshell
Most setup problems come from three questions. Which Python is running? Which folder am I in? Is my environment active?

## Think of it like this
When a lamp does not light up, you check the plug and the switch before you open the wall. Start with the simple checks here too.

## Three checks that solve most problems
```cmd
win> python --version
win> pwd
win> python -c "import sys; print(sys.executable)"
mac> python3 --version
mac> pwd
mac> python3 -c "import sys; print(sys.executable)"
```

The last one prints the exact Python that is running. Inside an environment, its path contains `.venv`.

## Match the message
**python is not recognized**, or the Microsoft Store opens. Python is not installed, or the terminal cannot find it. Open a new terminal. If that does not help, open Manage app execution aliases from the Start menu and switch on the entry for Python.

**can't open file: No such file or directory.** You are in the wrong folder. Type `ls` and look for your file.

**ModuleNotFoundError: No module named 'pandas'.** The package is not in the Python you are using. Activate your environment and run `python -m pip install pandas`.

**No matching distribution found.** The package name is misspelled, or it does not support your Python version yet. Check the name on PyPI.

**running scripts is disabled on this system.** See the lesson on virtual environments.

**SyntaxError after `>>>`.** You typed a terminal command inside Python. Type `exit()`.

**Nothing happens and the cursor blinks.** Your program may be waiting for `input()`. Type something and press Enter. If it is stuck in a loop, press Ctrl and C.

## Ask for help in a way that gets an answer
- What did you type?
- What did you expect?
- What happened? Copy the full message as text.
- Which system and which Python version do you have?

! Installing Python again and again. You then have several versions, which makes the problem worse. Find out which one is running first.
? A program works for your friend but gives ModuleNotFoundError for you. What is different?
= Your friend has the package installed and you do not. Ask for the `requirements.txt` file.

=== K-9 | Git and GitHub basics | 19 | Independent homework | 40 | 6 | https://git-scm.com/book/en/v2, https://docs.github.com/en/get-started/start-your-journey/hello-world | toolkit/04_git_and_clean_code
## In a nutshell
Git saves versions of your project, so you can always go back. GitHub is a website that keeps a copy online and shows your work to others.

## Think of it like this
In a video game you save before a difficult level. If you lose, you go back to the save. A commit is a save point for your code. GitHub is the safe place where your saves are stored.

## Set it up once
Download Git from [git-scm.com](https://git-scm.com/downloads). Then tell it who you are.

```cmd
all> git --version
all> git config --global user.name "Your Name"
all> git config --global user.email "you@example.com"
```

This address becomes public when you publish your work. GitHub can give you a private one, under Settings and then Emails.

## Save your first version
```cmd
all> cd python-course
all> git init -b main
all> git status --short
all> git add .
all> git commit -m "Add budget program"
out> [main (root-commit) f4fa102] Add budget program
```

- `git init` starts watching this folder.
- `git add .` chooses what goes into the next save.
- `git commit` makes the save, with a short message for your future self.

## See your history
```cmd
all> git log --oneline
out> da4ced7 Show the amount spent
out> f4fa102 Add budget program
```

`git diff` shows what you changed since the last save. `git restore budget.py` throws away unsaved changes in one file, so use it with care.

## Practise in Google Colab
This makes a small project and saves it twice. Nothing leaves the notebook.

```colab
!git init -q -b main demo
%cd demo
!git config user.name "Student"
!git config user.email "student@example.com"
!echo 'print("Budget: 500")' > budget.py
!git add .
!git commit -q -m "Add budget program"
!echo 'print("Spent: 200")' >> budget.py
!git commit -q -am "Show the amount spent"
!git log --oneline
%cd ..
```

## Leave some things out
Create a file called `.gitignore` before your first save, with these lines:

```show
.venv/
__pycache__/
.env
```

Never save passwords or secret keys. Once they are online, treat them as stolen, even if you delete them a minute later.

## Put it on GitHub
Create an empty repository on [github.com](https://github.com/). Then connect your folder and send your work.

```cmd
all> git remote add origin https://github.com/YOUR-NAME/python-course.git
all> git push -u origin main
```

After that, a normal day is three commands: `git add .`, `git commit -m "..."` and `git push`.

## Build a portfolio
Your two course projects are a good start. Add a `README.md` that says what the program does, how to run it, and what you learned.

! Writing messages such as "update" or "fix". In a month you will not know what changed. Write what the change does.
? What is the difference between `commit` and `push`?
= A commit saves on your own computer. A push sends your saves to GitHub.

=== K-10 | Clean code that others can read | 4 | Guided classroom exercises | 25 | 21 | https://peps.python.org/pep-0008/, https://docs.astral.sh/ruff/ | toolkit/04_git_and_clean_code
## In a nutshell
Code is read far more often than it is written. Good names and tidy spacing cost nothing and save hours.

## Think of it like this
A tidy kitchen and a messy one can produce the same meal. Only in one of them can somebody else find the salt.

## Before and after
```run
def f(x,y):
    z=x*y
    if z>100: return z-z*0.1
    return z
print(f(20,6))
```

```run
DISCOUNT = 0.1
DISCOUNT_FROM = 100


def total_price(price, count):
    """Return the total, with a discount on large orders."""
    total = price * count
    if total > DISCOUNT_FROM:
        return total - total * DISCOUNT
    return total


print(total_price(20, 6))
```

Both print 108.0. Only the second one tells you why.

## The rules people expect
They come from a guide called PEP 8.

- Variables and functions: `small_words_with_lines`.
- Classes: `EachWordCapital`.
- Values that never change: `ALL_CAPITALS`.
- Four spaces for each level. Do not mix in tabs.
- Spaces around `=` and other operators: `total = price * count`.
- One job for each function.

## Comments explain why
```show
count = count + 1  # add one to count        <- says nothing new
count = count + 1  # the first row is a header  <- useful
```

## Let a tool do the boring part
```cmd
win> python -m pip install ruff
win> python -m ruff format .
win> python -m ruff check .
mac> python3 -m pip install ruff
mac> python3 -m ruff format .
mac> python3 -m ruff check .
```

`format` fixes the spacing in your files. `check` points out likely mistakes, such as an import you never use. Save a version with Git first, so you can see what it changed.

! Renaming everything at once in a program that works. Change one name, run it, and continue.
? Which name is better for a list of student marks: `l`, `data` or `marks`?
= `marks`. It says what is inside. A single `l` is also easy to confuse with the number 1.

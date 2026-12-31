# # Six useful packages
# **Ahmed Salama | Python Fundamentals & Applied Projects**
#
# Solution notebook. Try the student notebook first.
#
# Files created here are temporary. Download anything you want to keep. Use invented data only.

# ## Learning objectives
# - Get data from the web.
# - Work with a table and a chart.
# - Read and write Excel files.

# ## Six packages worth knowing
#
# ### In a nutshell
#
# A few packages do most of the everyday work: data from the web, tables, charts, number crunching, Excel files and tests.
#
# ### Think of it like this
#
# You could build a car from raw metal. Most people buy good parts and put them together. Packages are the good parts.
#
# Windows:
#
# ```text
# python -m pip install requests pandas matplotlib numpy openpyxl pytest
# ```
#
# Mac:
#
# ```text
# python3 -m pip install requests pandas matplotlib numpy openpyxl pytest
# ```
#
# You can run every example below in the Colab notebook for this lesson.

# %pip install -q requests pandas matplotlib numpy openpyxl pytest

# ### requests: get data from the web

# %%
import requests

reply = requests.get("https://pypi.org/pypi/requests/json", timeout=20)
print(reply.status_code)
print(reply.json()["info"]["name"])

# A status of 200 means that everything went well. 404 means that the page was not found.
#
# ### pandas: tables, like Excel in Python

# %%
import pandas as pd

table = pd.DataFrame({
    "name": ["Mona", "Omar", "Lina"],
    "mark": [82, 75, 91],
})
print(table["mark"].mean().round(1))
print(table[table["mark"] > 80]["name"].tolist())

# Real projects start with `pd.read_csv("marks.csv")` or `pd.read_excel("marks.xlsx")`.
#
# ### matplotlib: charts

# %%
import matplotlib.pyplot as plt

plt.bar(["Mona", "Omar", "Lina"], [82, 75, 91])
plt.title("Marks")
plt.savefig("marks.png")
plt.show()

# The second line is needed only when a program saves a picture without a window. In Colab or on your laptop, leave it out and write `plt.show()`.
#
# ### numpy: fast work with many numbers

# %%
import numpy as np

prices = np.array([10, 20, 30])
print((prices * 1.05).tolist())
print(int(prices.sum()))

# One line changed every price, without a loop.
#
# ### openpyxl: Excel files

# %%
from openpyxl import Workbook, load_workbook

book = Workbook()
sheet = book.active
sheet.append(["Item", "Price"])
sheet.append(["Pen", 2])
book.save("shop.xlsx")
print(load_workbook("shop.xlsx").active["A2"].value)

# ### pytest: test your own code
#
# Example:
#
# ```text
# # test_prices.py
# from prices import add_tax
#
# def test_tax():
#     assert add_tax(100) == 105
# ```
#
# Windows:
#
# ```text
# python -m pytest
# ```
#
# Mac:
#
# ```text
# python3 -m pytest
# ```
#
# You should see something like this:
#
# ```text
# 1 passed
# ```
#
# ### Where to go next
#
# - `beautifulsoup4` reads web pages.
# - `pillow` edits pictures.
# - `streamlit` turns a script into a small web app.
# - `flask` builds websites.
# - `scikit-learn` is a first step into machine learning.
#
# Choose a package because your project needs it, and not because it is famous.
#
# **Common mistake.** Learning pandas before lists, dictionaries and loops. When something goes wrong, you will not know why. Finish chapters 9 and 10 first.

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

# ### T19. Which package would you choose to work with a table of 5,000 sales from a CSV file?
# Foundational / 3 marks / about 5 minutes / Lists
#
# A. `ruff`  
# B. `pandas`  
# C. `pytest`  
# D. `requests`  
#
# **Answer: B.** pandas reads tables, filters rows and works out totals.
#
# **Watch out.** Choosing a package because its name is familiar.
#
# ### T20. A web request returns the status code 404. What happened?
# Foundational / 3 marks / about 5 minutes / Input and output
#
# A. `Everything went well`  
# B. `Your computer has no Python`  
# C. `The package is out of date`  
# D. `The page was not found`  
#
# **Answer: D.** 200 means success. 404 means that the address does not exist on that server.
#
# **Watch out.** Using the data without checking the status.
#
# ### T21. The same job without pandas
# Challenging / 6 marks / about 12 minutes / Lists
#
# Write exactly what this program prints.
#
# ```python
# rows = [('Mona', 82), ('Omar', 75), ('Lina', 91)]
# high = [name for name, mark in rows if mark > 80]
# print(high, round(sum((m for _, m in rows)) / len(rows), 1))
# ```
#
# **Expected output**
#
# ```text
# ['Mona', 'Lina'] 82.7
# ```
#
# **Why.** The comprehension keeps the names with a mark above 80. The average of 82, 75 and 91 is 82.7 when rounded.
#
# **Step by step**
# - Line 1: rows becomes [('Mona', 82), ('Omar', 75), ('Lina', 91)].
# - Line 2: name becomes 'Mona'.
# - Line 2: mark becomes 82.
# - Line 2: name becomes 'Omar'.
# - Line 2: mark becomes 75.
# - Line 2: name becomes 'Lina'.
# - Line 2: mark becomes 91.
# - Line 3: _ becomes 'Mona'.
# - Line 3: m becomes 82.
# - Line 3: _ becomes 'Omar'.
# - Line 3: m becomes 75.
# - Line 3: _ becomes 'Lina'.
# - Line 3: m becomes 91.
#
# **Watch out.** Expecting that a package is needed for a small table.

# %%
rows = [('Mona', 82), ('Omar', 75), ('Lina', 91)]
high = [name for name, mark in rows if mark > 80]
print(high, round(sum((m for _, m in rows)) / len(rows), 1))

# ## Quick checks
# - You need the average of five numbers. Do you need numpy? **No. `sum(numbers) / len(numbers)` or the built-in `statistics` module is enough.**

# ## Self-assessment
# - Which task took the longest, and which rule would have helped?
# - Repeat every task you could not finish without looking at the solution, on a different day.
# - Move on when you can solve four out of five tasks unaided.

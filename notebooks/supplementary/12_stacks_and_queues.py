# # Stacks and queues
# **Ahmed Salama | Python Fundamentals & Applied Projects**
#
# Student notebook. Save a copy in Drive before you start.
#
# Files created here are temporary. Download anything you want to keep. Use invented data only.

# ## Learning objectives
# - Choose between last in, first out and first in, first out.
# - Use a list as a stack and a deque as a queue.

# ## Stacks: last in, first out
#
# ### In a nutshell
#
# A stack is a list with one rule: add at the top and take from the top. The last item in is the first one out.
#
# ### Think of it like this
#
# Picture a pile of plates. You put a clean plate on top, and the next person takes the top plate. Nobody pulls one out from the middle.
#
# The course website has an interactive version of this step.
#
# ### In Python, a list is enough

# %%
plates = []
plates.append("blue")
plates.append("red")
plates.append("green")
print(plates.pop())
print(plates[-1])
print(plates)

# - `append` puts an item on top. This is often called push.
# - `pop()` takes the top item off and gives it to you.
# - `[-1]` looks at the top without removing it.
#
# ### Where you already use stacks
#
# - The undo button removes your most recent change first.
# - The back button returns to the last page you visited.
# - Python keeps a stack of function calls. That is the call stack in a traceback.
#
# ### A real example: matching brackets

# %%
def balanced(text):
    opened = []
    for ch in text:
        if ch == "(":
            opened.append(ch)
        elif ch == ")":
            if not opened:
                return False
            opened.pop()
    return not opened

print(balanced("(a + b) * (c)"), balanced("(a + b"), balanced(")("))

# Each closing bracket cancels the most recent open one. At the end, nothing should be left.
#
# **Common mistake.** Calling `pop()` on an empty list. It raises IndexError, so check `if stack:` first.

# ## Queues with deque
#
# ### In a nutshell
#
# A queue adds at the back and takes from the front. The first item in is the first one out. In Python, use `deque` for this.
#
# ### Think of it like this
#
# It is the line at a bank. New customers join at the back, and the person who has waited longest is served next.
#
# The course website has an interactive version of this step.

# %%
from collections import deque

line = deque(["Mona", "Omar"])
line.append("Lina")
print(line.popleft())
print(line.popleft())
print(list(line))

# The name is pronounced "deck". It is short for double-ended queue, because it is quick at both ends.
#
# ### Why not use a list?
#
# `items.pop(0)` works, but every other item then has to move one place forward. With 10 items you will not notice. With 100,000 items it becomes slow. `popleft` does not move anything.
#
# ### Keeping only the latest items

# %%
from collections import deque

recent = deque(maxlen=3)
for page in ["home", "cart", "help", "pay"]:
    recent.append(page)
print(list(recent))

# When the queue is full, the oldest item drops off by itself. This suits a list of recent files or the last few sensor readings.
#
# **Common mistake.** Mixing up the ends. `pop()` takes from the back, as in a stack. Use `popleft()` for a queue.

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

# ### Q01. Pushing and popping
# Intermediate / 4 marks / about 8 minutes / Lists
#
# Write exactly what this program prints.
#
# ```python
# stack = []
# for ch in 'abc':
#     stack.append(ch)
# stack.pop()
# stack.append('d')
# print(stack, stack[-1])
# ```

# %%
# Write your prediction as comments first.
# Then paste the program below and compare.


# ### Q02. Check the brackets (), [] and {} in a text
# Challenging / 6 marks / about 12 minutes / Lists
#
# Check the brackets (), [] and {} in a text. Return True when every bracket is closed by the right kind in the right order. Ignore other characters.
#
# Signature: `matching(text)`
#
# Argument types in the tests: str. Return the result and do not print it.
#
# Sample results:
# - `matching('([]{})')` returns `True`
# - `matching('([)]')` returns `False`

# %%
def matching(text):
    pass

# %%
check([
    ("matching('([]{})')", True),
    ("matching('([)]')", False),
    ("matching('')", True),
    ("matching('((')", False),
    ("matching('f(x[0])')", True),
    ("matching(']')", False),
])

# ### Q03. Work out a sum written with the operators after the numbers, as on some calculators
# Challenging / 6 marks / about 12 minutes / Lists
#
# Work out a sum written with the operators after the numbers, as on some calculators. The list ['2', '3', '+', '4', '*'] means (2 + 3) * 4. The operators are +, - and *.
#
# Signature: `calculate(parts)`
#
# Argument types in the tests: list. Return the result and do not print it.
#
# Sample results:
# - `calculate(['2', '3', '+', '4', '*'])` returns `20`
# - `calculate(['7'])` returns `7`

# %%
def calculate(parts):
    pass

# %%
check([
    ("calculate(['2', '3', '+', '4', '*'])", 20),
    ("calculate(['7'])", 7),
    ("calculate(['9', '4', '-'])", 5),
    ("calculate(['2', '3', '4', '*', '+'])", 14),
])

# ### Q04. Take the top item, or None when the stack is empty
# Foundational / 3 marks / about 5 minutes / Lists
#
# Correct the program. Goal: take the top item, or None when the stack is empty.
#
# ```python
# stack = []
# top = stack.pop()
# print(top)
# ```
#
# Expected output:
#
# ```text
# None
# ```

# %%
# Corrected program:


# ### Q05. Both ends of the line
# Intermediate / 4 marks / about 8 minutes / Lists
#
# Write exactly what this program prints.
#
# ```python
# from collections import deque
# q = deque(['A', 'B'])
# q.append('C')
# print(q.popleft(), len(q))
# q.appendleft('D')
# print(list(q))
# ```

# %%
# Write your prediction as comments first.
# Then paste the program below and compare.


# ### Q06. Serve the customers in the order they arrived
# Foundational / 3 marks / about 5 minutes / Lists
#
# Replace the blank so that the program does this: serve the customers in the order they arrived.
#
# ```python
# from collections import deque
# line = deque(['Mona', 'Omar', 'Lina'])
# while line:
#     print(____, end=' ')
# ```
#
# Expected output:
#
# ```text
# Mona Omar Lina 
# ```

# %%
# Completed program:


# ### Q07. Return a list of the last n items, using a queue that never holds more than n of them
# Foundational / 3 marks / about 5 minutes / Lists
#
# Return a list of the last n items, using a queue that never holds more than n of them. n is 0 or more.
#
# Signature: `latest(items, n)`
#
# Argument types in the tests: list, int. Return the result and do not print it.
#
# Sample results:
# - `latest([1, 2, 3, 4], 2)` returns `[3, 4]`
# - `latest([], 3)` returns `[]`

# %%
def latest(items, n):
    pass

# %%
check([
    ('latest([1, 2, 3, 4], 2)', [3, 4]),
    ('latest([], 3)', []),
    ('latest([1], 5)', [1]),
    ('latest([1, 2], 0)', []),
])

# ### Q08. People stand in a line
# Foundational / 3 marks / about 5 minutes / Lists
#
# People stand in a line. On each turn, the person at the front goes to the back. Return the line as a list after the given number of turns.
#
# Signature: `after_turns(names, turns)`
#
# Argument types in the tests: list, int. Return the result and do not print it.
#
# Sample results:
# - `after_turns(['A', 'B', 'C'], 1)` returns `['B', 'C', 'A']`
# - `after_turns(['A', 'B', 'C'], 4)` returns `['B', 'C', 'A']`

# %%
def after_turns(names, turns):
    pass

# %%
check([
    ("after_turns(['A', 'B', 'C'], 1)", ['B', 'C', 'A']),
    ("after_turns(['A', 'B', 'C'], 4)", ['B', 'C', 'A']),
    ('after_turns([], 2)', []),
    ("after_turns(['A'], 3)", ['A']),
])

# ## Quick checks
# - You push 1, 2 and 3, pop twice, and push 4. What is on the stack, from bottom to top?
# - A printer receives three documents. Which structure should it use, and why?

# ## Self-assessment
# - Which task took the longest, and which rule would have helped?
# - Repeat every task you could not finish without looking at the solution, on a different day.
# - Move on when you can solve four out of five tasks unaided.

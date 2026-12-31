# # Make your objects work with len and for
# **Ahmed Salama | Python Fundamentals & Applied Projects**
#
# Solution notebook. Try the student notebook first.
#
# Files created here are temporary. Download anything you want to keep. Use invented data only.

# ## Learning objectives
# - Explain the idea in one sentence.
# - Use it in a small program.
# - Know when a simpler tool is enough.

# ## Make your objects work with len and for
#
# ### In a nutshell
#
# When you write `len(x)`, Python looks for a method called `__len__` in the object. Write that method, and `len` works with your class too.
#
# ### Think of it like this
#
# Any lamp works in your house if it has the right plug. The socket does not care who made it. `len()`, `x[0]` and `for` are sockets. The special methods are plugs.

# %%
class Playlist:
    def __init__(self, songs):
        self.songs = list(songs)

    def __len__(self):
        return len(self.songs)

    def __getitem__(self, position):
        return self.songs[position]

mix = Playlist(["One", "Two", "Three"])
print(len(mix))
print(mix[0], mix[-1])
for song in mix:
    print(song)
print("Two" in mix)

# You wrote two methods and got five features: length, positions, negative positions, `for` loops and `in`. This idea is at the heart of *Fluent Python*: follow Python's rules and your objects feel built in.
#
# ### Other useful plugs
#
# - `__str__` is used by `print`.
# - `__eq__` is used by `==`.
# - `__add__` is used by `+`.
# - `__contains__` is used by `in`, if you want a faster check.
#
# ### Do not call them yourself
#
# Write `len(mix)`, not `mix.__len__()`. Python calls the special method for you.
#
# **Common mistake.** Inventing your own names with double underscores. They are reserved for Python. Use ordinary names for your own methods.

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

# ### G25. Plug into Python
# Challenging / 6 marks / about 12 minutes / Attributes and methods
#
# Write exactly what this program prints.
#
# ```python
# class Shelf:
#
#     def __init__(self, items):
#         self.items = items
#
#     def __len__(self):
#         return len(self.items)
#
#     def __getitem__(self, i):
#         return self.items[i]
# s = Shelf(['cup', 'pen'])
# print(len(s), s[-1])
# print([x for x in s])
# ```
#
# **Expected output**
#
# ```text
# 2 pen
# ['cup', 'pen']
# ```
#
# **Why.** len uses __len__. Positions and loops both use __getitem__.
#
# **Step by step**
# - Call __init__() with self = Shelf(), items = ['cup', 'pen'].
# - Line 4: self becomes Shelf(items=['cup', 'pen']).
# - Call __len__() with self = Shelf(items=['cup', 'pen']).
# - __len__() returns 2.
# - Call __getitem__() with self = Shelf(items=['cup', 'pen']), i = -1.
# - __getitem__() returns 'pen'.
# - Call __getitem__() with self = Shelf(items=['cup', 'pen']), i = 0.
# - __getitem__() returns 'cup'.
# - Call __getitem__() with self = Shelf(items=['cup', 'pen']), i = 1.
# - __getitem__() returns 'pen'.
# - Call __getitem__() with self = Shelf(items=['cup', 'pen']), i = 2.
# - Line 10 raises IndexError: list index out of range.
# - __getitem__() returns None.
#
# **Watch out.** Thinking that a loop needs a separate method.

# %%
class Shelf:

    def __init__(self, items):
        self.items = items

    def __len__(self):
        return len(self.items)

    def __getitem__(self, i):
        return self.items[i]
s = Shelf(['cup', 'pen'])
print(len(s), s[-1])
print([x for x in s])

# ### G26. Write a class Playlist, created with a list of songs, that works with len()
# Foundational / 3 marks / about 5 minutes / Attributes and methods
#
# Write a class Playlist, created with a list of songs, that works with len(). The test calls the special method directly.
#
# Signature: `Playlist(songs).__len__()`
#
# Argument types in the tests: list. Return the result and do not print it.
#
# Sample results:
# - `Playlist(['One', 'Two']).__len__()` returns `2`
# - `Playlist([]).__len__()` returns `0`

# %%
class Playlist:

    def __init__(self, songs):
        self.songs = list(songs)

    def __len__(self):
        return len(self.songs)

# **Why it works.** len(x) asks the object for its __len__. The method passes the question on to the list.
#
# **Steps for the first case**
# - Check the first case: Playlist(['One', 'Two']).__len__().
# - Call __init__() with self = Playlist(), songs = ['One', 'Two'].
# - Line 4: self becomes Playlist(songs=['One', 'Two']).
# - Call __len__() with self = Playlist(songs=['One', 'Two']).
# - __len__() returns 2.
#
# **Watch out.** Printing the length instead of returning it.

# %%
assert Playlist(['One', 'Two']).__len__() == 2
assert Playlist([]).__len__() == 0
assert Playlist(['A']).__len__() == 1
print('All 3 tests passed')

# ### G27. Write a class Week, created with a list of days, in which position 1 is the first day
# Intermediate / 4 marks / about 8 minutes / Attributes and methods
#
# Write a class Week, created with a list of days, in which position 1 is the first day. Raise IndexError for position 0 and for positions that do not exist. The tests use positions that exist.
#
# Signature: `Week(days).__getitem__(position)`
#
# Argument types in the tests: list, int. Return the result and do not print it.
#
# Sample results:
# - `Week(['Mon', 'Tue']).__getitem__(1)` returns `'Mon'`
# - `Week(['Mon', 'Tue']).__getitem__(2)` returns `'Tue'`

# %%
class Week:

    def __init__(self, days):
        self.days = list(days)

    def __getitem__(self, position):
        if not 1 <= position <= len(self.days):
            raise IndexError('No such day')
        return self.days[position - 1]

# **Why it works.** Take away 1 to move from the people's numbering to Python's. The check stops position 0 from giving the last day.
#
# **Steps for the first case**
# - Check the first case: Week(['Mon', 'Tue']).__getitem__(1).
# - Call __init__() with self = Week(), days = ['Mon', 'Tue'].
# - Line 4: self becomes Week(days=['Mon', 'Tue']).
# - Call __getitem__() with self = Week(days=['Mon', 'Tue']), position = 1.
# - Line 7: the condition is False.
# - __getitem__() returns 'Mon'.
#
# **Watch out.** Forgetting that position 0 would become -1.

# %%
assert Week(['Mon', 'Tue']).__getitem__(1) == 'Mon'
assert Week(['Mon', 'Tue']).__getitem__(2) == 'Tue'
assert Week(['Fri']).__getitem__(1) == 'Fri'
print('All 3 tests passed')

# ## Quick checks
# - Why does `for` work here although you did not write a method for looping? **Python asks for `mix[0]`, `mix[1]` and so on, until it gets an IndexError.**

# ## Self-assessment
# - Which task took the longest, and which rule would have helped?
# - Repeat every task you could not finish without looking at the solution, on a different day.
# - Move on when you can solve four out of five tasks unaided.

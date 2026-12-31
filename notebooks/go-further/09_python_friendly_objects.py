# # Make your objects work with len and for
# **Ahmed Salama | Python Fundamentals & Applied Projects**
#
# Student notebook. Save a copy in Drive before you start.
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

# %%
# Write your prediction as comments first.
# Then paste the program below and compare.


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
    pass

# %%
check([
    ("Playlist(['One', 'Two']).__len__()", 2),
    ('Playlist([]).__len__()', 0),
    ("Playlist(['A']).__len__()", 1),
])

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
    pass

# %%
check([
    ("Week(['Mon', 'Tue']).__getitem__(1)", 'Mon'),
    ("Week(['Mon', 'Tue']).__getitem__(2)", 'Tue'),
    ("Week(['Fri']).__getitem__(1)", 'Fri'),
])

# ## Quick checks
# - Why does `for` work here although you did not write a method for looping?

# ## Self-assessment
# - Which task took the longest, and which rule would have helped?
# - Repeat every task you could not finish without looking at the solution, on a different day.
# - Move on when you can solve four out of five tasks unaided.

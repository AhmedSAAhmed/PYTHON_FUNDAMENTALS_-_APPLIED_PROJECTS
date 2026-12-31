# # Clear choices with match
# **Ahmed Salama | Python Fundamentals & Applied Projects**
#
# Student notebook. Save a copy in Drive before you start.
#
# Files created here are temporary. Download anything you want to keep. Use invented data only.

# ## Learning objectives
# - Explain the idea in one sentence.
# - Use it in a small program.
# - Know when a simpler tool is enough.

# ## Clear choices with match
#
# ### In a nutshell
#
# `match` compares one value with several patterns and runs the first that fits. It is a tidy replacement for a long chain of `elif`. It needs Python 3.10 or newer.
#
# ### Think of it like this
#
# A post office sorts by the shape of the label: local letters here, parcels there, and anything unclear in the last tray.

# %%
def reply(choice):
    match choice:
        case "a":
            return "Add an item"
        case "d" | "x":
            return "Delete an item"
        case _:
            return "Unknown choice"

print(reply("a"), reply("x"), reply("?"), sep=" / ")

# - `|` means or.
# - `_` matches anything, so put it last. It does the job of `else`.
#
# ### It can also look inside
#
# This is where `match` is better than `elif`. It checks the shape of a list and names the parts in one step.

# %%
def run(command):
    match command.split():
        case ["go", place]:
            return "Walking to " + place
        case ["take", *things]:
            return f"Taking {len(things)} things"
        case []:
            return "Say something"
        case _:
            return "I do not understand"

for text in ["go market", "take pen ink cup", "", "sing"]:
    print(run(text))

# **Common mistake.** Writing `case total:` in the hope of comparing with a variable called total. A plain name matches everything and stores the value. Compare with an `if` instead.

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

# ### G07. Read the shape
# Intermediate / 4 marks / about 8 minutes / If, elif and else statements
#
# Write exactly what this program prints.
#
# ```python
# def act(text):
#     match text.split():
#         case ['go', place]:
#             return place
#         case ['stop']:
#             return 'halt'
#         case _:
#             return '?'
# print(act('go home'), act('stop'), act('go'))
# ```

# %%
# Write your prediction as comments first.
# Then paste the program below and compare.


# ### G08. Return the price of a drink: 10 for 's', 15 for 'm' and 20 for 'l'
# Foundational / 3 marks / about 5 minutes / If, elif and else statements
#
# Return the price of a drink: 10 for 's', 15 for 'm' and 20 for 'l'. Accept capital letters. Return None for anything else.
#
# Signature: `price(size)`
#
# Argument types in the tests: str. Return the result and do not print it.
#
# Sample results:
# - `price('s')` returns `10`
# - `price('M')` returns `15`

# %%
def price(size):
    pass

# %%
check([
    ("price('s')", 10),
    ("price('M')", 15),
    ("price('l')", 20),
    ("price('xl')", None),
    ("price('')", None),
])

# ### G09. A shape is a tuple such as ('square', 3) or ('rect', 2, 5)
# Foundational / 3 marks / about 5 minutes / If, elif and else statements
#
# A shape is a tuple such as ('square', 3) or ('rect', 2, 5). Return its area. Return None for any other shape.
#
# Signature: `area(shape)`
#
# Argument types in the tests: tuple. Return the result and do not print it.
#
# Sample results:
# - `area(('square', 3))` returns `9`
# - `area(('rect', 2, 5))` returns `10`

# %%
def area(shape):
    pass

# %%
check([
    ("area(('square', 3))", 9),
    ("area(('rect', 2, 5))", 10),
    ("area(('circle', 1))", None),
    ("area(('rect', 2))", None),
])

# ## Quick checks
# - What happens if no case matches and there is no `case _`?

# ## Self-assessment
# - Which task took the longest, and which rule would have helped?
# - Repeat every task you could not finish without looking at the solution, on a different day.
# - Move on when you can solve four out of five tasks unaided.

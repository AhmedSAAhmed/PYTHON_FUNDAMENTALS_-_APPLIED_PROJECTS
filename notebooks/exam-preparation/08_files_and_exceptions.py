# # Files and exceptions
# **Ahmed Salama | Python Fundamentals & Applied Projects**
#
# Student notebook. Save a copy in Drive before you start.
#
# Files created here are temporary. Download anything you want to keep. Use invented data only.

# ## Learning objectives
# - Work without running code until your answer is written.
# - Compare every step with the explanation.
# - Record the topics you need to revise.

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

# ### H01. Count nonblank lines in the supplied text file contents
# Intermediate / 5 marks / about 10 minutes / Reading and writing files
#
# Count nonblank lines in the supplied text file contents.
#
# Signature: `nonblank(text)`
#
# Argument types in the tests: str. Return the result and do not print it.
#
# Sample results:
# - `nonblank('one\n \ntwo')` returns `2`
# - `nonblank('')` returns `0`

# %%
def nonblank(text):
    pass

# %%
check([
    ("nonblank('one\\n \\ntwo')", 2),
    ("nonblank('')", 0),
    ("nonblank('  ')", 0),
])

# ### H02. Decode JSON and return the nested user ID or None when invalid
# Intermediate / 5 marks / about 10 minutes / Exceptions
#
# Decode JSON and return the nested user ID or None when invalid.
#
# Signature: `user_id(text)`
#
# Argument types in the tests: str. Return the result and do not print it.
#
# Sample results:
# - `user_id('{"user":{"id":3}}')` returns `3`
# - `user_id('bad')` returns `None`

# %%
def user_id(text):
    pass

# %%
check([
    ('user_id(\'{"user":{"id":3}}\')', 3),
    ("user_id('bad')", None),
    ("user_id('{}')", None),
    ("user_id('null')", None),
])

# ### H03. Read CSV names including fields with embedded commas from a name header
# Intermediate / 5 marks / about 10 minutes / Reading and writing files
#
# Read CSV names including fields with embedded commas from a name header.
#
# Signature: `names(text)`
#
# Argument types in the tests: str. Return the result and do not print it.
#
# Sample results:
# - `names('name\n"A,B"\nC')` returns `['A,B', 'C']`
# - `names('name\n')` returns `[]`

# %%
def names(text):
    pass

# %%
check([
    ('names(\'name\\n"A,B"\\nC\')', ['A,B', 'C']),
    ("names('name\\n')", []),
    ("names('')", []),
])

# ### H04. Total valid integers in a newline-separated report ignoring invalid records
# Challenging / 8 marks / about 16 minutes / Try and except
#
# Total valid integers in a newline-separated report ignoring invalid records.
#
# Signature: `report(text)`
#
# Argument types in the tests: str. Return the result and do not print it.
#
# Sample results:
# - `report('3\nX\n4')` returns `7`
# - `report('')` returns `0`

# %%
def report(text):
    pass

# %%
check([
    ("report('3\\nX\\n4')", 7),
    ("report('')", 0),
    ("report('0\\n-1')", -1),
])

# ### H05. Round-trip Unicode records through a JSON string
# Intermediate / 5 marks / about 10 minutes / Reading and writing files
#
# Round-trip Unicode records through a JSON string.
#
# Signature: `restore(data)`
#
# Argument types in the tests: dict or list. Return the result and do not print it.
#
# Sample results:
# - `restore({'a': ['é']})` returns `{'a': ['é']}`
# - `restore({})` returns `{}`

# %%
def restore(data):
    pass

# %%
check([
    ("restore({'a': ['é']})", {'a': ['é']}),
    ('restore({})', {}),
    ('restore([1, 2])', [1, 2]),
])

# ### H06. Return the class name of a failed integer division or the numeric quotient
# Challenging / 8 marks / about 16 minutes / Exceptions
#
# Return the class name of a failed integer division or the numeric quotient.
#
# Signature: `classify(a,b)`
#
# Argument types in the tests: str, str. Return the result and do not print it.
#
# Sample results:
# - `classify('6', '2')` returns `3`
# - `classify('x', '0')` returns `'ValueError'`

# %%
def classify(a,b):
    pass

# %%
check([
    ("classify('6', '2')", 3),
    ("classify('x', '0')", 'ValueError'),
    ("classify('3', '0')", 'ZeroDivisionError'),
])

# ### H07. Read the last valid positive amount or None
# Challenging / 8 marks / about 16 minutes / Try and except
#
# Read the last valid positive amount or None.
#
# Signature: `last(text)`
#
# Argument types in the tests: str. Return the result and do not print it.
#
# Sample results:
# - `last('4\n-3\nerr\n5')` returns `5`
# - `last('')` returns `None`

# %%
def last(text):
    pass

# %%
check([
    ("last('4\\n-3\\nerr\\n5')", 5),
    ("last('')", None),
    ("last('x\\n-2')", None),
])

# ### H08. Return text after appending one event and a newline to a stream
# Challenging / 8 marks / about 16 minutes / Reading and writing files
#
# Return text after appending one event and a newline to a stream.
#
# Signature: `log(text,event)`
#
# Argument types in the tests: str, str. Return the result and do not print it.
#
# Sample results:
# - `log('A\n', 'B')` returns `'A\nB\n'`
# - `log('', 'X')` returns `'X\n'`

# %%
def log(text,event):
    pass

# %%
check([
    ("log('A\\n', 'B')", 'A\nB\n'),
    ("log('', 'X')", 'X\n'),
])

# ### H09. Decode UTF-8 bytes or return INVALID
# Intermediate / 5 marks / about 10 minutes / Exceptions
#
# Decode UTF-8 bytes or return INVALID.
#
# Signature: `decode(raw)`
#
# Argument types in the tests: bytes. Return the result and do not print it.
#
# Sample results:
# - `decode(b'abc')` returns `'abc'`
# - `decode(b'\xff')` returns `'INVALID'`

# %%
def decode(raw):
    pass

# %%
check([
    ("decode(b'abc')", 'abc'),
    ("decode(b'\\xff')", 'INVALID'),
    ("decode(b'')", ''),
])

# ### H10. Parse a CSV of quantities and prices, returning valid sales value and number of skipped rows
# Challenging / 8 marks / about 16 minutes / Reading and writing files
#
# Parse a CSV of quantities and prices, returning valid sales value and number of skipped rows.
#
# Signature: `sales(text)`
#
# Argument types in the tests: str. Return the result and do not print it.
#
# Sample results:
# - `sales('qty,price\n2,4\nx,1')` returns `(8, 1)`
# - `sales('qty,price\n')` returns `(0, 0)`

# %%
def sales(text):
    pass

# %%
check([
    ("sales('qty,price\\n2,4\\nx,1')", (8, 1)),
    ("sales('qty,price\\n')", (0, 0)),
    ("sales('qty,price\\n3,')", (0, 1)),
])

# ## Self-assessment
# - Which task took the longest, and which rule would have helped?
# - Repeat every task you could not finish without looking at the solution, on a different day.
# - Move on when you can solve four out of five tasks unaided.

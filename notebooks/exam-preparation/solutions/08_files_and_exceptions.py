# # Files and exceptions
# **Ahmed Salama | Python Fundamentals & Applied Projects**
#
# Solution notebook. Try the student notebook first.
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
    from io import StringIO
    return sum((bool(line.strip()) for line in StringIO(text)))

# **Why it works.** Trim each line before testing its truth value.
#
# **Steps for the first case**
# - Check the first case: nonblank('one\n \ntwo').
# - Call nonblank() with text = 'one\n \ntwo'.
# - Line 3: line becomes 'one\n'.
# - Line 3: line becomes ' \n'.
# - Line 3: line becomes 'two'.
# - nonblank() returns 2.
#
# **Watch out.** Counting every line, including those that contain only spaces.

# %%
assert nonblank('one\n \ntwo') == 2
assert nonblank('') == 0
assert nonblank('  ') == 0
print('All 3 tests passed')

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
    import json
    try:
        return json.loads(text)['user']['id']
    except (ValueError, TypeError, KeyError):
        return None

# **Why it works.** A valid document can still have the wrong shape. Handle both parsing and lookup.
#
# **Steps for the first case**
# - Check the first case: user_id('{"user":{"id":3}}').
# - Call user_id() with text = '{"user":{"id":3}}'.
# - user_id() returns 3.
#
# **Watch out.** Catching only the parsing error and missing a document with the wrong shape.

# %%
assert user_id('{"user":{"id":3}}') == 3
assert user_id('bad') == None
assert user_id('{}') == None
assert user_id('null') == None
print('All 4 tests passed')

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
    import csv, io
    return [r['name'] for r in csv.DictReader(io.StringIO(text))]

# **Why it works.** A CSV reader respects quoted fields. Splitting at every comma would corrupt names.
#
# **Steps for the first case**
# - Check the first case: names('name\n"A,B"\nC').
# - Call names() with text = 'name\n"A,B"\nC'.
# - Line 3: r becomes {'name': 'A,B'}.
# - Line 3: r becomes {'name': 'C'}.
# - Line 3 raises StopIteration: .
# - names() returns ['A,B', 'C'].
#
# **Watch out.** Splitting each line at the comma, which cuts the quoted name in two.

# %%
assert names('name\n"A,B"\nC') == ['A,B', 'C']
assert names('name\n') == []
assert names('') == []
print('All 3 tests passed')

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
    s = 0
    for line in text.splitlines():
        try:
            s += int(line)
        except ValueError:
            continue
    return s

# **Why it works.** Catch conversion failures per row so later lines are still processed.
#
# **Steps for the first case**
# - Check the first case: report('3\nX\n4').
# - Call report() with text = '3\nX\n4'.
# - Line 2: s becomes 0.
# - Line 3: line becomes '3'.
# - Line 5: s becomes 3.
# - Line 3: line becomes 'X'.
# - Line 5 raises ValueError: invalid literal for int() with base 10: 'X'.
# - Line 3: line becomes '4'.
# - Line 5: s becomes 7.
# - report() returns 7.
#
# **Watch out.** Putting the try around the loop, which abandons the rest of the report.

# %%
assert report('3\nX\n4') == 7
assert report('') == 0
assert report('0\n-1') == -1
print('All 3 tests passed')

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
    import json
    return json.loads(json.dumps(data, ensure_ascii=False))

# **Why it works.** Encoding yields text. Decoding restores JSON-compatible structures.
#
# **Steps for the first case**
# - Check the first case: restore({'a': ['é']}).
# - Call restore() with data = {'a': ['é']}.
# - restore() returns {'a': ['é']}.
#
# **Watch out.** Leaving the data as text by calling dumps without loads.

# %%
assert restore({'a': ['é']}) == {'a': ['é']}
assert restore({}) == {}
assert restore([1, 2]) == [1, 2]
print('All 3 tests passed')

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
def classify(a, b):
    try:
        return int(a) // int(b)
    except (ValueError, ZeroDivisionError) as e:
        return type(e).__name__

# **Why it works.** Conversion happens before division. The first failed operation determines the exception.
#
# **Steps for the first case**
# - Check the first case: classify('6', '2').
# - Call classify() with a = '6', b = '2'.
# - classify() returns 3.
#
# **Watch out.** Expecting ZeroDivisionError for 'x' and '0'. The conversion of a fails first.

# %%
assert classify('6', '2') == 3
assert classify('x', '0') == 'ValueError'
assert classify('3', '0') == 'ZeroDivisionError'
print('All 3 tests passed')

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
    for line in reversed(text.splitlines()):
        try:
            v = int(line)
        except ValueError:
            continue
        if v > 0:
            return v
    return None

# **Why it works.** Search backward and return at the first acceptable value.
#
# **Steps for the first case**
# - Check the first case: last('4\n-3\nerr\n5').
# - Call last() with text = '4\n-3\nerr\n5'.
# - Line 2: line becomes '5'.
# - Line 4: v becomes 5.
# - Line 7: the condition is True.
# - last() returns 5.
#
# **Watch out.** Searching from the start and returning the first valid amount.

# %%
assert last('4\n-3\nerr\n5') == 5
assert last('') == None
assert last('x\n-2') == None
print('All 3 tests passed')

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
def log(text, event):
    from io import StringIO
    f = StringIO(text)
    f.seek(0, 2)
    f.write(event + '\n')
    return f.getvalue()

# **Why it works.** Seek to the end of the existing stream before writing.
#
# **Steps for the first case**
# - Check the first case: log('A\n', 'B').
# - Call log() with text = 'A\n', event = 'B'.
# - Line 3: f becomes _io.StringIO object.
# - log() returns 'A\nB\n'.
#
# **Watch out.** Writing at the start of the stream, which overwrites the existing text.

# %%
assert log('A\n', 'B') == 'A\nB\n'
assert log('', 'X') == 'X\n'
print('All 2 tests passed')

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
    try:
        return raw.decode('utf8')
    except UnicodeDecodeError:
        return 'INVALID'

# **Why it works.** Handle invalid sequences explicitly rather than dropping bytes.
#
# **Steps for the first case**
# - Check the first case: decode(b'abc').
# - Call decode() with raw = b'abc'.
# - decode() returns 'abc'.
#
# **Watch out.** Using errors='ignore', which hides the damage.

# %%
assert decode(b'abc') == 'abc'
assert decode(b'\xff') == 'INVALID'
assert decode(b'') == ''
print('All 3 tests passed')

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
    import csv, io
    s = bad = 0
    for r in csv.DictReader(io.StringIO(text)):
        try:
            s += int(r['qty']) * int(r['price'])
        except (ValueError, KeyError, TypeError):
            bad += 1
    return (s, bad)

# **Why it works.** Read both fields before updating the aggregate. Empty and missing fields need recovery.
#
# **Steps for the first case**
# - Check the first case: sales('qty,price\n2,4\nx,1').
# - Call sales() with text = 'qty,price\n2,4\nx,1'.
# - Line 3: s becomes 0.
# - Line 3: bad becomes 0.
# - Line 4: r becomes {'qty': '2', 'price': '4'}.
# - Line 6: s becomes 8.
# - Line 4: r becomes {'qty': 'x', 'price': '1'}.
# - Line 6 raises ValueError: invalid literal for int() with base 10: 'x'.
# - Line 8: bad becomes 1.
# - Line 4 raises StopIteration: .
# - sales() returns (8, 1).
#
# **Watch out.** Increasing the total before both fields have been converted.

# %%
assert sales('qty,price\n2,4\nx,1') == (8, 1)
assert sales('qty,price\n') == (0, 0)
assert sales('qty,price\n3,') == (0, 1)
print('All 3 tests passed')

# ## Self-assessment
# - Which task took the longest, and which rule would have helped?
# - Repeat every task you could not finish without looking at the solution, on a different day.
# - Move on when you can solve four out of five tasks unaided.

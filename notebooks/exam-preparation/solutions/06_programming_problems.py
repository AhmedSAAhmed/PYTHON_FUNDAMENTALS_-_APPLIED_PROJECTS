# # Programming problems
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

# ### R01. Calculate parcel cost of 8 for the first kg plus 3 for each started extra kg, zero for nonpositive weight
# Intermediate / 5 marks / about 10 minutes / Integers and floats
#
# Calculate parcel cost of 8 for the first kg plus 3 for each started extra kg, zero for nonpositive weight.
#
# Signature: `post(kg)`
#
# Argument types in the tests: float or int. Return the result and do not print it.
#
# Sample results:
# - `post(1.2)` returns `11`
# - `post(0)` returns `0`

# %%
def post(kg):
    import math
    return 0 if kg <= 0 else 8 + 3 * (math.ceil(kg) - 1)

# **Why it works.** Round weight up before removing the included kilogram.
#
# **Steps for the first case**
# - Check the first case: post(1.2).
# - Call post() with kg = 1.2.
# - Line 3: the condition is False.
# - post() returns 11.
#
# **Watch out.** Charging 3 for the first kilogram as well as the 8.

# %%
assert post(1.2) == 11
assert post(0) == 0
assert post(1) == 8
assert post(3) == 14
print('All 4 tests passed')

# ### R02. Return minimum buses of capacity k for n riders, None if capacity is not positive
# Intermediate / 5 marks / about 10 minutes / Arithmetic and logical operators
#
# Return minimum buses of capacity k for n riders, None if capacity is not positive.
#
# Signature: `buses(n,k)`
#
# Argument types in the tests: int, int. Return the result and do not print it.
#
# Sample results:
# - `buses(20, 6)` returns `4`
# - `buses(0, 8)` returns `0`

# %%
def buses(n, k):
    return (n + k - 1) // k if k > 0 else None

# **Why it works.** Add one less than capacity to implement integer ceiling for a nonnegative group.
#
# **Steps for the first case**
# - Check the first case: buses(20, 6).
# - Call buses() with n = 20, k = 6.
# - Line 2: the condition is True.
# - buses() returns 4.
#
# **Watch out.** Using n // k, which leaves the last riders without a bus.

# %%
assert buses(20, 6) == 4
assert buses(0, 8) == 0
assert buses(4, 0) == None
assert buses(6, 3) == 2
print('All 4 tests passed')

# ### R03. Classify tickets as free below 5, reduced under 16 or from 65, standard otherwise, invalid below zero
# Challenging / 8 marks / about 16 minutes / If, elif and else statements
#
# Classify tickets as free below 5, reduced under 16 or from 65, standard otherwise, invalid below zero.
#
# Signature: `ticket(age)`
#
# Argument types in the tests: int. Return the result and do not print it.
#
# Sample results:
# - `ticket(65)` returns `'reduced'`
# - `ticket(5)` returns `'reduced'`

# %%
def ticket(age):
    if age < 0:
        return 'invalid'
    if age < 5:
        return 'free'
    return 'reduced' if age < 16 or age >= 65 else 'standard'

# **Why it works.** Reject negative ages before checking the free tier.
#
# **Steps for the first case**
# - Check the first case: ticket(65).
# - Call ticket() with age = 65.
# - Line 2: the condition is False.
# - Line 4: the condition is False.
# - Line 6: the condition is True.
# - ticket() returns 'reduced'.
#
# **Watch out.** Testing for under 16 before testing for under 5.

# %%
assert ticket(65) == 'reduced'
assert ticket(5) == 'reduced'
assert ticket(16) == 'standard'
assert ticket(4) == 'free'
assert ticket(-1) == 'invalid'
print('All 5 tests passed')

# ### R04. Hide all but the final four characters of a label
# Intermediate / 5 marks / about 10 minutes / Strings and string manipulation
#
# Hide all but the final four characters of a label.
#
# Signature: `mask(s)`
#
# Argument types in the tests: str. Return the result and do not print it.
#
# Sample results:
# - `mask('123456')` returns `'**3456'`
# - `mask('abcd')` returns `'abcd'`

# %%
def mask(s):
    return '*' * max(0, len(s) - 4) + s[-4:]

# **Why it works.** Keep a suffix and mask only the excess length.
#
# **Steps for the first case**
# - Check the first case: mask('123456').
# - Call mask() with s = '123456'.
# - mask() returns '**3456'.
#
# **Watch out.** Writing s[-4:] with no protection for the mask length of short labels.

# %%
assert mask('123456') == '**3456'
assert mask('abcd') == 'abcd'
assert mask('') == ''
assert mask('abc') == 'abc'
print('All 4 tests passed')

# ### R05. Produce numbered receipt lines with two decimal places separated by newlines
# Challenging / 8 marks / about 16 minutes / Input and output
#
# Produce numbered receipt lines with two decimal places separated by newlines.
#
# Signature: `receipt(a)`
#
# Argument types in the tests: list. Return the result and do not print it.
#
# Sample results:
# - `receipt([4, 1.5])` returns `'1. 4.00\n2. 1.50'`
# - `receipt([])` returns `''`

# %%
def receipt(a):
    return '\n'.join((f'{i}. {n:.2f}' for i, n in enumerate(a, 1)))

# **Why it works.** Format each value before joining to avoid a trailing line break.
#
# **Steps for the first case**
# - Check the first case: receipt([4, 1.5]).
# - Call receipt() with a = [4, 1.5].
# - Line 2: i becomes 1.
# - Line 2: n becomes 4.
# - Line 2: i becomes 2.
# - Line 2: n becomes 1.5.
# - receipt() returns '1. 4.00\n2. 1.50'.
#
# **Watch out.** Adding a newline after the last line.

# %%
assert receipt([4, 1.5]) == '1. 4.00\n2. 1.50'
assert receipt([]) == ''
assert receipt([0]) == '1. 0.00'
print('All 3 tests passed')

# ### R06. Find the longest streak of strictly positive readings
# Challenging / 8 marks / about 16 minutes / For loops
#
# Find the longest streak of strictly positive readings.
#
# Signature: `streak(a)`
#
# Argument types in the tests: list. Return the result and do not print it.
#
# Sample results:
# - `streak([1, 2, 0, 4])` returns `2`
# - `streak([])` returns `0`

# %%
def streak(a):
    best = now = 0
    for v in a:
        now = now + 1 if v > 0 else 0
        best = max(best, now)
    return best

# **Why it works.** Keep the best result separate from the current streak so a later zero cannot erase it.
#
# **Steps for the first case**
# - Check the first case: streak([1, 2, 0, 4]).
# - Call streak() with a = [1, 2, 0, 4].
# - Line 2: best becomes 0.
# - Line 2: now becomes 0.
# - Line 3: v becomes 1.
# - Line 4: now becomes 1.
# - Line 4: the condition is True.
# - Line 5: best becomes 1.
# - Line 3: v becomes 2.
# - Line 4: now becomes 2.
# - The same pattern continues for 8 more steps.
# - streak() returns 2.
#
# **Watch out.** Resetting the best value together with the current streak.

# %%
assert streak([1, 2, 0, 4]) == 2
assert streak([]) == 0
assert streak([-2, 1, 1, 1]) == 3
print('All 3 tests passed')

# **Another approach.** It passes the same tests.

# %%
def streak(a):
    runs = "".join("+" if v > 0 else " " for v in a).split()
    return max(map(len, runs), default=0)

assert streak([1, 2, 0, 4]) == 2
assert streak([]) == 0
assert streak([-2, 1, 1, 1]) == 3

# ### R07. Return the number of digits in a signed integer without converting to text
# Challenging / 8 marks / about 16 minutes / While loops
#
# Return the number of digits in a signed integer without converting to text.
#
# Signature: `digits(n)`
#
# Argument types in the tests: int. Return the result and do not print it.
#
# Sample results:
# - `digits(-1200)` returns `4`
# - `digits(0)` returns `1`

# %%
def digits(n):
    n = abs(n)
    k = 1
    while n >= 10:
        n //= 10
        k += 1
    return k

# **Why it works.** Zero occupies one position. Each floor division removes one remaining digit.
#
# **Steps for the first case**
# - Check the first case: digits(-1200).
# - Call digits() with n = -1200.
# - Line 2: n becomes 1200.
# - Line 3: k becomes 1.
# - Line 4: the condition is True.
# - Line 5: n becomes 120.
# - Line 6: k becomes 2.
# - Line 4: the condition is True.
# - Line 5: n becomes 12.
# - Line 6: k becomes 3.
# - The same pattern continues for 4 more steps.
# - digits() returns 4.
#
# **Watch out.** Returning 0 for the number 0, which has one digit.

# %%
assert digits(-1200) == 4
assert digits(0) == 1
assert digits(7) == 1
print('All 3 tests passed')

# ### R08. List pairs of different indices in ascending order whose values sum to a target
# Challenging / 8 marks / about 16 minutes / Nested loops
#
# List pairs of different indices in ascending order whose values sum to a target.
#
# Signature: `pairs(a,t)`
#
# Argument types in the tests: list, int. Return the result and do not print it.
#
# Sample results:
# - `pairs([1, 2, 2, 3], 4)` returns `[(0, 3), (1, 2)]`
# - `pairs([], 0)` returns `[]`

# %%
def pairs(a, t):
    return [(i, j) for i in range(len(a)) for j in range(i + 1, len(a)) if a[i] + a[j] == t]

# **Why it works.** Starting j after i avoids duplicates and prevents using a position twice.
#
# **Steps for the first case**
# - Check the first case: pairs([1, 2, 2, 3], 4).
# - Call pairs() with a = [1, 2, 2, 3], t = 4.
# - Line 2: i becomes 0.
# - Line 2: j becomes 1.
# - Line 2: j becomes 2.
# - Line 2: j becomes 3.
# - Line 2: i becomes 1.
# - Line 2: j becomes 2.
# - Line 2: j becomes 3.
# - Line 2: i becomes 2.
# - Line 2: i becomes 3.
# - pairs() returns [(0, 3), (1, 2)].
#
# **Watch out.** Starting j at 0, which gives every pair twice and pairs an item with itself.

# %%
assert pairs([1, 2, 2, 3], 4) == [(0, 3), (1, 2)]
assert pairs([], 0) == []
assert pairs([2, 2, 2], 4) == [(0, 1), (0, 2), (1, 2)]
print('All 3 tests passed')

# ### R09. Process a queue until STOP, omit blank entries and preserve other strings
# Challenging / 8 marks / about 16 minutes / Break and continue
#
# Process a queue until STOP, omit blank entries and preserve other strings.
#
# Signature: `queue(a)`
#
# Argument types in the tests: list. Return the result and do not print it.
#
# Sample results:
# - `queue(['a', '', 'b', 'STOP', 'c'])` returns `['a', 'b']`
# - `queue([])` returns `[]`

# %%
def queue(a):
    out = []
    for v in a:
        if v == 'STOP':
            break
        if not v:
            continue
        out.append(v)
    return out

# **Why it works.** Check the sentinel before recording an entry. Continue skips only blanks.
#
# **Steps for the first case**
# - Check the first case: queue(['a', '', 'b', 'STOP', 'c']).
# - Call queue() with a = ['a', '', 'b', 'STOP', 'c'].
# - Line 2: out becomes [].
# - Line 3: v becomes 'a'.
# - Line 4: the condition is False.
# - Line 6: the condition is False.
# - Line 8: out becomes ['a'].
# - Line 3: v becomes ''.
# - Line 4: the condition is False.
# - Line 6: the condition is True.
# - The same pattern continues for 6 more steps.
# - queue() returns ['a', 'b'].
#
# **Watch out.** Using continue for STOP as well, which lets the entries after it through.

# %%
assert queue(['a', '', 'b', 'STOP', 'c']) == ['a', 'b']
assert queue([]) == []
assert queue(['STOP']) == []
print('All 3 tests passed')

# ### R10. Generate ticket codes for rows A through C and seats 1 to n in row order
# Intermediate / 5 marks / about 10 minutes / Range
#
# Generate ticket codes for rows A through C and seats 1 to n in row order.
#
# Signature: `seats(n)`
#
# Argument types in the tests: int. Return the result and do not print it.
#
# Sample results:
# - `seats(2)` returns `['A1', 'A2', 'B1', 'B2', 'C1', 'C2']`
# - `seats(0)` returns `[]`

# %%
def seats(n):
    return [r + str(i) for r in 'ABC' for i in range(1, n + 1)]

# **Why it works.** Place the row loop first so each row stays together.
#
# **Steps for the first case**
# - Check the first case: seats(2).
# - Call seats() with n = 2.
# - Line 2: r becomes 'A'.
# - Line 2: i becomes 1.
# - Line 2: i becomes 2.
# - Line 2: r becomes 'B'.
# - Line 2: i becomes 1.
# - Line 2: i becomes 2.
# - Line 2: r becomes 'C'.
# - Line 2: i becomes 1.
# - Line 2: i becomes 2.
# - seats() returns ['A1', 'A2', 'B1', 'B2', 'C1', 'C2'].
#
# **Watch out.** Putting the seat loop outside, which changes the order of the codes.

# %%
assert seats(2) == ['A1', 'A2', 'B1', 'B2', 'C1', 'C2']
assert seats(0) == []
assert seats(1) == ['A1', 'B1', 'C1']
print('All 3 tests passed')

# ### R11. Combine two sorted price lists into one ordered list retaining duplicates
# Intermediate / 5 marks / about 10 minutes / Lists
#
# Combine two sorted price lists into one ordered list retaining duplicates.
#
# Signature: `prices(a,b)`
#
# Argument types in the tests: list, list. Return the result and do not print it.
#
# Sample results:
# - `prices([2, 4], [1, 2])` returns `[1, 2, 2, 4]`
# - `prices([], [4])` returns `[4]`

# %%
def prices(a, b):
    return sorted(a + b)

# **Why it works.** Concatenation preserves every record. A set would lose tied prices.
#
# **Steps for the first case**
# - Check the first case: prices([2, 4], [1, 2]).
# - Call prices() with a = [2, 4], b = [1, 2].
# - prices() returns [1, 2, 2, 4].
#
# **Watch out.** Joining through a set, which removes equal prices.

# %%
assert prices([2, 4], [1, 2]) == [1, 2, 2, 4]
assert prices([], [4]) == [4]
assert prices([], []) == []
print('All 3 tests passed')

# **Another approach.** It passes the same tests.

# %%
def prices(a, b):
    out, i, j = [], 0, 0
    while i < len(a) and j < len(b):
        if a[i] <= b[j]:
            out.append(a[i])
            i += 1
        else:
            out.append(b[j])
            j += 1
    return out + a[i:] + b[j:]

assert prices([2, 4], [1, 2]) == [1, 2, 2, 4]
assert prices([], [4]) == [4]
assert prices([], []) == []

# ### R12. Return the best player and score, earliest entry wins ties or None
# Intermediate / 5 marks / about 10 minutes / Tuples
#
# Return the best player and score, earliest entry wins ties or None.
#
# Signature: `winner(rows)`
#
# Argument types in the tests: list. Return the result and do not print it.
#
# Sample results:
# - `winner([('A', 3), ('B', 3)])` returns `('A', 3)`
# - `winner([])` returns `None`

# %%
def winner(rows):
    return max(rows, key=lambda x: x[1], default=None)

# **Why it works.** Compare by the score only. Max retains the earliest maximum.
#
# **Steps for the first case**
# - Check the first case: winner([('A', 3), ('B', 3)]).
# - Call winner() with rows = [('A', 3), ('B', 3)].
# - winner() returns ('A', 3).
#
# **Watch out.** Using >= while searching, which returns the last of the tied players.

# %%
assert winner([('A', 3), ('B', 3)]) == ('A', 3)
assert winner([]) == None
assert winner([('X', -2)]) == ('X', -2)
print('All 3 tests passed')

# ### R13. List sorted participants registered for exactly one of two events
# Intermediate / 5 marks / about 10 minutes / Sets
#
# List sorted participants registered for exactly one of two events.
#
# Signature: `exclusive(a,b)`
#
# Argument types in the tests: list, list. Return the result and do not print it.
#
# Sample results:
# - `exclusive(['A', 'B'], ['B', 'C'])` returns `['A', 'C']`
# - `exclusive([], [])` returns `[]`

# %%
def exclusive(a, b):
    return sorted(set(a) ^ set(b))

# **Why it works.** Symmetric difference removes overlap and sorting makes order deterministic.
#
# **Steps for the first case**
# - Check the first case: exclusive(['A', 'B'], ['B', 'C']).
# - Call exclusive() with a = ['A', 'B'], b = ['B', 'C'].
# - exclusive() returns ['A', 'C'].
#
# **Watch out.** Returning the union, which includes people registered for both.

# %%
assert exclusive(['A', 'B'], ['B', 'C']) == ['A', 'C']
assert exclusive([], []) == []
assert exclusive([1, 1], [2]) == [1, 2]
print('All 3 tests passed')

# ### R14. Group delivery codes by first letter, skipping empty labels
# Challenging / 8 marks / about 16 minutes / Dictionaries
#
# Group delivery codes by first letter, skipping empty labels.
#
# Signature: `routes(a)`
#
# Argument types in the tests: list. Return the result and do not print it.
#
# Sample results:
# - `routes(['A1', 'B2', 'A3'])` returns `{'A': ['A1', 'A3'], 'B': ['B2']}`
# - `routes([''])` returns `{}`

# %%
def routes(a):
    d = {}
    for s in a:
        if s:
            d.setdefault(s[0], []).append(s)
    return d

# **Why it works.** Each first letter owns a separate list. Guard against indexing an empty string.
#
# **Steps for the first case**
# - Check the first case: routes(['A1', 'B2', 'A3']).
# - Call routes() with a = ['A1', 'B2', 'A3'].
# - Line 2: d becomes {}.
# - Line 3: s becomes 'A1'.
# - Line 4: the condition is True.
# - Line 5: d becomes {'A': ['A1']}.
# - Line 3: s becomes 'B2'.
# - Line 4: the condition is True.
# - Line 5: d becomes {'A': ['A1'], 'B': ['B2']}.
# - Line 3: s becomes 'A3'.
# - The same pattern continues for 2 more steps.
# - routes() returns {'A': ['A1', 'A3'], 'B': ['B2']}.
#
# **Watch out.** Reading s[0] before checking that s is not empty.

# %%
assert routes(['A1', 'B2', 'A3']) == {'A': ['A1', 'A3'], 'B': ['B2']}
assert routes(['']) == {}
assert routes([]) == {}
print('All 3 tests passed')

# ### R15. Split a message into chunks of width k, returning None for invalid width
# Challenging / 8 marks / about 16 minutes / Indexing and slicing
#
# Split a message into chunks of width k, returning None for invalid width.
#
# Signature: `chunks(s,k)`
#
# Argument types in the tests: str, int. Return the result and do not print it.
#
# Sample results:
# - `chunks('abcde', 2)` returns `['ab', 'cd', 'e']`
# - `chunks('', 3)` returns `[]`

# %%
def chunks(s, k):
    return [s[i:i + k] for i in range(0, len(s), k)] if k > 0 else None

# **Why it works.** Stride by a fixed width and let slicing keep the final short portion.
#
# **Steps for the first case**
# - Check the first case: chunks('abcde', 2).
# - Call chunks() with s = 'abcde', k = 2.
# - Line 2: the condition is True.
# - Line 2: i becomes 0.
# - Line 2: i becomes 2.
# - Line 2: i becomes 4.
# - chunks() returns ['ab', 'cd', 'e'].
#
# **Watch out.** Forgetting the test for a width of 0, which makes range raise ValueError.

# %%
assert chunks('abcde', 2) == ['ab', 'cd', 'e']
assert chunks('', 3) == []
assert chunks('tea', 0) == None
print('All 3 tests passed')

# ### R16. Return sorted names of students with average at least 70, skipping missing scores
# Challenging / 8 marks / about 16 minutes / List comprehensions
#
# Return sorted names of students with average at least 70, skipping missing scores.
#
# Signature: `passed(d)`
#
# Argument types in the tests: dict. Return the result and do not print it.
#
# Sample results:
# - `passed({'Jo': [60, 80], 'Bo': []})` returns `['Jo']`
# - `passed({})` returns `[]`

# %%
def passed(d):
    return sorted((k for k, a in d.items() if a and sum(a) / len(a) >= 70))

# **Why it works.** Short-circuit the empty list before division.
#
# **Steps for the first case**
# - Check the first case: passed({'Jo': [60, 80], 'Bo': []}).
# - Call passed() with d = {'Jo': [60, 80], 'Bo': []}.
# - Line 2: k becomes 'Jo'.
# - Line 2: a becomes [60, 80].
# - Line 2: k becomes 'Bo'.
# - Line 2: a becomes [].
# - passed() returns ['Jo'].
#
# **Watch out.** Dividing by the length of an empty list of scores.

# %%
assert passed({'Jo': [60, 80], 'Bo': []}) == ['Jo']
assert passed({}) == []
assert passed({'A': [69]}) == []
print('All 3 tests passed')

# ### R17. Apply a price change to copies of flat product dictionaries
# Challenging / 8 marks / about 16 minutes / Mutability and immutability
#
# Apply a price change to copies of flat product dictionaries.
#
# Signature: `revise(rows,delta)`
#
# Argument types in the tests: list, int. Return the result and do not print it.
#
# Sample results:
# - `revise([{'p': 4}], 2)` returns `[{'p': 6}]`
# - `revise([], 1)` returns `[]`

# %%
def revise(rows, delta):
    return [dict(r, p=r['p'] + delta) for r in rows]

# **Why it works.** Copy each row before substituting the revised field.
#
# **Steps for the first case**
# - Check the first case: revise([{'p': 4}], 2).
# - Call revise() with rows = [{'p': 4}], delta = 2.
# - Line 2: r becomes {'p': 4}.
# - revise() returns [{'p': 6}].
#
# **Watch out.** Changing r['p'] directly, which alters the caller's records.

# %%
assert revise([{'p': 4}], 2) == [{'p': 6}]
assert revise([], 1) == []
assert revise([{'p': 10, 'id': 2}], -2) == [{'p': 8, 'id': 2}]
print('All 3 tests passed')

# ### R18. Apply tiered billing, first ten units at base rate and extras at twice the rate
# Intermediate / 5 marks / about 10 minutes / Parameters and arguments
#
# Apply tiered billing, first ten units at base rate and extras at twice the rate.
#
# Signature: `charge(n,base)`
#
# Argument types in the tests: int, int. Return the result and do not print it.
#
# Sample results:
# - `charge(12, 3)` returns `42`
# - `charge(10, 4)` returns `40`

# %%
def charge(n, base):
    return base * (min(n, 10) + 2 * max(0, n - 10))

# **Why it works.** Only excess units attract the higher rate.
#
# **Steps for the first case**
# - Check the first case: charge(12, 3).
# - Call charge() with n = 12, base = 3.
# - charge() returns 42.
#
# **Watch out.** Charging the double rate on all the units once the total passes ten.

# %%
assert charge(12, 3) == 42
assert charge(10, 4) == 40
assert charge(0, 1) == 0
print('All 3 tests passed')

# ### R19. Report net cash and the number of withdrawals from signed transfers
# Intermediate / 5 marks / about 10 minutes / Return values
#
# Report net cash and the number of withdrawals from signed transfers.
#
# Signature: `cash(a)`
#
# Argument types in the tests: list. Return the result and do not print it.
#
# Sample results:
# - `cash([10, -2, -3])` returns `(5, 2)`
# - `cash([])` returns `(0, 0)`

# %%
def cash(a):
    return (sum(a), sum((v < 0 for v in a)))

# **Why it works.** Each negative entry contributes one to the count regardless of magnitude.
#
# **Steps for the first case**
# - Check the first case: cash([10, -2, -3]).
# - Call cash() with a = [10, -2, -3].
# - Line 2: v becomes 10.
# - Line 2: v becomes -2.
# - Line 2: v becomes -3.
# - cash() returns (5, 2).
#
# **Watch out.** Counting zero as a withdrawal.

# %%
assert cash([10, -2, -3]) == (5, 2)
assert cash([]) == (0, 0)
assert cash([0, 1]) == (1, 0)
print('All 3 tests passed')

# ### R20. Calculate maximum nesting depth where scalars have depth zero and empty lists depth one
# Challenging / 8 marks / about 16 minutes / Recursion
#
# Calculate maximum nesting depth where scalars have depth zero and empty lists depth one.
#
# Signature: `depth(x)`
#
# Argument types in the tests: int or list. Return the result and do not print it.
#
# Sample results:
# - `depth([1, [2, []]])` returns `3`
# - `depth([])` returns `1`

# %%
def depth(x):
    if not isinstance(x, list):
        return 0
    return 1 + max((depth(i) for i in x), default=0)

# **Why it works.** Descend one level per list and use zero when there are no children.
#
# **Steps for the first case**
# - Check the first case: depth([1, [2, []]]).
# - Call depth() with x = [1, [2, []]].
# - Line 2: the condition is False.
# - Call depth() with x = 1.
# - Line 2: the condition is True.
# - depth() returns 0.
# - Call depth() with x = [2, []].
# - Line 2: the condition is False.
# - Call depth() with x = 2.
# - Line 2: the condition is True.
# - The same pattern continues for 5 more steps.
# - depth() returns 3.
#
# **Watch out.** Forgetting that an empty list still counts as one level.

# %%
assert depth([1, [2, []]]) == 3
assert depth([]) == 1
assert depth(3) == 0
print('All 3 tests passed')

# ### R21. Parse price strings, counting invalid entries separately from the total
# Challenging / 8 marks / about 16 minutes / Exceptions
#
# Parse price strings, counting invalid entries separately from the total.
#
# Signature: `audit(a)`
#
# Argument types in the tests: list. Return the result and do not print it.
#
# Sample results:
# - `audit(['2', 'bad', '3'])` returns `(5, 1)`
# - `audit([])` returns `(0, 0)`

# %%
def audit(a):
    s = bad = 0
    for v in a:
        try:
            s += int(v)
        except ValueError:
            bad += 1
    return (s, bad)

# **Why it works.** Keep the handler inside the loop so one bad field cannot cancel the batch.
#
# **Steps for the first case**
# - Check the first case: audit(['2', 'bad', '3']).
# - Call audit() with a = ['2', 'bad', '3'].
# - Line 2: s becomes 0.
# - Line 2: bad becomes 0.
# - Line 3: v becomes '2'.
# - Line 5: s becomes 2.
# - Line 3: v becomes 'bad'.
# - Line 5 raises ValueError: invalid literal for int() with base 10: 'bad'.
# - Line 7: bad becomes 1.
# - Line 3: v becomes '3'.
# - Line 5: s becomes 5.
# - audit() returns (5, 1).
#
# **Watch out.** Placing the try around the whole loop, which stops at the first bad price.

# %%
assert audit(['2', 'bad', '3']) == (5, 1)
assert audit([]) == (0, 0)
assert audit(['0', '-1', 'x']) == (-1, 1)
print('All 3 tests passed')

# ### R22. Return a safe percentage or None for a zero divisor or invalid text
# Challenging / 8 marks / about 16 minutes / Try and except
#
# Return a safe percentage or None for a zero divisor or invalid text.
#
# Signature: `percent(a,b)`
#
# Argument types in the tests: str, str. Return the result and do not print it.
#
# Sample results:
# - `percent('3', '4')` returns `75.0`
# - `percent('1', '0')` returns `None`

# %%
def percent(a, b):
    try:
        return float(a) * 100 / float(b)
    except (ValueError, ZeroDivisionError):
        return None

# **Why it works.** Both conversion and division may fail for different reasons.
#
# **Steps for the first case**
# - Check the first case: percent('3', '4').
# - Call percent() with a = '3', b = '4'.
# - percent() returns 75.0.
#
# **Watch out.** Catching only ZeroDivisionError, although float can fail as well.

# %%
assert percent('3', '4') == 75.0
assert percent('1', '0') == None
assert percent('x', '4') == None
print('All 3 tests passed')

# ### R23. Check whether a roster has distinct nonblank identifiers ignoring case and outer spaces
# Challenging / 8 marks / about 16 minutes / Testing and assertions
#
# Check whether a roster has distinct nonblank identifiers ignoring case and outer spaces.
#
# Signature: `valid(a)`
#
# Argument types in the tests: list. Return the result and do not print it.
#
# Sample results:
# - `valid([' A', 'a'])` returns `False`
# - `valid([])` returns `True`

# %%
def valid(a):
    keys = [s.strip().lower() for s in a]
    return all(keys) and len(set(keys)) == len(keys)

# **Why it works.** Validate normalized values and compare distinct and original counts.
#
# **Steps for the first case**
# - Check the first case: valid([' A', 'a']).
# - Call valid() with a = [' A', 'a'].
# - Line 2: s becomes ' A'.
# - Line 2: s becomes 'a'.
# - valid() returns False.
#
# **Watch out.** Comparing the raw text, so that ' A' and 'a' look different.

# %%
assert valid([' A', 'a']) == False
assert valid([]) == True
assert valid(['x', ' ']) == False
assert valid(['ab']) == True
print('All 4 tests passed')

# ### R24. Find the total of the two diagonals of a square matrix counting the center once
# Challenging / 8 marks / about 16 minutes / Nested loops
#
# Find the total of the two diagonals of a square matrix counting the center once.
#
# Signature: `cross(a)`
#
# Argument types in the tests: list. Return the result and do not print it.
#
# Sample results:
# - `cross([[1, 2], [3, 4]])` returns `10`
# - `cross([[5]])` returns `5`

# %%
def cross(a):
    n = len(a)
    return sum((a[i][j] for i in range(n) for j in {i, n - 1 - i}))

# **Why it works.** A set of the two column positions collapses the shared center.
#
# **Steps for the first case**
# - Check the first case: cross([[1, 2], [3, 4]]).
# - Call cross() with a = [[1, 2], [3, 4]].
# - Line 2: n becomes 2.
# - Line 3: i becomes 0.
# - Line 3: j becomes 0.
# - Line 3: j becomes 1.
# - Line 3: i becomes 1.
# - Line 3: j becomes 0.
# - Line 3: j becomes 1.
# - cross() returns 10.
#
# **Watch out.** Adding both diagonals and counting the centre of an odd-sized matrix twice.

# %%
assert cross([[1, 2], [3, 4]]) == 10
assert cross([[5]]) == 5
assert cross([]) == 0
print('All 3 tests passed')

# **Another approach.** It passes the same tests.

# %%
def cross(a):
    n = len(a)
    total = sum(a[i][i] + a[i][n - 1 - i] for i in range(n))
    return total - a[n // 2][n // 2] if n % 2 else total

assert cross([[1, 2], [3, 4]]) == 10
assert cross([[5]]) == 5
assert cross([]) == 0

# ### R25. Reconcile a stock dictionary with signed movements, rejecting any intermediate negative count
# Challenging / 8 marks / about 16 minutes / Dictionaries
#
# Reconcile a stock dictionary with signed movements, rejecting any intermediate negative count. Return None when the input is refused or there is no result.
#
# Signature: `reconcile(d,moves)`
#
# Argument types in the tests: dict, list. Return the result and do not print it.
#
# Sample results:
# - `reconcile({'a': 3}, [('a', -2)])` returns `{'a': 1}`
# - `reconcile({}, [('b', -1), ('b', 2)])` returns `None`

# %%
def reconcile(d, moves):
    stock = d.copy()
    for k, v in moves:
        stock[k] = stock.get(k, 0) + v
        if stock[k] < 0:
            return None
    return stock

# **Why it works.** Check the balance after every movement. A later delivery cannot legitimize an earlier shortfall.
#
# **Steps for the first case**
# - Check the first case: reconcile({'a': 3}, [('a', -2)]).
# - Call reconcile() with d = {'a': 3}, moves = [('a', -2)].
# - Line 2: stock becomes {'a': 3}.
# - Line 3: k becomes 'a'.
# - Line 3: v becomes -2.
# - Line 4: stock becomes {'a': 1}.
# - Line 5: the condition is False.
# - reconcile() returns {'a': 1}.
#
# **Watch out.** Testing only the final stock, which hides a shortage in the middle.

# %%
assert reconcile({'a': 3}, [('a', -2)]) == {'a': 1}
assert reconcile({}, [('b', -1), ('b', 2)]) == None
assert reconcile({}, []) == {}
print('All 3 tests passed')

# ## Self-assessment
# - Which task took the longest, and which rule would have helped?
# - Repeat every task you could not finish without looking at the solution, on a different day.
# - Move on when you can solve four out of five tasks unaided.

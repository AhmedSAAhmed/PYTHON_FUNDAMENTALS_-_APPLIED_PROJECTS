# # Write functions independently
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

# ### W01. Test whether an integer is prime
# Challenging / 8 marks / about 16 minutes / For loops
#
# Test whether an integer is prime.
#
# Signature: `prime(n)`
#
# Argument types in the tests: int. Return the result and do not print it.
#
# Sample results:
# - `prime(2)` returns `True`
# - `prime(1)` returns `False`

# %%
def prime(n):
    if n < 2:
        return False
    for d in range(2, int(n ** 0.5) + 1):
        if n % d == 0:
            return False
    return True

# **Why it works.** A factor pair has a smaller member at most the square root. Include that endpoint for perfect squares.
#
# **Steps for the first case**
# - Check the first case: prime(2).
# - Call prime() with n = 2.
# - Line 2: the condition is False.
# - prime() returns True.
#
# **Watch out.** Stopping the divisor loop before the square root, which makes 49 look prime. Also check 1 and negative numbers.

# %%
assert prime(2) == True
assert prime(1) == False
assert prime(-7) == False
assert prime(49) == False
assert prime(13) == True
print('All 5 tests passed')

# ### W02. Count vowels ignoring case
# Intermediate / 5 marks / about 10 minutes / Strings and string manipulation
#
# Count vowels ignoring case.
#
# Signature: `vowels(s)`
#
# Argument types in the tests: str. Return the result and do not print it.
#
# Sample results:
# - `vowels('Aloe')` returns `3`
# - `vowels('')` returns `0`

# %%
def vowels(s):
    return sum((c in 'aeiou' for c in s.lower()))

# **Why it works.** Normalize once, then count all occurrences including repeats.
#
# **Steps for the first case**
# - Check the first case: vowels('Aloe').
# - Call vowels() with s = 'Aloe'.
# - Line 2: c becomes 'a'.
# - Line 2: c becomes 'l'.
# - Line 2: c becomes 'o'.
# - Line 2: c becomes 'e'.
# - vowels() returns 3.
#
# **Watch out.** Counting only lower-case letters and missing the capital A.

# %%
assert vowels('Aloe') == 3
assert vowels('') == 0
assert vowels('dry') == 0
assert vowels('Aa') == 2
print('All 4 tests passed')

# **Another approach.** It passes the same tests.

# %%
def vowels(s):
    count = 0
    for c in s.lower():
        if c in "aeiou":
            count += 1
    return count

assert vowels('Aloe') == 3
assert vowels('') == 0
assert vowels('dry') == 0
assert vowels('Aa') == 2

# ### W03. Reverse text exactly
# Intermediate / 5 marks / about 10 minutes / Indexing and slicing
#
# Reverse text exactly.
#
# Signature: `reverse(s)`
#
# Argument types in the tests: str. Return the result and do not print it.
#
# Sample results:
# - `reverse('a b')` returns `'b a'`
# - `reverse('')` returns `''`

# %%
def reverse(s):
    return s[::-1]

# **Why it works.** A negative step visits positions from the end through the beginning.
#
# **Steps for the first case**
# - Check the first case: reverse('a b').
# - Call reverse() with s = 'a b'.
# - reverse() returns 'b a'.
#
# **Watch out.** Calling reversed and returning the iterator instead of a string.

# %%
assert reverse('a b') == 'b a'
assert reverse('') == ''
assert reverse('aa') == 'aa'
print('All 3 tests passed')

# **Another approach.** It passes the same tests.

# %%
def reverse(s):
    out = ""
    for c in s:
        out = c + out
    return out

assert reverse('a b') == 'b a'
assert reverse('') == ''
assert reverse('aa') == 'aa'

# ### W04. Check a palindrome ignoring spaces and case
# Intermediate / 5 marks / about 10 minutes / Strings and string manipulation
#
# Check a palindrome ignoring spaces and case.
#
# Signature: `mirror(s)`
#
# Argument types in the tests: str. Return the result and do not print it.
#
# Sample results:
# - `mirror('Nurses run')` returns `True`
# - `mirror('')` returns `True`

# %%
def mirror(s):
    t = s.lower().replace(' ', '')
    return t == t[::-1]

# **Why it works.** Apply both transformations before comparing with the reversed text.
#
# **Steps for the first case**
# - Check the first case: mirror('Nurses run').
# - Call mirror() with s = 'Nurses run'.
# - Line 2: t becomes 'nursesrun'.
# - mirror() returns True.
#
# **Watch out.** Reversing before removing the spaces, so the two strings are compared unequally.

# %%
assert mirror('Nurses run') == True
assert mirror('') == True
assert mirror('desk') == False
print('All 3 tests passed')

# **Another approach.** It passes the same tests.

# %%
def mirror(s):
    t = [c for c in s.lower() if c != " "]
    while len(t) > 1:
        if t.pop(0) != t.pop():
            return False
    return True

assert mirror('Nurses run') == True
assert mirror('') == True
assert mirror('desk') == False

# ### W05. Find the second-largest distinct integer or None
# Challenging / 8 marks / about 16 minutes / Sets
#
# Find the second-largest distinct integer or None.
#
# Signature: `runner_up(a)`
#
# Argument types in the tests: list. Return the result and do not print it.
#
# Sample results:
# - `runner_up([7, 7, 5])` returns `5`
# - `runner_up([])` returns `None`

# %%
def runner_up(a):
    v = sorted(set(a))
    return v[-2] if len(v) > 1 else None

# **Why it works.** Collapse repeats before indexing. Fewer than two unique values cannot supply a runner-up.
#
# **Steps for the first case**
# - Check the first case: runner_up([7, 7, 5]).
# - Call runner_up() with a = [7, 7, 5].
# - Line 2: v becomes [5, 7].
# - Line 3: the condition is True.
# - runner_up() returns 5.
#
# **Watch out.** Sorting without removing repeats, which returns 7 for [7, 7, 5].

# %%
assert runner_up([7, 7, 5]) == 5
assert runner_up([]) == None
assert runner_up([-1, -3]) == -3
assert runner_up([2, 2]) == None
print('All 4 tests passed')

# **Another approach.** It passes the same tests.

# %%
def runner_up(a):
    best = second = None
    for n in a:
        if best is None or n > best:
            best, second = n, best
        elif n != best and (second is None or n > second):
            second = n
    return second

assert runner_up([7, 7, 5]) == 5
assert runner_up([]) == None
assert runner_up([-1, -3]) == -3
assert runner_up([2, 2]) == None

# ### W06. Deduplicate hashable values in arrival order
# Intermediate / 5 marks / about 10 minutes / Dictionaries
#
# Deduplicate hashable values in arrival order.
#
# Signature: `unique(a)`
#
# Argument types in the tests: list. Return the result and do not print it.
#
# Sample results:
# - `unique([3, 1, 3, 2])` returns `[3, 1, 2]`
# - `unique([])` returns `[]`

# %%
def unique(a):
    seen = {}
    for v in a:
        seen[v] = None
    return list(seen)

# **Why it works.** Reassigning a dictionary value keeps the original key position.
#
# **Steps for the first case**
# - Check the first case: unique([3, 1, 3, 2]).
# - Call unique() with a = [3, 1, 3, 2].
# - Line 2: seen becomes {}.
# - Line 3: v becomes 3.
# - Line 4: seen becomes {3: None}.
# - Line 3: v becomes 1.
# - Line 4: seen becomes {3: None, 1: None}.
# - Line 3: v becomes 3.
# - Line 3: v becomes 2.
# - Line 4: seen becomes {3: None, 1: None, 2: None}.
# - unique() returns [3, 1, 2].
#
# **Watch out.** Returning list(set(a)), which can lose the original order.

# %%
assert unique([3, 1, 3, 2]) == [3, 1, 2]
assert unique([]) == []
assert unique(['a', 'a']) == ['a']
print('All 3 tests passed')

# **Another approach.** It passes the same tests.

# %%
def unique(a):
    out = []
    for v in a:
        if v not in out:
            out.append(v)
    return out

assert unique([3, 1, 3, 2]) == [3, 1, 2]
assert unique([]) == []
assert unique(['a', 'a']) == ['a']

# ### W07. Mean of grades or None for empty or out of range
# Challenging / 8 marks / about 16 minutes / Return values
#
# Mean of grades or None for empty or out of range.
#
# Signature: `mean_grade(a)`
#
# Argument types in the tests: list. Return the result and do not print it.
#
# Sample results:
# - `mean_grade([90, 70])` returns `80.0`
# - `mean_grade([])` returns `None`

# %%
def mean_grade(a):
    if not a or any((n < 0 or n > 100 for n in a)):
        return None
    return sum(a) / len(a)

# **Why it works.** Validate each grade before dividing by the count.
#
# **Steps for the first case**
# - Check the first case: mean_grade([90, 70]).
# - Call mean_grade() with a = [90, 70].
# - Line 2: n becomes 90.
# - Line 2: n becomes 70.
# - Line 2: the condition is False.
# - mean_grade() returns 80.0.
#
# **Watch out.** Dividing by zero for an empty list, or excluding the valid marks 0 and 100.

# %%
assert mean_grade([90, 70]) == 80.0
assert mean_grade([]) == None
assert mean_grade([101]) == None
assert mean_grade([0, 100]) == 50.0
assert mean_grade([-1]) == None
print('All 5 tests passed')

# ### W08. Count words ignoring case and splitting whitespace
# Challenging / 8 marks / about 16 minutes / Dictionaries
#
# Count words ignoring case and splitting whitespace.
#
# Signature: `frequencies(s)`
#
# Argument types in the tests: str. Return the result and do not print it.
#
# Sample results:
# - `frequencies('Go go up')` returns `{'go': 2, 'up': 1}`
# - `frequencies('')` returns `{}`

# %%
def frequencies(s):
    counts = {}
    for w in s.lower().split():
        counts[w] = counts.get(w, 0) + 1
    return counts

# **Why it works.** Use whitespace splitting so repeated spaces do not create empty words.
#
# **Steps for the first case**
# - Check the first case: frequencies('Go go up').
# - Call frequencies() with s = 'Go go up'.
# - Line 2: counts becomes {}.
# - Line 3: w becomes 'go'.
# - Line 4: counts becomes {'go': 1}.
# - Line 4: counts becomes {'go': 2}.
# - Line 3: w becomes 'up'.
# - Line 4: counts becomes {'go': 2, 'up': 1}.
# - frequencies() returns {'go': 2, 'up': 1}.
#
# **Watch out.** Splitting on a single space, which creates empty words.

# %%
assert frequencies('Go go up') == {'go': 2, 'up': 1}
assert frequencies('') == {}
assert frequencies(' a  b ') == {'a': 1, 'b': 1}
print('All 3 tests passed')

# **Another approach.** It passes the same tests.

# %%
from collections import Counter
def frequencies(s):
    return dict(Counter(s.lower().split()))

assert frequencies('Go go up') == {'go': 2, 'up': 1}
assert frequencies('') == {}
assert frequencies(' a  b ') == {'a': 1, 'b': 1}

# ### W09. Merge two dictionaries with the right side winning
# Intermediate / 5 marks / about 10 minutes / Dictionaries
#
# Merge two dictionaries with the right side winning.
#
# Signature: `merge(a,b)`
#
# Argument types in the tests: dict, dict. Return the result and do not print it.
#
# Sample results:
# - `merge({'a': 2}, {'a': 4})` returns `{'a': 4}`
# - `merge({}, {})` returns `{}`

# %%
def merge(a, b):
    result = a.copy()
    result.update(b)
    return result

# **Why it works.** Copy first to preserve the left mapping. A later update resolves conflicts.
#
# **Steps for the first case**
# - Check the first case: merge({'a': 2}, {'a': 4}).
# - Call merge() with a = {'a': 2}, b = {'a': 4}.
# - Line 2: result becomes {'a': 2}.
# - Line 3: result becomes {'a': 4}.
# - merge() returns {'a': 4}.
#
# **Watch out.** Calling a.update(b), which changes the caller's dictionary.

# %%
assert merge({'a': 2}, {'a': 4}) == {'a': 4}
assert merge({}, {}) == {}
assert merge({'x': 1}, {'y': 2}) == {'x': 1, 'y': 2}
print('All 3 tests passed')

# **Another approach.** It passes the same tests.

# %%
def merge(a, b):
    return {**a, **b}

assert merge({'a': 2}, {'a': 4}) == {'a': 4}
assert merge({}, {}) == {}
assert merge({'x': 1}, {'y': 2}) == {'x': 1, 'y': 2}

# ### W10. Compute factorial recursively or None for negatives
# Challenging / 8 marks / about 16 minutes / Recursion
#
# Compute factorial recursively or None for negatives.
#
# Signature: `fact(n)`
#
# Argument types in the tests: int. Return the result and do not print it.
#
# Sample results:
# - `fact(5)` returns `120`
# - `fact(0)` returns `1`

# %%
def fact(n):
    if n < 0:
        return None
    if n < 2:
        return 1
    return n * fact(n - 1)

# **Why it works.** Stop at one or zero. Multiply only after the smaller problem returns.
#
# **Steps for the first case**
# - Check the first case: fact(5).
# - Call fact() with n = 5.
# - Line 2: the condition is False.
# - Line 4: the condition is False.
# - Call fact() with n = 4.
# - Line 2: the condition is False.
# - Line 4: the condition is False.
# - Call fact() with n = 3.
# - Line 2: the condition is False.
# - Line 4: the condition is False.
# - The same pattern continues for 10 more steps.
# - fact() returns 120.
#
# **Watch out.** Omitting the test for negative numbers, so the recursion never stops.

# %%
assert fact(5) == 120
assert fact(0) == 1
assert fact(-2) == None
assert fact(1) == 1
print('All 4 tests passed')

# **Another approach.** It passes the same tests.

# %%
def fact(n):
    if n < 0:
        return None
    result = 1
    for k in range(2, n + 1):
        result *= k
    return result

assert fact(5) == 120
assert fact(0) == 1
assert fact(-2) == None
assert fact(1) == 1

# ### W11. Find a nonnegative greatest common divisor including gcd of two zeros as zero
# Challenging / 8 marks / about 16 minutes / While loops
#
# Find a nonnegative greatest common divisor including gcd of two zeros as zero.
#
# Signature: `gcd(a,b)`
#
# Argument types in the tests: int, int. Return the result and do not print it.
#
# Sample results:
# - `gcd(48, 18)` returns `6`
# - `gcd(-8, 12)` returns `4`

# %%
def gcd(a, b):
    a, b = (abs(a), abs(b))
    while b:
        a, b = (b, a % b)
    return a

# **Why it works.** Replacing the pair with divisor and remainder preserves common factors and decreases the second argument.
#
# **Steps for the first case**
# - Check the first case: gcd(48, 18).
# - Call gcd() with a = 48, b = 18.
# - Line 3: the condition is True.
# - Line 4: a becomes 18.
# - Line 4: b becomes 12.
# - Line 3: the condition is True.
# - Line 4: a becomes 12.
# - Line 4: b becomes 6.
# - Line 3: the condition is True.
# - Line 4: a becomes 6.
# - The same pattern continues for 2 more steps.
# - gcd() returns 6.
#
# **Watch out.** Using abs on only one of the two arguments.

# %%
assert gcd(48, 18) == 6
assert gcd(-8, 12) == 4
assert gcd(0, 0) == 0
assert gcd(9, 0) == 9
print('All 4 tests passed')

# **Another approach.** It passes the same tests.

# %%
import math
def gcd(a, b):
    return math.gcd(a, b)

assert gcd(48, 18) == 6
assert gcd(-8, 12) == 4
assert gcd(0, 0) == 0
assert gcd(9, 0) == 9

# ### W12. Total the expenses in one requested category
# Intermediate / 5 marks / about 10 minutes / Parameters and arguments
#
# Total the expenses in one requested category.
#
# Signature: `expenses(rows,category)`
#
# Argument types in the tests: list, str. Return the result and do not print it.
#
# Sample results:
# - `expenses([('bus', 3), ('tea', 4), ('bus', 2)], 'bus')` returns `5`
# - `expenses([], 'food')` returns `0`

# %%
def expenses(rows, category):
    return sum((v for k, v in rows if k == category))

# **Why it works.** Filter by the exact key and include signed refunds.
#
# **Steps for the first case**
# - Check the first case: expenses([('bus', 3), ('tea', 4), ('bus', 2)], 'bus').
# - Call expenses() with rows = [('bus', 3), ('tea', 4), ('bus', 2)], category = 'bus'.
# - Line 2: k becomes 'bus'.
# - Line 2: v becomes 3.
# - Line 2: k becomes 'tea'.
# - Line 2: v becomes 4.
# - Line 2: k becomes 'bus'.
# - Line 2: v becomes 2.
# - expenses() returns 5.
#
# **Watch out.** Comparing the whole pair with the category instead of its first part.

# %%
assert expenses([('bus', 3), ('tea', 4), ('bus', 2)], 'bus') == 5
assert expenses([], 'food') == 0
assert expenses([('a', -2)], 'a') == -2
print('All 3 tests passed')

# **Another approach.** It passes the same tests.

# %%
def expenses(rows, category):
    total = 0
    for name, amount in rows:
        if name == category:
            total += amount
    return total

assert expenses([('bus', 3), ('tea', 4), ('bus', 2)], 'bus') == 5
assert expenses([], 'food') == 0
assert expenses([('a', -2)], 'a') == -2

# ### W13. Parse whole numbers from text or return None
# Intermediate / 5 marks / about 10 minutes / Try and except
#
# Parse whole numbers from text or return None.
#
# Signature: `whole(s)`
#
# Argument types in the tests: str. Return the result and do not print it.
#
# Sample results:
# - `whole(' 17 ')` returns `17`
# - `whole('-5')` returns `-5`

# %%
def whole(s):
    try:
        return int(s)
    except ValueError:
        return None

# **Why it works.** Convert directly to preserve signs. A decimal string is not a whole-number literal.
#
# **Steps for the first case**
# - Check the first case: whole(' 17 ').
# - Call whole() with s = ' 17 '.
# - whole() returns 17.
#
# **Watch out.** Using isdigit, which rejects -5.

# %%
assert whole(' 17 ') == 17
assert whole('-5') == -5
assert whole('2.3') == None
assert whole('') == None
assert whole('bad') == None
print('All 5 tests passed')

# ### W14. Read a text stream and return line and word counts
# Challenging / 8 marks / about 16 minutes / Reading and writing files
#
# Read a text stream and return line and word counts.
#
# Signature: `summary(text)`
#
# Argument types in the tests: str. Return the result and do not print it.
#
# Sample results:
# - `summary('one two\nthree')` returns `(2, 3)`
# - `summary('')` returns `(0, 0)`

# %%
def summary(text):
    from io import StringIO
    with StringIO(text) as f:
        lines = f.readlines()
    return (len(lines), sum((len(s.split()) for s in lines)))

# **Why it works.** The test supplies file contents. Use a fresh stream, counting blank lines but no empty words.
#
# **Steps for the first case**
# - Check the first case: summary('one two\nthree').
# - Call summary() with text = 'one two\nthree'.
# - Line 3: f becomes _io.StringIO object.
# - Line 4: lines becomes ['one two\n', 'three'].
# - Line 5: s becomes 'one two\n'.
# - Line 5: s becomes 'three'.
# - summary() returns (2, 3).
#
# **Watch out.** Calling read and then readlines on the same stream, which finds nothing left.

# %%
assert summary('one two\nthree') == (2, 3)
assert summary('') == (0, 0)
assert summary('a\n\nb\n') == (3, 2)
print('All 3 tests passed')

# ### W15. Value stock from quantity and unit price pairs, rejecting negative entries with None
# Challenging / 8 marks / about 16 minutes / Lists
#
# Value stock from quantity and unit price pairs, rejecting negative entries with None.
#
# Signature: `value(rows)`
#
# Argument types in the tests: list. Return the result and do not print it.
#
# Sample results:
# - `value([(2, 4), (1, 8)])` returns `16`
# - `value([])` returns `0`

# %%
def value(rows):
    if any((q < 0 or p < 0 for q, p in rows)):
        return None
    return sum((q * p for q, p in rows))

# **Why it works.** Validate both factors independently. Two negative factors could otherwise produce a positive line total.
#
# **Steps for the first case**
# - Check the first case: value([(2, 4), (1, 8)]).
# - Call value() with rows = [(2, 4), (1, 8)].
# - Line 2: q becomes 2.
# - Line 2: p becomes 4.
# - Line 2: q becomes 1.
# - Line 2: p becomes 8.
# - Line 2: the condition is False.
# - Line 4: q becomes 2.
# - Line 4: p becomes 4.
# - Line 4: q becomes 1.
# - Line 4: p becomes 8.
# - value() returns 16.
#
# **Watch out.** Checking the product instead of each factor, which accepts two negatives.

# %%
assert value([(2, 4), (1, 8)]) == 16
assert value([]) == 0
assert value([(-1, 3)]) == None
assert value([(0, 10)]) == 0
print('All 4 tests passed')

# ### W16. Rotate a tuple left by k, wrapping negative offsets
# Challenging / 8 marks / about 16 minutes / Tuples
#
# Rotate a tuple left by k, wrapping negative offsets.
#
# Signature: `rotate(t,k)`
#
# Argument types in the tests: tuple, int. Return the result and do not print it.
#
# Sample results:
# - `rotate((1, 2, 3), 4)` returns `(2, 3, 1)`
# - `rotate((), 5)` returns `()`

# %%
def rotate(t, k):
    if not t:
        return t
    i = k % len(t)
    return t[i:] + t[:i]

# **Why it works.** Normalize an offset with modulus after guarding against zero length.
#
# **Steps for the first case**
# - Check the first case: rotate((1, 2, 3), 4).
# - Call rotate() with t = (1, 2, 3), k = 4.
# - Line 2: the condition is False.
# - Line 4: i becomes 1.
# - rotate() returns (2, 3, 1).
#
# **Watch out.** Using k without the remainder, which fails when k is larger than the tuple.

# %%
assert rotate((1, 2, 3), 4) == (2, 3, 1)
assert rotate((), 5) == ()
assert rotate((1, 2, 3), -1) == (3, 1, 2)
print('All 3 tests passed')

# ### W17. Return the first nonrepeated character or None
# Challenging / 8 marks / about 16 minutes / Defining and calling functions
#
# Return the first nonrepeated character or None.
#
# Signature: `lonely(s)`
#
# Argument types in the tests: str. Return the result and do not print it.
#
# Sample results:
# - `lonely('swiss')` returns `'w'`
# - `lonely('')` returns `None`

# %%
def lonely(s):
    from collections import Counter
    freq = Counter(s)
    return next((c for c in s if freq[c] == 1), None)

# **Why it works.** Count first and visit the original sequence to retain arrival order.
#
# **Steps for the first case**
# - Check the first case: lonely('swiss').
# - Call lonely() with s = 'swiss'.
# - Line 3: freq becomes Counter({'s': 3, 'w': 1, 'i': 1}).
# - Line 4: c becomes 's'.
# - Line 4: c becomes 'w'.
# - Line 4 raises GeneratorExit: .
# - lonely() returns 'w'.
#
# **Watch out.** Returning the first letter that is not repeated next to it, instead of anywhere in the string.

# %%
assert lonely('swiss') == 'w'
assert lonely('') == None
assert lonely('abba') == None
assert lonely('a') == 'a'
print('All 4 tests passed')

# ### W18. Sum multiples of three or five below a limit once
# Challenging / 8 marks / about 16 minutes / Range
#
# Sum multiples of three or five below a limit once.
#
# Signature: `multiples(n)`
#
# Argument types in the tests: int. Return the result and do not print it.
#
# Sample results:
# - `multiples(16)` returns `60`
# - `multiples(0)` returns `0`

# %%
def multiples(n):
    return sum((i for i in range(n) if i % 3 == 0 or i % 5 == 0))

# **Why it works.** A single pass includes fifteen once despite matching both divisors.
#
# **Steps for the first case**
# - Check the first case: multiples(16).
# - Call multiples() with n = 16.
# - Line 2: i becomes 0.
# - Line 2: i becomes 1.
# - Line 2: i becomes 2.
# - Line 2: i becomes 3.
# - Line 2: i becomes 4.
# - Line 2: i becomes 5.
# - Line 2: i becomes 6.
# - Line 2: i becomes 7.
# - The same pattern continues for 8 more steps.
# - multiples() returns 60.
#
# **Watch out.** Adding the multiples of 3 and of 5 separately, which counts 15 twice.

# %%
assert multiples(16) == 60
assert multiples(0) == 0
assert multiples(-1) == 0
assert multiples(6) == 8
print('All 4 tests passed')

# ### W19. Transpose rectangular rows and return None for ragged input
# Challenging / 8 marks / about 16 minutes / List comprehensions
#
# Transpose rectangular rows and return None for ragged input.
#
# Signature: `transpose(rows)`
#
# Argument types in the tests: list. Return the result and do not print it.
#
# Sample results:
# - `transpose([[1, 2], [3, 4]])` returns `[[1, 3], [2, 4]]`
# - `transpose([])` returns `[]`

# %%
def transpose(rows):
    if rows and any((len(r) != len(rows[0]) for r in rows)):
        return None
    return [list(col) for col in zip(*rows)]

# **Why it works.** Check widths before zip can silently discard excess cells.
#
# **Steps for the first case**
# - Check the first case: transpose([[1, 2], [3, 4]]).
# - Call transpose() with rows = [[1, 2], [3, 4]].
# - Line 2: r becomes [1, 2].
# - Line 2: r becomes [3, 4].
# - Line 2: the condition is False.
# - Line 4: col becomes (1, 3).
# - Line 4: col becomes (2, 4).
# - transpose() returns [[1, 3], [2, 4]].
#
# **Watch out.** Relying on zip alone, which silently drops the extra cells of a longer row.

# %%
assert transpose([[1, 2], [3, 4]]) == [[1, 3], [2, 4]]
assert transpose([]) == []
assert transpose([[1], [2, 3]]) == None
print('All 3 tests passed')

# ### W20. Return running balances without modifying the caller list
# Challenging / 8 marks / about 16 minutes / Local and global scope
#
# Return running balances without modifying the caller list.
#
# Signature: `balances(opening,changes)`
#
# Argument types in the tests: int, list. Return the result and do not print it.
#
# Sample results:
# - `balances(10, [-4, 8])` returns `[6, 14]`
# - `balances(0, [])` returns `[]`

# %%
def balances(opening, changes):
    out = []
    for change in changes:
        opening += change
        out.append(opening)
    return out

# **Why it works.** Keep the accumulator local. Record the balance after each movement.
#
# **Steps for the first case**
# - Check the first case: balances(10, [-4, 8]).
# - Call balances() with opening = 10, changes = [-4, 8].
# - Line 2: out becomes [].
# - Line 3: change becomes -4.
# - Line 4: opening becomes 6.
# - Line 5: out becomes [6].
# - Line 3: change becomes 8.
# - Line 4: opening becomes 14.
# - Line 5: out becomes [6, 14].
# - balances() returns [6, 14].
#
# **Watch out.** Appending the change instead of the new balance.

# %%
assert balances(10, [-4, 8]) == [6, 14]
assert balances(0, []) == []
assert balances(-1, [1, 0]) == [0, 0]
print('All 3 tests passed')

# ### W21. Find the first pair of indices with equal adjacent values or None
# Challenging / 8 marks / about 16 minutes / Break and continue
#
# Find the first pair of indices with equal adjacent values or None.
#
# Signature: `adjacent(a)`
#
# Argument types in the tests: list. Return the result and do not print it.
#
# Sample results:
# - `adjacent([3, 2, 2, 2])` returns `(1, 2)`
# - `adjacent([1])` returns `None`

# %%
def adjacent(a):
    for i in range(1, len(a)):
        if a[i] == a[i - 1]:
            return (i - 1, i)
    return None

# **Why it works.** Start at the second member to avoid comparing the first to the last.
#
# **Steps for the first case**
# - Check the first case: adjacent([3, 2, 2, 2]).
# - Call adjacent() with a = [3, 2, 2, 2].
# - Line 2: i becomes 1.
# - Line 3: the condition is False.
# - Line 2: i becomes 2.
# - Line 3: the condition is True.
# - adjacent() returns (1, 2).
#
# **Watch out.** Starting at index 0 and comparing the first item with the last through a[-1].

# %%
assert adjacent([3, 2, 2, 2]) == (1, 2)
assert adjacent([1]) == None
assert adjacent([]) == None
assert adjacent([-1, -1]) == (0, 1)
print('All 4 tests passed')

# **Another approach.** It passes the same tests.

# %%
def adjacent(a):
    for i, pair in enumerate(zip(a, a[1:])):
        if pair[0] == pair[1]:
            return i, i + 1
    return None

assert adjacent([3, 2, 2, 2]) == (1, 2)
assert adjacent([1]) == None
assert adjacent([]) == None
assert adjacent([-1, -1]) == (0, 1)

# ### W22. Recursively flatten nested lists of integers
# Challenging / 8 marks / about 16 minutes / Recursion
#
# Recursively flatten nested lists of integers.
#
# Signature: `flatten(a)`
#
# Argument types in the tests: list. Return the result and do not print it.
#
# Sample results:
# - `flatten([1, [2, [3]], 4])` returns `[1, 2, 3, 4]`
# - `flatten([])` returns `[]`

# %%
def flatten(a):
    out = []
    for v in a:
        out.extend(flatten(v) if isinstance(v, list) else [v])
    return out

# **Why it works.** Only descend into lists. Wrap a scalar once before extending the output.
#
# **Steps for the first case**
# - Check the first case: flatten([1, [2, [3]], 4]).
# - Call flatten() with a = [1, [2, [3]], 4].
# - Line 2: out becomes [].
# - Line 3: v becomes 1.
# - Line 4: out becomes [1].
# - Line 4: the condition is False.
# - Line 3: v becomes [2, [3]].
# - Line 4: the condition is True.
# - Call flatten() with a = [2, [3]].
# - Line 2: out becomes [].
# - The same pattern continues for 15 more steps.
# - flatten() returns [1, 2, 3, 4].
#
# **Watch out.** Appending the result of the inner call instead of extending with it.

# %%
assert flatten([1, [2, [3]], 4]) == [1, 2, 3, 4]
assert flatten([]) == []
assert flatten([[], [-1]]) == [-1]
print('All 3 tests passed')

# ### W23. Convert signed minutes to normalized hours and minutes
# Intermediate / 5 marks / about 10 minutes / Arithmetic and logical operators
#
# Convert signed minutes to normalized hours and minutes.
#
# Signature: `clock(n)`
#
# Argument types in the tests: int. Return the result and do not print it.
#
# Sample results:
# - `clock(65)` returns `(1, 5)`
# - `clock(-1)` returns `(23, 59)`

# %%
def clock(n):
    return divmod(n % 1440, 60)

# **Why it works.** Wrap into a day before dividing into hours and minutes.
#
# **Steps for the first case**
# - Check the first case: clock(65).
# - Call clock() with n = 65.
# - clock() returns (1, 5).
#
# **Watch out.** Dividing negative minutes directly instead of wrapping to one day first.

# %%
assert clock(65) == (1, 5)
assert clock(-1) == (23, 59)
assert clock(0) == (0, 0)
assert clock(1440) == (0, 0)
print('All 4 tests passed')

# ### W24. Partition values into negative and nonnegative lists in original order
# Challenging / 8 marks / about 16 minutes / Mutability and immutability
#
# Partition values into negative and nonnegative lists in original order.
#
# Signature: `partition(a)`
#
# Argument types in the tests: list. Return the result and do not print it.
#
# Sample results:
# - `partition([0, -2, 1, -1])` returns `([-2, -1], [0, 1])`
# - `partition([])` returns `([], [])`

# %%
def partition(a):
    return ([v for v in a if v < 0], [v for v in a if v >= 0])

# **Why it works.** Both filters read the original sequence. Zero belongs to exactly one group.
#
# **Steps for the first case**
# - Check the first case: partition([0, -2, 1, -1]).
# - Call partition() with a = [0, -2, 1, -1].
# - Line 2: v becomes 0.
# - Line 2: v becomes -2.
# - Line 2: v becomes 1.
# - Line 2: v becomes -1.
# - Line 2: v becomes 0.
# - Line 2: v becomes -2.
# - Line 2: v becomes 1.
# - Line 2: v becomes -1.
# - partition() returns ([-2, -1], [0, 1]).
#
# **Watch out.** Testing v > 0 for the second group, which loses the zeros.

# %%
assert partition([0, -2, 1, -1]) == ([-2, -1], [0, 1])
assert partition([]) == ([], [])
assert partition([1, 1]) == ([], [1, 1])
print('All 3 tests passed')

# ### W25. Validate balanced round brackets while ignoring other characters
# Challenging / 8 marks / about 16 minutes / Testing and assertions
#
# Validate balanced round brackets while ignoring other characters.
#
# Signature: `balanced(s)`
#
# Argument types in the tests: str. Return the result and do not print it.
#
# Sample results:
# - `balanced('(a())')` returns `True`
# - `balanced(')(')` returns `False`

# %%
def balanced(s):
    depth = 0
    for c in s:
        depth += (c == '(') - (c == ')')
        if depth < 0:
            return False
    return depth == 0

# **Why it works.** Reject a closing bracket when no opener remains. A final zero alone would accept reversed pairs.
#
# **Steps for the first case**
# - Check the first case: balanced('(a())').
# - Call balanced() with s = '(a())'.
# - Line 2: depth becomes 0.
# - Line 3: c becomes '('.
# - Line 4: depth becomes 1.
# - Line 5: the condition is False.
# - Line 3: c becomes 'a'.
# - Line 5: the condition is False.
# - Line 3: c becomes '('.
# - Line 4: depth becomes 2.
# - The same pattern continues for 6 more steps.
# - balanced() returns True.
#
# **Watch out.** Comparing only the totals of the brackets, which accepts )(.

# %%
assert balanced('(a())') == True
assert balanced(')(') == False
assert balanced('(()') == False
assert balanced('') == True
print('All 4 tests passed')

# ## Self-assessment
# - Which task took the longest, and which rule would have helped?
# - Repeat every task you could not finish without looking at the solution, on a different day.
# - Move on when you can solve four out of five tasks unaided.

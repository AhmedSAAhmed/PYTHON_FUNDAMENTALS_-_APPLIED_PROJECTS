# # Text and bytes, with Arabic examples
# **Ahmed Salama | Python Fundamentals & Applied Projects**
#
# Student notebook. Save a copy in Drive before you start.
#
# Files created here are temporary. Download anything you want to keep. Use invented data only.

# ## Learning objectives
# - Explain the idea in one sentence.
# - Use it in a small program.
# - Know when a simpler tool is enough.

# ## Text and bytes, with Arabic examples
#
# ### In a nutshell
#
# People read characters. Computers store bytes, which are numbers from 0 to 255. An encoding is the dictionary that translates between them. Use UTF-8.
#
# ### Think of it like this
#
# A message in Morse code only makes sense if both people use the same code book. Use the wrong book and you get nonsense, even though the message arrived perfectly.

# %%
word = "منى"
data = word.encode("utf-8")
print(len(word), len(data))
print(data.decode("utf-8") == word)
print("cat".encode("utf-8"))

# Three Arabic letters need six bytes. English letters need one each. The `b` in front of the last result tells you that it is bytes and not text.
#
# ### Using the wrong code book

# %%
data = "café".encode("utf-8")
print(data.decode("latin-1"))

# If you have ever seen a name such as "JosÃ©" on a website, this is what happened.
#
# ### When decoding is impossible
#
# This program stops with an error:
#
# ```python
# b"\xff\xfe".decode("utf-8")
# ```
#
# `UnicodeDecodeError: 'utf-8' codec can't decode byte 0xff in position 0: invalid start byte`
#
# ### What to do in practice
#
# - Write `encoding="utf-8"` every time you open a text file.
# - If an Excel file shows strange Arabic letters, save the CSV with `encoding="utf-8-sig"`. Excel then recognises it.
# - Convert to text as soon as data arrives, work with text, and convert back only when you save.
#
# **Common mistake.** Repairing broken text by deleting the strange characters. The file is usually fine. It was read with the wrong encoding.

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

# ### G19. Letters and bytes
# Foundational / 3 marks / about 5 minutes / Strings and string manipulation
#
# Write exactly what this program prints.
#
# ```python
# s = 'é1'
# b = s.encode('utf-8')
# print(len(s), len(b))
# print(b.decode('utf-8') == s)
# ```

# %%
# Write your prediction as comments first.
# Then paste the program below and compare.


# ### G20. Turn bytes into text
# Foundational / 3 marks / about 5 minutes / Strings and string manipulation
#
# Turn bytes into text. Use UTF-8. If the bytes are not valid UTF-8, use latin-1 instead.
#
# Signature: `to_text(data)`
#
# Argument types in the tests: bytes. Return the result and do not print it.
#
# Sample results:
# - `to_text(b'abc')` returns `'abc'`
# - `to_text(b'caf\xe9')` returns `'café'`

# %%
def to_text(data):
    pass

# %%
check([
    ("to_text(b'abc')", 'abc'),
    ("to_text(b'caf\\xe9')", 'café'),
    ("to_text(b'')", ''),
    ("to_text(b'\\xc3\\xa9')", 'é'),
])

# ### G21. Show the Arabic name correctly
# Foundational / 3 marks / about 5 minutes / Strings and string manipulation
#
# Correct the program. Goal: show the Arabic name correctly.
#
# ```python
# data = 'منى'.encode('utf-8')
# print(data.decode('latin-1'))
# ```
#
# Expected output:
#
# ```text
# منى
# ```

# %%
# Corrected program:


# ## Quick checks
# - Why can `len(text)` differ from the size of the file?

# ## Self-assessment
# - Which task took the longest, and which rule would have helped?
# - Repeat every task you could not finish without looking at the solution, on a different day.
# - Move on when you can solve four out of five tasks unaided.

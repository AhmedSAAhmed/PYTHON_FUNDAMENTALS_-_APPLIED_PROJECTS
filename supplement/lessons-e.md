=== E-1 | Python data types: the complete guide | 1 | Essential instructor-led content | 30 | 7 | library/stdtypes, tutorial/introduction | 11_data_types
## In a nutshell
Every value in Python has a type. The type decides what the value can do. You can divide a number, but you cannot divide a name.

## Think of it like this
Kitchen containers have different jobs. A bottle holds liquid, a box holds biscuits, and a labelled spice rack lets you find things by name. You choose the container to fit the contents. Python types work the same way.

## Ask Python for the type
```run
for value in (7, 7.5, "7", True, None, [7], (7,), {7}, {"n": 7}):
    print(value, type(value).__name__)
```

The number 7 and the text "7" look alike on the screen, but they are different types. This is behind many beginner mistakes.

## All the main types side by side
:::types

- Has positions means that you can ask for an item by its number, such as `x[0]`. A dictionary remembers the order in which you added things, but you look them up by name.
- Changeable means that you can alter the value without making a new one.

## Try your own values
Type any value and Python will describe it. Text needs quotation marks.

:::type-tool

## Moving between types
```run
print(int("12") + 1)
print(float("2.5") * 2)
print("Room " + str(5))
print(list("abc"))
print(int(3.9))
```

`int` cuts off the decimal part. It does not round.

## When a conversion fails
```error
print(int("twelve"))
```

Python will not guess. Convert text from a user inside a `try` block, as shown in the exceptions module.

! Forgetting that `input()` always gives text. If the user types 5 and then 6, adding the two answers gives "56".
? What is the difference between `(5)` and `(5,)`?
= `(5)` is the number 5 with brackets around it. The comma in `(5,)` makes a tuple with one member.

=== E-2 | Decimals, true and false, and None | 1 | Guided classroom exercises | 25 | 3 | tutorial/floatingpoint, library/decimal, library/stdtypes | 11_data_types
## In a nutshell
Decimal numbers are stored as very close approximations. Every value counts as true or false. `None` means that there is no value.

## The famous surprise
```run
print(0.1 + 0.2)
print(0.1 + 0.2 == 0.3)
```

## Think of it like this
Try to write one third as a decimal: 0.3333. You have to stop somewhere, so the number on paper is slightly wrong. The computer has the same problem with 0.1, because it counts in twos and not in tens.

## Three ways to handle it
```run
import math
from decimal import Decimal

print(round(0.1 + 0.2, 2) == 0.3)
print(math.isclose(0.1 + 0.2, 0.3))
print(Decimal("0.1") + Decimal("0.2"))
```

- To show a result, round it or use an f-string such as `f"{total:.2f}"`.
- To compare two decimals, use `math.isclose`.
- For money, use `Decimal` and create it from text. The budget project does this.

## What counts as false
```run
for value in (0, 0.0, "", [], {}, None, "0", [0], -1):
    print(repr(value), bool(value))
```

Zero, empty things and `None` are false. Everything else is true, including the text "0" and a list that contains a zero.

That is why `if names:` is a normal way to ask whether a list has anything in it.

## None is not zero
A mark of 0 means that the student got nothing right. `None` means that there is no mark. Use `is None` to test for it.

```run
mark = 0
print(mark is None)
print(not mark)
```

! Writing `if not mark:` to find missing marks. It also catches a real mark of 0.
? Is `"False"` true or false when used in an `if`?
= True. It is text that is not empty. Python does not read its meaning.

=== E-3 | Dates and times | 1 | Independent homework | 20 | 2 | library/datetime | 11_data_types
## In a nutshell
Python has a type for dates, so it can count days, find weekdays and handle leap years for you.

## Think of it like this
If somebody asks how many days are left until your exam, you look at a calendar. You do not subtract the numbers 28 and 3, because the months are different lengths. The `date` type is that calendar.

```run
from datetime import date, timedelta

exam = date(2026, 6, 15)
today = date(2026, 5, 28)
print(exam - today)
print((exam - today).days)
print(today + timedelta(days=7))
print(exam.strftime("%A %d %B %Y"))
```

Subtracting two dates gives a length of time. Its `days` part is an ordinary whole number.

## From text to a date and back
```run
from datetime import date

day = date.fromisoformat("2026-02-28")
print(day.year, day.month, day.day)
print(day.isoformat())
```

The form year-month-day is a good choice for files. It is clear in every country, and it sorts correctly even as text.

## Impossible dates are refused
```error
from datetime import date
print(date(2026, 2, 30))
```

`date.today()` gives the current date. Its result changes every day, so do not use it in a test with a fixed answer.

! Storing dates as text such as "3/4/2026". It could be March or April, and Python cannot count days with it.
? Why does `date(2026, 3, 1) - date(2026, 2, 28)` give 1 day, while the same dates in 2028 give 2?
= 2028 is a leap year, so there is a 29 February in between.

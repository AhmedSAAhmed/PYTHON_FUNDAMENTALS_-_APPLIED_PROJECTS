=== B-1 | Local variables | 3 | Essential instructor-led content | 20 | 24 | reference/executionmodel, tutorial/controlflow | 04_variable_scope
A variable created inside a function belongs to that call of the function. It comes into existence when the line that assigns it runs, and it disappears when the call ends.

```run
def tip(bill):
    rate = 0.1
    return bill * rate

print(tip(80))
print(tip(50))
```

Both `bill` and `rate` are local. A parameter is a local variable that receives its first value from the caller.

## Local names cannot be seen from outside
```error
def tip(bill):
    rate = 0.1
    return bill * rate

tip(80)
print(rate)
```

The value was not lost by accident. Local names are private so that two functions can both use a name such as `total` without interfering. If the caller needs a value, return it.

## Every call starts fresh
```run
def visit():
    count = 0
    count += 1
    return count

print(visit(), visit(), visit())
```

The three calls each get their own `count`. Nothing carries over from one call to the next.

! Expecting a local variable to remember its value from the previous call. If it must survive, pass it in and return the new value.
? Two functions both contain `total = 0`. Does changing one affect the other?
= No. Each `total` lives in the namespace of its own call.

=== B-2 | Global variables | 3 | Essential instructor-led content | 15 | 24 | reference/executionmodel | 04_variable_scope
A name assigned at the top level of a file is global. Every function in that file can read it.

```run
TAX = 0.05

def with_tax(price):
    return round(price * (1 + TAX), 2)

print(with_tax(200))
```

A value that never changes, such as `TAX`, is a good use of a global. Capital letters tell readers to leave it alone.

## Why changing globals is risky
```run
discount = 10

def apply(price):
    return price - discount

print(apply(100))
discount = 50
print(apply(100))
```

The same call gave two different answers. Nothing in the call explains why. In a long program you would have to search every line that touches `discount`. This is called a side effect: a change that reaches outside the function.

## A function you can test
```run
def apply(price, discount):
    return price - discount

print(apply(100, 10))
print(apply(100, 50))
```

Now everything the answer depends on is visible in the call.

! Reading input or files into globals at the top and letting every function use them. Pass the data as arguments instead.
? Is a global list safe from change if no function assigns to its name?
= No. A function can call `append` on it. Changing the contents does not need an assignment.

=== B-3 | Local versus global names | 3 | Essential instructor-led content | 20 | 24 | reference/executionmodel | 04_variable_scope
Predict both printed values before you read on.

```run
x = 10

def example():
    x = 5
    print(x)

example()
print(x)
```

There are two different variables here that share a spelling. The assignment inside `example` creates a local `x`. It does not touch the global one. When the call ends, the local `x` is gone and the global `x` still holds 10.

Step through the diagram. Each box is a namespace. Watch the local box appear when the function is called and vanish when it returns.

:::scope-demo

## The rule Python uses
Python decides which names are local before the function runs. If a name is assigned anywhere in the body, it is local everywhere in that body. If it is only read, Python looks outside.

```run
x = 10

def reads():
    return x + 1

def assigns():
    x = 99
    return x + 1

print(reads(), assigns(), x)
```

! Saying that the function changed `x` and Python changed it back. The global value was never altered.
? If the line `x = 5` is removed from `example`, what is printed?
= 10 and then 10. With no assignment, `x` inside the function refers to the global variable.

=== B-4 | The global keyword | 3 | Essential instructor-led content | 20 | 24 | reference/simple_stmts, reference/executionmodel | 04_variable_scope
You can read a global without any declaration. To rebind it from inside a function, you must say so with `global`.

```run
visits = 0

def enter():
    global visits
    visits += 1

enter()
enter()
print(visits)
```

## Reading does not need global. Reassigning does.
```error
visits = 0

def enter():
    visits += 1

enter()
```

`visits += 1` is an assignment, so `visits` becomes local to `enter`. The addition then tries to read a local that has no value yet.

## Changing contents is not reassigning
```run
log = []

def note(text):
    log.append(text)

note("open")
print(log)
```

The name `log` still refers to the same list, so no `global` is needed. That also makes this a hidden side effect.

## Prefer arguments and return values
```run
def enter(visits):
    return visits + 1

visits = 0
visits = enter(visits)
visits = enter(visits)
print(visits)
```

This version can be tested with any starting number and used for two counters at once. In an exam, use `global` only when the question asks for it.

! Writing `global visits = 0`. The declaration and the assignment are separate statements.
? A function contains `global total` and then `total = 0`, but no global `total` exists yet. What happens?
= The assignment creates one in the global namespace.

=== B-5 | Enclosing scope and nonlocal | 6 | Optional advanced learning | 25 | 24 | reference/executionmodel, reference/simple_stmts | 05_legb_rule
A function can be defined inside another function. The inner one can read the variables of the outer one. That surrounding namespace is called the enclosing scope.

```run
def welcome(name):
    greeting = "Hello"

    def build():
        return greeting + ", " + name

    return build()

print(welcome("Mona"))
```

## The inner function remembers
```run
def multiplier(factor):
    def apply(n):
        return n * factor
    return apply

double = multiplier(2)
triple = multiplier(3)
print(double(10), triple(10))
```

`multiplier` has finished, yet `apply` still finds `factor`. A function that keeps its enclosing variables like this is called a closure. Each call to `multiplier` makes a separate one.

## Rebinding with nonlocal
```run
def counter():
    count = 0

    def tick():
        nonlocal count
        count += 1
        return count

    return tick

a = counter()
b = counter()
print(a(), a(), b())
```

`nonlocal` means use the variable of the nearest enclosing function. Without it, `count += 1` would create a local variable and fail in the same way as the missing `global`. Unlike `global`, the name must already exist in an enclosing function, or Python reports a SyntaxError before the program starts.

! Using `global count` here. It would look for a module-level `count` and ignore the one in `counter`.
? In the last example, why does `b()` return 1 and not 3?
= The second call to `counter` created a new `count`. The two closures do not share it.

=== B-6 | The LEGB rule | 6 | Essential instructor-led content | 20 | 24 | reference/executionmodel | 05_legb_rule
When Python meets a name, it searches four places in a fixed order and stops at the first match.

- L, Local: names assigned in the current function call.
- E, Enclosing: names in any surrounding functions, from the inside out.
- G, Global: names at the top level of the file.
- B, Built-in: names Python always provides, such as `len` and `print`.

If none of the four has the name, Python raises a NameError.

```run
place = "global"

def outer():
    place = "enclosing"

    def inner():
        place = "local"
        return place

    def second():
        return place

    return inner(), second()

print(outer(), place, len("abc"))
```

`inner` finds a local name at once. `second` has none, so the search moves out one level.

Choose a program and a name below. The search lights up each scope in turn and shows where it stops.

:::legb

## What is not a scope
`if`, `for` and `while` blocks do not create a new namespace. A variable assigned in a loop is still there afterwards.

```run
for n in range(3):
    last = n
print(n, last)
```

! Believing that the search depends on where a function is called. It depends on where the function is written.
? A function uses the name `sum` and no variable called `sum` exists in the program. Which scope supplies it?
= Built-in. The first three scopes have no match, so the search reaches the built-in function.

=== B-7 | Variable shadowing | 6 | Guided classroom exercises | 15 | 24 | reference/executionmodel, library/functions | 05_legb_rule
A name in an inner scope hides the same name further out. This is called shadowing. It is often harmless, and sometimes it is the reason a program that worked yesterday fails today.

## Shadowing a global
```run
total = 100

def add(numbers):
    total = 0
    for n in numbers:
        total += n
    return total

print(add([1, 2, 3]), total)
```

This is safe because the function never needed the outer `total`. A different name would still be easier to read.

## Shadowing a built-in
```error
list = [3, 1, 2]
letters = list("abc")
```

`list` now refers to three numbers, and a list cannot be called. The message says 'list' object is not callable, which is confusing until you look for an assignment to `list`.

## Recovering
```run
sum = 5
print(sum)
del sum
print(sum([1, 2]))
```

Deleting the global name uncovers the built-in again. In a notebook, restarting the runtime does the same. The better fix is to rename the variable: `numbers`, `text`, `total` and `largest` are clearer than `list`, `str`, `sum` and `max`.

! Naming a file `random.py` or `json.py`. Your file then hides the library module of the same name when you import it.
? After `max = 10`, does the built-in function still exist?
= Yes. It is hidden, not destroyed. The search finds the global name first.

=== B-8 | Scope errors and shared objects | 6 | Guided classroom exercises | 25 | 20 | reference/executionmodel, tutorial/controlflow | 04_variable_scope
Four mistakes account for most scope trouble. Each has a recognisable symptom.

## NameError
```error
def area(w, h):
    result = w * h

area(3, 4)
print(result)
```

The name exists only during the call. Return the value and store it.

## UnboundLocalError
```error
total = 10

def report():
    print(total)
    total = 0

report()
```

The error is on the `print` line, but the cause is the assignment below it. That assignment makes `total` local in the whole body. UnboundLocalError is a special kind of NameError.

## Mutable arguments
Passing a list does not copy it. The parameter and the caller's variable refer to the same list.

```run
def clean(items):
    items.remove("")
    return items

original = ["pen", "", "ink"]
result = clean(original)
print(original)
print(result is original)
```

If the caller's data must survive, build a new list:

```run
def clean(items):
    return [item for item in items if item]

original = ["pen", "", "ink"]
print(clean(original), original)
```

## Mutable default arguments
A default value is created once, when the `def` line runs. Every call that uses the default shares it.

```run
def add(item, basket=[]):
    basket.append(item)
    return basket

print(add("pen"))
print(add("ink"))
```

The second call was expected to give `['ink']`. Use `None` as the default and create the list inside:

```run
def add(item, basket=None):
    if basket is None:
        basket = []
    basket.append(item)
    return basket

print(add("pen"))
print(add("ink"))
```

! Fixing an UnboundLocalError by adding `global` without asking whether the value should have been a parameter.
? A function does `numbers = numbers + [4]` on its parameter. Does the caller's list change?
= No. The `+` builds a new list and the local name is bound to it. `numbers.append(4)` would change the caller's list.

=== B-9 | Exam technique: tracing functions | 6 | Exam preparation | 30 | 23 | tutorial/controlflow, reference/executionmodel | 04_variable_scope
Function questions reward a steady method. Draw one box for the global names. Each time a function is called, draw a new box beside it. Cross the box out when the call returns, and write the returned value where the call was.

## Trace the changes
```run
n = 3

def change(n):
    n += 2
    return n * 10

m = change(n)
print(n, m, change(m))
```

- Global box: n is 3.
- First call: its own n starts at 3, becomes 5, and 50 is returned.
- Back in the global box: m is 50 and n is still 3.
- Second call: its n starts at 50, becomes 52, and 520 is returned.

## Nested calls work from the inside out
```run
def f(x):
    print("f", x)
    return x + 1

def g(x):
    print("g", x)
    return x * 2

print(g(f(3)))
```

The argument must have a value before `g` can start, so `f` prints first.

## print is not return
```run
def shows(n):
    print(n * 2)

def gives(n):
    return n * 2

a = shows(4)
b = gives(4)
print(a, b)
```

`shows` displays 8 on the screen and hands back `None`. If you try to use its result in a sum, you get a TypeError.

## The missing return
```run
def largest(numbers):
    best = numbers[0]
    for n in numbers:
        if n > best:
            best = n

print(largest([4, 9, 2]))
```

The search is right and the answer is thrown away. When a question prints `None` unexpectedly, look at the last line of the function first.

## Unreachable code
```run
def check(n):
    if n > 0:
        return "positive"
    return "other"
    print("never runs")

print(check(-1))
```

! Writing the printed text of a function as its return value in a trace. Keep two columns: one for the screen, one for the value.
? A function has `return` inside its `for` loop at the same level as the loop body. How many passes run?
= At most one. The function ends during the first pass.

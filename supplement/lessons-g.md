=== G-1 | Stacks: last in, first out | 9 | Guided classroom exercises | 25 | 14 | tutorial/datastructures | 12_stacks_and_queues
## In a nutshell
A stack is a list with one rule: add at the top and take from the top. The last item in is the first one out.

## Think of it like this
Picture a pile of plates. You put a clean plate on top, and the next person takes the top plate. Nobody pulls one out from the middle.

:::stack

## In Python, a list is enough
```run
plates = []
plates.append("blue")
plates.append("red")
plates.append("green")
print(plates.pop())
print(plates[-1])
print(plates)
```

- `append` puts an item on top. This is often called push.
- `pop()` takes the top item off and gives it to you.
- `[-1]` looks at the top without removing it.

## Where you already use stacks
- The undo button removes your most recent change first.
- The back button returns to the last page you visited.
- Python keeps a stack of function calls. That is the call stack in a traceback.

## A real example: matching brackets
```run
def balanced(text):
    opened = []
    for ch in text:
        if ch == "(":
            opened.append(ch)
        elif ch == ")":
            if not opened:
                return False
            opened.pop()
    return not opened

print(balanced("(a + b) * (c)"), balanced("(a + b"), balanced(")("))
```

Each closing bracket cancels the most recent open one. At the end, nothing should be left.

! Calling `pop()` on an empty list. It raises IndexError, so check `if stack:` first.
? You push 1, 2 and 3, pop twice, and push 4. What is on the stack, from bottom to top?
= 1 and then 4. The two pops removed 3 and 2.

=== G-2 | Queues with deque | 9 | Guided classroom exercises | 25 | 14 | library/collections, tutorial/datastructures | 12_stacks_and_queues
## In a nutshell
A queue adds at the back and takes from the front. The first item in is the first one out. In Python, use `deque` for this.

## Think of it like this
It is the line at a bank. New customers join at the back, and the person who has waited longest is served next.

:::queue

```run
from collections import deque

line = deque(["Mona", "Omar"])
line.append("Lina")
print(line.popleft())
print(line.popleft())
print(list(line))
```

The name is pronounced "deck". It is short for double-ended queue, because it is quick at both ends.

## Why not use a list?
`items.pop(0)` works, but every other item then has to move one place forward. With 10 items you will not notice. With 100,000 items it becomes slow. `popleft` does not move anything.

## Keeping only the latest items
```run
from collections import deque

recent = deque(maxlen=3)
for page in ["home", "cart", "help", "pay"]:
    recent.append(page)
print(list(recent))
```

When the queue is full, the oldest item drops off by itself. This suits a list of recent files or the last few sensor readings.

! Mixing up the ends. `pop()` takes from the back, as in a stack. Use `popleft()` for a queue.
? A printer receives three documents. Which structure should it use, and why?
= A queue. The documents should print in the order they arrived.

=== G-3 | Searching and sorting | 9 | Guided classroom exercises | 35 | 14 | library/bisect, howto/sorting | 13_searching_and_speed
## In a nutshell
To find something in a mixed-up list, check every item. If the list is sorted, open it in the middle and throw away half each time.

## Think of it like this
Looking for a name in a printed phone book, you do not start on page 1. You open it near the middle, see whether you are too far on or not far enough, and repeat with the half that is left.

## Checking every item: linear search
```run
def find(items, target):
    for i, item in enumerate(items):
        if item == target:
            return i
    return None

print(find([8, 3, 9, 1], 9))
print(find([8, 3, 9, 1], 5))
```

## Halving a sorted list: binary search
```run
def find_sorted(items, target):
    low, high = 0, len(items) - 1
    while low <= high:
        mid = (low + high) // 2
        if items[mid] == target:
            return mid
        if items[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return None

print(find_sorted([1, 3, 8, 9, 14], 9))
print(find_sorted([1, 3, 8, 9, 14], 4))
```

`low` and `high` mark the part that could still hold the answer. If they cross, the value is not there.

Choose a number and step through the search.

:::binary

## How sorting works
Selection sort is easy to follow. Find the smallest item, move it to the front, and repeat with the rest.

```run
def selection_sort(items):
    items = items[:]
    for i in range(len(items)):
        smallest = i
        for j in range(i + 1, len(items)):
            if items[j] < items[smallest]:
                smallest = j
        items[i], items[smallest] = items[smallest], items[i]
        print(items)
    return items

selection_sort([5, 2, 9, 1])
```

In real programs use `sorted(items)` or `items.sort()`. They are much faster. Write your own only to learn or when an exam asks for it.

! Using binary search on a list that is not sorted. It gives wrong answers without any error message.
? A sorted list has 1,000 items. About how many checks does binary search need at most?
= About 10. Halving 1,000 ten times leaves less than one item.

=== G-4 | How fast is my code? Big-O in simple terms | 9 | Optional advanced learning | 25 | 14 | tutorial/datastructures | 13_searching_and_speed
## In a nutshell
Big-O describes how the work grows when the data grows. It does not measure seconds. It answers one question: if I have twice as much data, how much more work is there?

## Think of it like this
You have a class to deal with.
- You switch on the light. It is one action, however many students there are.
- You hand each student a paper. Twice the students means twice the work.
- Every student shakes hands with every other student. Twice the students means about four times the handshakes.

## The four you will meet first
- O(1), constant: read `items[0]`, or look up a key in a dictionary.
- O(log n), halving: binary search.
- O(n), one pass: a single loop over the data.
- O(n²), every pair: a loop inside a loop over the same data.

## See the difference
:::growth

## Count the steps yourself
```run
def one_pass(n):
    return sum(1 for _ in range(n))

def every_pair(n):
    return sum(1 for i in range(n) for j in range(n))

for n in (10, 20, 40):
    print(n, one_pass(n), every_pair(n))
```

When n doubles, the first count doubles and the second becomes four times as large.

## A common improvement
```run
names = ["Mona", "Omar", "Lina"]
allowed = set(names)
print("Lina" in names, "Lina" in allowed)
```

Both give the same answer. The list is checked item by item, but the set goes almost straight to the place. If you search many times, build a set first.

## Two simplifications
Ignore fixed amounts, and keep the part that grows fastest. A loop followed by another loop is still O(n). Only a loop inside a loop multiplies.

! Worrying about speed when the data is small. For 20 items, choose the version that is easiest to read.
? What is the Big-O of a function that loops through a list once and then prints the first item?
= O(n). The single print adds a fixed amount, which does not change how the work grows.

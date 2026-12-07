# Content for the CPS109 crash-course site.
# Notes use a tiny markup: ## heading, ``` code fences, - lists, | tables |,
# "!! " trap callout, "TIP: " tip callout, `inline code`, **bold**.


def T(code, expect=None, setup=None, raises=None, label=None):
    t = {"code": code}
    if label:
        t["label"] = label
    if setup:
        t["setup"] = setup
    if raises:
        t["raises"] = raises
    else:
        t["expect"] = expect
    return t


# ---------------------------------------------------------------- refresher
REFRESHER = {
    "id": "refresher",
    "title": "Python refresher",
    "nav": "Python refresher",
    "exam": None,
    "summary": "The syntax every exam question leans on, in one place. Skim it first if you're rusty.",
    "notes": r"""
## How exam questions are marked
Each question is a `.py` file with a function stub and a `unittest` class underneath, exactly like `question1_demo.py` from Week 5. Your function is called with arguments and its **return value** is compared to the expected answer.

```
def find_max(numbers):
    '''Return the largest number in the list.'''
    pass

class myTests(unittest.TestCase):
    def test_q1_01(self):
        self.assertEqual(find_max([3, 7, 2, 5]), 7)
```

- Don't rename the file or the function: either one gets a score of 0.
- **Return** the answer. Printing it fails every `assertEqual`.
- A syntax error anywhere means nothing runs. Run the file before time is up.
- Read the asserts: they are the clearest statement of what the question wants.

## Visible tests don't decide your mark
The Week 5 slides are explicit: the tests in the file are **not** used for grading. Marking runs different, hidden tests. In the `find_max` demo, a body that just said `return 7` passed 2 of the 10 visible tests. Hard-coded answers like that lose marks, and a regrade can lower a grade as well as raise one.

Every exercise on this site works the same way. Your code runs against the visible tests, then against hidden ones you can't see.

## Test your own code
Before you trust a solution, try the inputs the specification allows but the examples skip:

- an empty list or string, if the question allows one
- a single item
- all negative numbers (this breaks `biggest = 0`)
- duplicates and ties
- the exact boundary (`>=` vs `>`)
- the target at the very start or very end

The Week 2 exponential-growth bug (`rate ** time` instead of `rate * time`) gave the right answer at time = 1 and the wrong one at time = 2, so testing only time = 1 would have missed it.

## Exam-day checklist
- Fill in your name and TMU email at the top of each file.
- Don't rename the file or the function.
- Save and run the file after your **last** edit. One syntax error means nothing runs.
- Documentation: search the app launcher for `Python3.13Doc` (or `Python3.10Doc`). `help(str)` and `help(list.append)` work in the console too.
- No generative AI and no personal computers.
- Six questions in two hours is about 20 minutes each. Move on and come back.

## Everyday syntax
| Task | Python |
| Integer division, remainder | `17 // 5` gives `3`, `17 % 5` gives `2` |
| Last digit / drop last digit | `n % 10`, `n // 10` |
| Counting loop | `for i in range(len(lst)):` (stops before `len(lst)`) |
| Value and index together | `for i, x in enumerate(lst):` |
| Formatted text | `f"{name} scored {score:.1f}"` |
| Is x in a collection? | `x in lst`, `x in text`, `key in d` |
| Slices | `s[1:]` all but first, `s[:-1]` all but last, `s[::-1]` reversed |

## String methods
| Method | Result |
| `"Hi There".lower()` | `"hi there"` |
| `"a,b,c".split(",")` | `["a", "b", "c"]` |
| `" ".join(["a", "b"])` | `"a b"` |
| `"  pad ".strip()` | `"pad"` |
| `"42".isdigit()` | `True` |
| `"banana".count("a")` | `3` |

Strings are immutable: methods return a new string and the original stays as it was.

## List methods
| Method | What it does |
| `lst.append(x)` | add to the end (changes the list, returns `None`) |
| `lst.pop()` / `lst.pop(i)` | remove and return the last / i-th item |
| `lst.remove(x)` | remove the first `x` (ValueError if missing) |
| `lst.sort()` vs `sorted(lst)` | sort in place (returns `None`) vs new sorted list |
| `lst.index(x)` | position of first `x` |

!! `lst = lst.sort()` sets `lst` to `None`. In-place methods return `None`.

!! `return` inside a loop ends the whole function on the first pass. Put "not found" returns **after** the loop.
""",
    "quizzes": [
        {
            "code": "def double(x):\n    print(x * 2)\n\nresult = double(5)\nprint(result)",
            "options": ["10 then 10", "10 then None", "None then 10", "10 only"],
            "answer": 1,
            "why": "double prints 10 but has no return statement, so it returns None. An assertEqual(double(5), 10) test would fail.",
        },
        {
            "code": "nums = [3, 1, 2]\nnums = nums.sort()\nprint(nums)",
            "options": ["[1, 2, 3]", "[3, 1, 2]", "None", "Error"],
            "answer": 2,
            "why": "sort() changes the list in place and returns None, and that None is what gets assigned back to nums. Use sorted(nums) for a new list.",
        },
        {
            "code": 's = "python"\nprint(s[1:4], s[-1], len(s))',
            "options": ["pyt n 6", "yth n 6", "ytho n 6", "yth n 5"],
            "answer": 1,
            "why": "s[1:4] takes indices 1, 2 and 3 (the end index is excluded), s[-1] is the last character, and len counts all 6 characters.",
        },
        {
            "code": "print(-10 // 3, -10 % 3)",
            "options": ["-3 -1", "-4 2", "-3 1", "-4 -2"],
            "answer": 1,
            "why": "// rounds down toward negative infinity, so -10 // 3 is -4. The remainder makes it add up: 3 × -4 + 2 = -10. (Week 2)",
        },
        {
            "code": "print(round(4.5), round(5.5), round(2.675, 2))",
            "options": ["5 6 2.68", "4 6 2.67", "4 5 2.68", "5 5 2.67"],
            "answer": 1,
            "why": "Exact ties round to the even neighbour (4 and 6). 2.675 is stored as slightly less than 2.675, so it rounds down. (Week 2 optional reading)",
        },
        {
            "code": 'x = int("10.5")\nprint(x)',
            "options": ["10", "10.5", "11", "ValueError"],
            "answer": 3,
            "why": "int() can't parse text with a decimal point. Use float(\"10.5\"), or int(float(\"10.5\")) if you really want 10.",
        },
    ],
    "exercises": [
        {
            "id": "find_max",
            "title": "find_max (the Week 5 demo question)",
            "level": "Warm-up",
            "prompt": "Return the largest number in a non-empty list. Don't use the built-in max(): build the loop yourself.",
            "stub": "def find_max(numbers):\n    '''\n    numbers is a non-empty list of ints or floats.\n    Return the largest number.\n    find_max([3, 7, 2, 5]) returns 7\n    '''\n    pass\n",
            "solution": "def find_max(numbers):\n    biggest = numbers[0]          # start with a real value, not 0\n    for n in numbers:\n        if n > biggest:\n            biggest = n\n    return biggest\n",
            "hints": [
                "Keep a variable holding the biggest value seen so far.",
                "Start it at numbers[0], not 0. Why does 0 break find_max([-8, -3, -10])?",
            ],
            "tests": [
                T("find_max([3, 7, 2, 5])", "7"),
                T("find_max([4])", "4"),
                T("find_max([-8, -3, -10])", "-3"),
                T("find_max([2.5, 6.1, 3.0])", "6.1"),
                T("find_max([10, -10, 10])", "10"),
            ],
            "hidden": [
                T("find_max([-5, -2])", "-2", label="all-negative list"),
                T("find_max([0.5, 0.25])", "0.5", label="largest value first"),
                T("find_max([12, -6, 8])", "12", label="a list not in the examples"),
            ],
        },
        {
            "id": "count_vowels",
            "title": "count_vowels",
            "level": "Warm-up",
            "prompt": "Return how many vowels (a, e, i, o, u) are in text, ignoring case.",
            "stub": "def count_vowels(text):\n    '''\n    count_vowels(\"Hello\") returns 2\n    count_vowels(\"PYTHON\") returns 1\n    '''\n    pass\n",
            "solution": "def count_vowels(text):\n    count = 0\n    for ch in text.lower():\n        if ch in \"aeiou\":\n            count += 1\n    return count\n",
            "hints": ["Loop over text.lower() so you only check lowercase vowels.", "`ch in \"aeiou\"` checks membership in a string."],
            "tests": [
                T('count_vowels("Hello")', "2"),
                T('count_vowels("PYTHON")', "1"),
                T('count_vowels("")', "0"),
                T('count_vowels("aeiouAEIOU")', "10"),
                T('count_vowels("rhythm")', "0"),
            ],
        },
    ],
}

# ---------------------------------------------------------------- loops
LOOPS = {
    "id": "loops",
    "title": "Iteration with conditions",
    "nav": "Iteration + conditions",
    "exam": "One exam question",
    "summary": "Loop over a sequence and decide which items to process. Almost every exam question uses this, so it's the base skill for the other five.",
    "notes": r"""
## The accumulator pattern
Nearly every "loop over a list" question has the same shape: set up a result, loop, decide with an `if`, update, return after the loop.

```
def sum_positive(numbers):
    total = 0                 # 1. start value
    for n in numbers:         # 2. visit every item
        if n > 0:             # 3. decide
            total += n        # 4. update
    return total              # 5. return AFTER the loop
```

| Goal | Start value | Update |
| Count matches | `count = 0` | `count += 1` |
| Sum matches | `total = 0` | `total += x` |
| Collect matches | `result = []` | `result.append(x)` |
| Build text | `out = ""` | `out += ch` |
| Best so far | `best = lst[0]` | `if x > best: best = x` |

## Searching: return early, fail late
To find something, return as soon as you find it. Only decide "not found" after the loop has checked everything.

```
def first_even(numbers):
    for n in numbers:
        if n % 2 == 0:
            return n          # found: stop now
    return None               # checked everything: not found
```

## When you need positions
Use `range(len(lst))` or `enumerate` when the answer is an index, or when you compare neighbours.

```
for i in range(len(nums) - 1):    # stop one early so nums[i + 1] exists
    if nums[i] > nums[i + 1]:
        print("drop at", i)
```

## while loops (on the final)
Week 6 said while loops weren't on the midterm but **are** on the final. Use `while` when you don't know in advance how many repetitions you need. Decide three things: where it starts, what changes each time, and why it eventually stops.

```
count = 1
while count <= 3:
    print(count)
    count += 1
# prints 1 2 3, but count is now 4
```

The condition is checked before every pass, including the first. After the loop `count` is 4, while the `for count in range(1, 4)` version prints the same lines but leaves it at 3. That matters if later code uses `count`.

| Symptom (from the Week 6 slides) | Cause | Fix |
| prints 3 forever | nothing changes `countdown` | decrement inside the body |
| prints 1, 2 instead of 1, 2, 3 | `count < 3` | `count <= 3` |
| sum of 1 + 2 + 3 prints 3 | `total = 0` inside the loop | move it above the loop |
| loop never runs | condition false at the start | check the starting values |

## break, continue and while True
`break` leaves the innermost loop at once. `continue` skips to the next pass. `while True` with a `break` is Python's way to run the body at least once.

```
while True:
    answer = input("Type yes: ")
    if answer == "yes":
        break
```

!! `while x != 1.0: x += 0.1` never stops. Adding 0.1 ten times gives 0.9999999999999999, then it jumps past 1.0. Control the loop with an integer count instead.

!! `if ...: return True` followed by `else: return False` inside the loop only ever checks the first item.

!! Initialise the accumulator **before** the loop. Inside the loop it resets on every pass.

TIP: Before writing code, say the five accumulator steps out loud for the question. Usually the code follows directly.
""",
    "quizzes": [
        {
            "code": "def has_negative(nums):\n    for n in nums:\n        if n < 0:\n            return True\n        else:\n            return False\n\nprint(has_negative([3, -1, 4]))",
            "options": ["True", "False", "None", "Error"],
            "answer": 1,
            "why": "The first item is 3, which is not negative, so the else branch returns False straight away. The loop never reaches -1. The `return False` belongs after the loop.",
        },
        {
            "code": "total = 0\nfor i in range(1, 10, 3):\n    total += i\nprint(total)",
            "options": ["12", "22", "15", "45"],
            "answer": 0,
            "why": "range(1, 10, 3) produces 1, 4, 7 (10 is excluded), and 1 + 4 + 7 = 12.",
        },
        {
            "code": 'words = ["apple", "kiwi", "banana", "fig"]\nresult = []\nfor w in words:\n    if len(w) > 3 and w[0] != "b":\n        result.append(w.upper())\nprint(result)',
            "options": ["['APPLE', 'KIWI', 'BANANA']", "['APPLE', 'KIWI']", "['apple', 'kiwi']", "['APPLE']"],
            "answer": 1,
            "why": "banana fails the second condition and fig fails the first. Both conditions must be true for `and`.",
        },
        {
            "code": "n = 10\nsteps = 0\nwhile n > 1:\n    n = n // 2\n    steps += 1\nprint(steps)",
            "options": ["3", "4", "5", "It never stops"],
            "answer": 0,
            "why": "n goes 10 → 5 → 2 → 1, which is 3 halvings. Loops that halve run about log₂(n) times, which comes back in Big O.",
        },
        {
            "code": "count = 1\nwhile count <= 3:\n    count += 1\nprint(count)",
            "options": ["3", "4", "1", "It never stops"],
            "answer": 1,
            "why": "The body runs for count = 1, 2 and 3, leaving 4. Then 4 <= 3 is False and the loop ends. (Week 6)",
        },
        {
            "code": "for n in range(1, 8):\n    if n == 6:\n        break\n    if n % 2 == 0:\n        continue\n    print(n, end=\" \")",
            "options": ["1 3 5", "1 3 5 7", "2 4", "1 2 3 4 5"],
            "answer": 0,
            "why": "continue skips the even numbers, and break ends the loop at 6 before 7 is reached.",
        },
    ],
    "exercises": [
        {
            "id": "sum_of_evens",
            "title": "sum_of_evens",
            "level": "Core",
            "prompt": "Return the sum of the even numbers in the list. Return 0 for an empty list.",
            "stub": "def sum_of_evens(numbers):\n    '''\n    sum_of_evens([1, 2, 3, 4]) returns 6\n    sum_of_evens([]) returns 0\n    '''\n    pass\n",
            "solution": "def sum_of_evens(numbers):\n    total = 0\n    for n in numbers:\n        if n % 2 == 0:\n            total += n\n    return total\n",
            "hints": ["A number is even when n % 2 == 0.", "Accumulator: total = 0 before the loop, return total after it."],
            "tests": [
                T("sum_of_evens([1, 2, 3, 4])", "6"),
                T("sum_of_evens([])", "0"),
                T("sum_of_evens([1, 3, 5])", "0"),
                T("sum_of_evens([-2, 3, -4])", "-6"),
                T("sum_of_evens([10])", "10"),
            ],
        },
        {
            "id": "long_words",
            "title": "long_words",
            "level": "Core",
            "prompt": "Return a new list of the words longer than n characters, in their original order.",
            "stub": "def long_words(words, n):\n    '''\n    long_words([\"hi\", \"hello\", \"hey\", \"python\"], 3) returns [\"hello\", \"python\"]\n    '''\n    pass\n",
            "solution": "def long_words(words, n):\n    result = []\n    for w in words:\n        if len(w) > n:\n            result.append(w)\n    return result\n",
            "hints": ["Start with result = [] and append the words that qualify.", "Longer than n means len(w) > n, not >=."],
            "tests": [
                T('long_words(["hi", "hello", "hey", "python"], 3)', '["hello", "python"]'),
                T("long_words([], 2)", "[]"),
                T('long_words(["a", "bb"], 5)', "[]"),
                T('long_words(["same", "size"], 3)', '["same", "size"]'),
                T('long_words(["abc", "abcd"], 3)', '["abcd"]'),
            ],
        },
        {
            "id": "first_negative_index",
            "title": "first_negative_index",
            "level": "Core",
            "prompt": "Return the index of the first negative number, or -1 if there isn't one.",
            "stub": "def first_negative_index(numbers):\n    '''\n    first_negative_index([3, 5, -2, -7]) returns 2\n    first_negative_index([1, 2]) returns -1\n    '''\n    pass\n",
            "solution": "def first_negative_index(numbers):\n    for i in range(len(numbers)):\n        if numbers[i] < 0:\n            return i          # found it: stop now\n    return -1                 # only after checking every item\n",
            "hints": ["You need the position, so loop with range(len(numbers)) or enumerate.", "return -1 goes after the loop, not in an else."],
            "tests": [
                T("first_negative_index([3, 5, -2, -7])", "2"),
                T("first_negative_index([1, 2])", "-1"),
                T("first_negative_index([])", "-1"),
                T("first_negative_index([-1])", "0"),
                T("first_negative_index([0, 0, -0.5])", "2"),
            ],
        },
    ],
}

# ---------------------------------------------------------------- 2D lists
GRIDS = {
    "id": "grids",
    "title": "Two-dimensional lists",
    "nav": "2D lists",
    "exam": "One exam question",
    "summary": "Traverse rows and their elements, and use nested indices to read or change an entry.",
    "notes": r"""
## A list of rows
A 2D list is a list whose items are lists. `grid[r]` is a whole row, and `grid[r][c]` is one cell: row first, then column.

```
grid = [[1, 2, 3],
        [4, 5, 6]]

grid[1]         # [4, 5, 6]
grid[1][0]      # 4
len(grid)       # 2  -> number of rows
len(grid[0])    # 3  -> number of columns (in row 0)
```

## Two ways to traverse
Loop by **value** when you only need to read. Loop by **index** when you need to change cells or report positions.

```
# read only: by value
total = 0
for row in grid:
    for x in row:
        total += x

# change cells: by index
for r in range(len(grid)):
    for c in range(len(grid[r])):
        grid[r][c] = grid[r][c] * 10
```

Use `len(grid[r])` for the inner range. It still works when rows have different lengths.

Watch both loops run on a small grid. The first pair of loops never touches the grid; the second changes each cell.

TRACE: by_index

## Building a new grid
Build each row as its own list, then append the row.

```
def doubled(grid):
    result = []
    for row in grid:
        new_row = []
        for x in row:
            new_row.append(x * 2)
        result.append(new_row)
    return result
```

## Going down a column
Fix the column `c` and walk down the rows.

```
def column_total(grid, c):
    total = 0
    for r in range(len(grid)):
        total += grid[r][c]
    return total
```

## Copies: alias, shallow, deep (Week 4)
```
a = [[1, 2], [3, 4]]
b = a                  # alias: the same list under two names
c = a[:]               # shallow: new outer list, same inner rows
import copy
d = copy.deepcopy(a)   # deep: new rows too

a[0][0] = 99
# b[0][0] is 99, c[0][0] is 99, d[0][0] is still 1
```

A shallow copy (`a[:]`, `list(a)`, `a.copy()`) is enough for a flat list of numbers. For a grid you plan to change, copy each row: `[row[:] for row in a]`.

!! `for x in row: x = 0` does **not** change the grid. `x` is a separate name. Write `grid[r][c] = 0`.

!! `[[0] * 3] * 3` makes three references to the **same** row, so changing one changes all of them. Use `[[0] * 3 for _ in range(3)]`.

TRACE: shared_rows

TIP: If a question says "modify the grid" and the test checks the grid afterwards, change it in place and don't build a copy.
""",
    "quizzes": [
        {
            "code": "grid = [[1, 2, 3], [4, 5, 6]]\nprint(grid[1][0], len(grid), len(grid[0]))",
            "options": ["2 3 2", "4 2 3", "4 3 2", "IndexError"],
            "answer": 1,
            "why": "grid[1] is the second row [4, 5, 6] and its index 0 is 4. There are 2 rows, and row 0 has 3 columns.",
        },
        {
            "code": "grid = [[0] * 3] * 2\ngrid[0][1] = 9\nprint(grid)",
            "options": ["[[0, 9, 0], [0, 0, 0]]", "[[0, 9, 0], [0, 9, 0]]", "[[9, 9, 9], [0, 0, 0]]", "Error"],
            "answer": 1,
            "why": "`* 2` copies the reference to one row, so both rows are the same list object. Build rows with a comprehension to get separate lists.",
        },
        {
            "code": "grid = [[1, 2], [3, 4]]\nfor row in grid:\n    for x in row:\n        x = x * 2\nprint(grid)",
            "options": ["[[2, 4], [6, 8]]", "[[1, 2], [3, 4]]", "[[2, 2], [6, 4]]", "Error"],
            "answer": 1,
            "why": "Assigning to x rebinds the loop variable only. The grid is unchanged; to change it, write grid[r][c] = ... using indices.",
        },
        {
            "code": "grid = [[1, 2, 3],\n        [4, 5, 6],\n        [7, 8, 9]]\ntotal = 0\nfor i in range(len(grid)):\n    total += grid[i][len(grid) - 1 - i]\nprint(total)",
            "options": ["15", "12", "45", "IndexError"],
            "answer": 0,
            "why": "This walks the anti-diagonal: grid[0][2] = 3, grid[1][1] = 5, grid[2][0] = 7. 3 + 5 + 7 = 15.",
        },
    ],
    "exercises": [
        {
            "id": "row_sums",
            "title": "row_sums",
            "level": "Core",
            "prompt": "Return a list containing the sum of each row.",
            "stub": "def row_sums(grid):\n    '''\n    row_sums([[1, 2], [3, 4]]) returns [3, 7]\n    row_sums([]) returns []\n    '''\n    pass\n",
            "solution": "def row_sums(grid):\n    result = []\n    for row in grid:\n        total = 0\n        for x in row:\n            total += x\n        result.append(total)\n    return result\n",
            "hints": ["Outer loop over rows; the inner loop totals one row.", "Reset total = 0 at the start of each row, inside the outer loop."],
            "tests": [
                T("row_sums([[1, 2], [3, 4]])", "[3, 7]"),
                T("row_sums([[5]])", "[5]"),
                T("row_sums([[], [1, 1]])", "[0, 2]"),
                T("row_sums([])", "[]"),
                T("row_sums([[-1, 1, 2], [10, 20, 30]])", "[2, 60]"),
            ],
        },
        {
            "id": "count_value",
            "title": "count_value",
            "level": "Core",
            "prompt": "Return how many times target appears anywhere in the grid.",
            "stub": "def count_value(grid, target):\n    '''\n    count_value([[1, 2, 1], [1, 0, 3]], 1) returns 3\n    '''\n    pass\n",
            "solution": "def count_value(grid, target):\n    count = 0\n    for row in grid:\n        for x in row:\n            if x == target:\n                count += 1\n    return count\n",
            "hints": ["Nested loops, with one counter that is set up before both loops."],
            "tests": [
                T("count_value([[1, 2, 1], [1, 0, 3]], 1)", "3"),
                T("count_value([[]], 5)", "0"),
                T('count_value([["a", "b"], ["b", "b"]], "b")', "3"),
                T("count_value([[7, 7], [7]], 7)", "3"),
            ],
        },
        {
            "id": "replace_negatives",
            "title": "replace_negatives (modify in place)",
            "level": "Core",
            "prompt": "Change every negative number in the grid to 0. Modify the grid itself and return nothing. The tests check the grid afterwards.",
            "stub": "def replace_negatives(grid):\n    '''\n    g = [[1, -2], [-3, 4]]\n    replace_negatives(g)\n    g is now [[1, 0], [0, 4]]\n    '''\n    pass\n",
            "solution": "def replace_negatives(grid):\n    for r in range(len(grid)):\n        for c in range(len(grid[r])):\n            if grid[r][c] < 0:\n                grid[r][c] = 0\n",
            "hints": ["You must loop by index so you can assign to grid[r][c].", "No return statement needed; the function returns None."],
            "tests": [
                T("g", "[[1, 0], [0, 4]]", setup="g = [[1, -2], [-3, 4]]\nreplace_negatives(g)"),
                T("g", "[[0, 0, 0]]", setup="g = [[-1, -5, -9]]\nreplace_negatives(g)"),
                T("g", "[[1, 2], [3]]", setup="g = [[1, 2], [3]]\nreplace_negatives(g)"),
                T("replace_negatives([[1]])", "None"),
            ],
        },
        {
            "id": "column_sums",
            "title": "column_sums",
            "level": "Stretch",
            "prompt": "The grid is rectangular with at least one row. Return a list of the sum of each column.",
            "stub": "def column_sums(grid):\n    '''\n    column_sums([[1, 2, 3], [4, 5, 6]]) returns [5, 7, 9]\n    '''\n    pass\n",
            "solution": "def column_sums(grid):\n    result = []\n    for c in range(len(grid[0])):      # one pass per column\n        total = 0\n        for r in range(len(grid)):     # walk down the rows\n            total += grid[r][c]\n        result.append(total)\n    return result\n",
            "hints": ["Swap the usual loop order: the outer loop is over columns.", "The number of columns is len(grid[0])."],
            "tests": [
                T("column_sums([[1, 2, 3], [4, 5, 6]])", "[5, 7, 9]"),
                T("column_sums([[7]])", "[7]"),
                T("column_sums([[1, 1], [2, 2], [3, 3]])", "[6, 6]"),
                T("column_sums([[0, -1]])", "[0, -1]"),
            ],
        },
    ],
}

# ---------------------------------------------------------------- dictionaries
DICTS = {
    "id": "dicts",
    "title": "Dictionaries",
    "nav": "Dictionaries",
    "exam": "One exam question",
    "summary": "Recognise when storing or retrieving a value by key simplifies the problem. The exam may leave the choice of data structure to you.",
    "notes": r"""
## Keys map to values
```
ages = {"ana": 19, "bo": 22}
ages["cy"] = 20         # add a new key
ages["ana"] += 1        # update an existing key
ages["zed"]             # KeyError: 'zed'
ages.get("zed", 0)      # 0  (default instead of crashing)
"bo" in ages            # True  (checks keys, not values)
```

## Three patterns that solve most questions
**Counting.** `get` with a default of 0 handles the first time you see a key.
```
counts = {}
for word in words:
    counts[word] = counts.get(word, 0) + 1
```

**Grouping.** Create the list the first time you see the key, then append.
```
groups = {}
for word in words:
    key = len(word)
    if key not in groups:
        groups[key] = []
    groups[key].append(word)
```

**Finding the best entry.** Loop over the items and keep the best key so far.
```
best = None
for name, score in scores.items():
    if best is None or score > scores[best]:
        best = name
```

## Looping over a dictionary
| Loop | Gives you |
| `for k in d:` | each key |
| `for v in d.values():` | each value |
| `for k, v in d.items():` | each key and value pair |

Dictionaries keep keys in the order they were first added.

## When should you reach for a dict?
- The question says "for each name, ..." or "how many times ...".
- You keep searching a list for a matching name: look it up by key instead.
- You need a total or a list per category.

## Lists of dictionaries and nested values
A dictionary describes one thing; a list holds many of them (Week 7b).

```
students = [{"name": "Alice", "major": "CS"},
            {"name": "Bob", "major": "Math"}]
for s in students:
    print(s["name"], s["major"])

person = {"contact": {"email": "a@b.ca"}, "hobbies": ["chess"]}
person["contact"]["email"]     # one bracket per level
person["hobbies"].append("go")  # change a list stored in a dict
```

!! `key in d` checks **keys** only. `90 in grades` is False even if someone scored 90. Use `90 in grades.values()` (which scans every value).

!! Keys must be immutable: strings, numbers and tuples work, lists don't.

!! `d[key]` on a missing key raises KeyError. Use `in` or `get` when the key might not exist.
""",
    "quizzes": [
        {
            "code": 'd = {"a": 1, "b": 2}\nd["a"] += 5\nd["c"] = 0\nprint(len(d), d["a"])',
            "options": ["2 6", "3 6", "3 1", "KeyError"],
            "answer": 1,
            "why": "d['a'] becomes 6 and 'c' is a new key, so there are 3 keys.",
        },
        {
            "code": 'counts = {}\nfor ch in "banana":\n    counts[ch] = counts.get(ch, 0) + 1\nprint(counts)',
            "options": ["{'b': 1, 'a': 3, 'n': 2}", "{'a': 3, 'b': 1, 'n': 2}", "{'b': 1, 'a': 1, 'n': 1}", "KeyError"],
            "answer": 0,
            "why": "Keys appear in the order they were first added (b, a, n), and get(ch, 0) supplies 0 the first time each letter appears.",
        },
        {
            "code": 'd = {"x": 1}\nprint(d["y"])',
            "options": ["None", "0", "KeyError: 'y'", "{}"],
            "answer": 2,
            "why": "Square brackets on a missing key raise KeyError. d.get('y') would return None instead.",
        },
        {
            "code": 'prices = {"tea": 2, "cake": 5}\nfor item in prices:\n    print(item, end=" ")',
            "options": ["2 5", "tea cake", "('tea', 2) ('cake', 5)", "tea 2 cake 5"],
            "answer": 1,
            "why": "Looping over a dict directly gives its keys. Use .items() to get the pairs.",
        },
    ],
    "exercises": [
        {
            "id": "char_counts",
            "title": "char_counts",
            "level": "Core",
            "prompt": "Return a dictionary mapping each character in text to the number of times it appears.",
            "stub": "def char_counts(text):\n    '''\n    char_counts(\"aab\") returns {\"a\": 2, \"b\": 1}\n    '''\n    pass\n",
            "solution": "def char_counts(text):\n    counts = {}\n    for ch in text:\n        counts[ch] = counts.get(ch, 0) + 1\n    return counts\n",
            "hints": ["This is the counting pattern. counts.get(ch, 0) avoids the KeyError."],
            "tests": [
                T('char_counts("aab")', '{"a": 2, "b": 1}'),
                T('char_counts("")', "{}"),
                T('char_counts("hello")', '{"h": 1, "e": 1, "l": 2, "o": 1}'),
                T('char_counts("a a")', '{"a": 2, " ": 1}'),
            ],
        },
        {
            "id": "most_frequent",
            "title": "most_frequent",
            "level": "Core",
            "prompt": "Return the word that appears most often in a non-empty list. If there is a tie, return the one that appears first in the list.",
            "stub": "def most_frequent(words):\n    '''\n    most_frequent([\"a\", \"b\", \"a\"]) returns \"a\"\n    most_frequent([\"x\", \"y\", \"y\", \"x\"]) returns \"x\"   (tie: x came first)\n    '''\n    pass\n",
            "solution": "def most_frequent(words):\n    counts = {}\n    for w in words:\n        counts[w] = counts.get(w, 0) + 1\n    best = words[0]\n    for w in words:\n        if counts[w] > counts[best]:   # strictly greater keeps the earlier word on ties\n            best = w\n    return best\n",
            "hints": ["Two steps: count everything first, then pick the winner.", "Use > rather than >= so an earlier word keeps its place on a tie."],
            "tests": [
                T('most_frequent(["a", "b", "a"])', '"a"'),
                T('most_frequent(["x", "y", "y", "x"])', '"x"'),
                T('most_frequent(["solo"])', '"solo"'),
                T('most_frequent(["b", "a", "a", "b", "c", "c", "c"])', '"c"'),
            ],
        },
        {
            "id": "group_by_length",
            "title": "group_by_length",
            "level": "Core",
            "prompt": "Return a dictionary mapping each word length to the list of words with that length, in their original order.",
            "stub": "def group_by_length(words):\n    '''\n    group_by_length([\"hi\", \"yo\", \"hey\"]) returns {2: [\"hi\", \"yo\"], 3: [\"hey\"]}\n    '''\n    pass\n",
            "solution": "def group_by_length(words):\n    groups = {}\n    for w in words:\n        key = len(w)\n        if key not in groups:\n            groups[key] = []\n        groups[key].append(w)\n    return groups\n",
            "hints": ["Grouping pattern: create an empty list the first time you see a key."],
            "tests": [
                T('group_by_length(["hi", "yo", "hey"])', '{2: ["hi", "yo"], 3: ["hey"]}'),
                T("group_by_length([])", "{}"),
                T('group_by_length(["a", "bb", "c"])', '{1: ["a", "c"], 2: ["bb"]}'),
            ],
        },
        {
            "id": "total_by_customer",
            "title": "total_by_customer",
            "level": "Stretch",
            "prompt": "orders is a list of (name, amount) tuples. Return a dictionary of each customer's total spend.",
            "stub": "def total_by_customer(orders):\n    '''\n    total_by_customer([(\"ana\", 10), (\"bo\", 5), (\"ana\", 2.5)])\n        returns {\"ana\": 12.5, \"bo\": 5}\n    '''\n    pass\n",
            "solution": "def total_by_customer(orders):\n    totals = {}\n    for name, amount in orders:        # unpack each tuple\n        totals[name] = totals.get(name, 0) + amount\n    return totals\n",
            "hints": ["`for name, amount in orders:` unpacks each tuple.", "It's the counting pattern, adding amount instead of 1."],
            "tests": [
                T('total_by_customer([("ana", 10), ("bo", 5), ("ana", 2.5)])', '{"ana": 12.5, "bo": 5}'),
                T("total_by_customer([])", "{}"),
                T('total_by_customer([("x", 1), ("x", 1), ("x", 1)])', '{"x": 3}'),
            ],
        },
    ],
}

# ---------------------------------------------------------------- exceptions
EXCEPTIONS = {
    "id": "exceptions",
    "title": "Exceptions",
    "nav": "Exceptions",
    "exam": "One exam question",
    "summary": "Raise an exception, and catch one with try and except. The instructor said else and finally shouldn't be needed.",
    "notes": r"""
## Catching: try / except
Put the line that might fail in `try`. If it raises the named exception, Python jumps to the matching `except` and skips the rest of the `try` block.

```
try:
    value = int(text)          # may raise ValueError
    print("converted")         # skipped if int() failed
except ValueError:
    value = 0
```

| Exception | Typical cause |
| `ValueError` | right type, bad value: `int("12a")` |
| `ZeroDivisionError` | `x / 0` or `x // 0` |
| `IndexError` | `lst[99]` on a short list |
| `KeyError` | `d["missing"]` |
| `TypeError` | `"3" + 4`, or calling with the wrong number of arguments |

## Raising: signal bad input yourself
`raise` stops the function immediately. Nothing after it runs, including the `return`.

```
def set_age(age):
    if age < 0:
        raise ValueError("age cannot be negative")
    return age
```

## The exam combination: one function raises, another catches
```
def is_valid_age(age):
    try:
        set_age(age)
        return True
    except ValueError as e:
        print("rejected:", e)     # e holds the message
        return False
```

## How the tests check for exceptions
```
def test_negative(self):
    with self.assertRaises(ValueError):
        set_age(-1)
```

This test passes only if `set_age(-1)` actually **raises** ValueError. Printing an error message or returning `"ValueError"` both fail it.

## Custom exceptions and assertions
```
class InsufficientFundsError(Exception):
    pass                       # inheriting from Exception is enough

raise InsufficientFundsError("balance too low")

assert len(items) > 0, "items must not be empty"   # AssertionError if false
```

## Exceptions travel up to the caller
If a function doesn't catch an exception, it passes ("bubbles up") to whoever called it, then to their caller, and so on (Week 9).

```
def divide(a, b):
    return a / b                     # no try here

def handle(a, b):
    try:
        print(divide(a, b))
    except ZeroDivisionError:
        print("b must not be zero")  # caught one level up
```

## Order of except clauses
Python uses the **first** matching `except`. Exceptions form a family tree: `ZeroDivisionError` is a kind of `ArithmeticError`, which is a kind of `Exception`. So put specific handlers before broad ones. `except (TypeError, ValueError) as e:` handles two types the same way.

!! `except Exception: pass` hides the failure. The function then returns `None` and you never learn what went wrong. Week 9 flagged this as a pattern to avoid.

!! If a function returns -1 for "not found", test `index == -1`, never `if not index`. Index 0 is a valid result, and `not 0` is True.

!! A bare `except:` catches everything, including your own typos (NameError). Name the exception you expect.

!! Read the question for **which** exception to raise. `raise ValueError` won't satisfy `assertRaises(TypeError)`.
""",
    "quizzes": [
        {
            "code": 'try:\n    x = int("12a")\n    print("A")\nexcept ValueError:\n    print("B")\nprint("C")',
            "options": ["A C", "B C", "A B C", "B"],
            "answer": 1,
            "why": 'int("12a") raises ValueError, so print("A") is skipped. The except prints B, and execution then carries on after the try statement to print C.',
        },
        {
            "code": 'def f(n):\n    if n < 0:\n        raise ValueError("negative")\n    return n * 2\n\ntry:\n    print(f(3))\n    print(f(-1))\n    print(f(5))\nexcept ValueError as e:\n    print("caught", e)',
            "options": ["6, caught negative, 10", "6, caught negative", "caught negative", "6, 10"],
            "answer": 1,
            "why": "f(3) prints 6. f(-1) raises, so control jumps to except and f(5) never runs.",
        },
        {
            "ask": "Which body for withdraw passes this test?",
            "code": "with self.assertRaises(ValueError):\n    withdraw(-5)",
            "options": ['print("ValueError")', "return ValueError", 'raise ValueError("amount must be positive")', 'return "error"'],
            "answer": 2,
            "why": "assertRaises needs the exception to actually be raised. Printing or returning something is a normal return and the test fails.",
        },
        {
            "code": 'lst = [1, 2, 3]\ntry:\n    print(lst[3])\nexcept KeyError:\n    print("key")\nexcept IndexError:\n    print("index")',
            "options": ["key", "index", "3", "Crash with IndexError"],
            "answer": 1,
            "why": "lst[3] is past the end, so it raises IndexError. Python tries each except in order and runs the first one that matches.",
        },
        {
            "code": 'try:\n    x = 1 / 0\nexcept Exception:\n    print("general")\nexcept ZeroDivisionError:\n    print("zero")',
            "options": ["zero", "general", "general then zero", "Crash"],
            "answer": 1,
            "why": "ZeroDivisionError is a kind of Exception, so the first handler matches and the second is never reached. Put specific handlers first. (Week 9 practice question 2)",
        },
    ],
    "exercises": [
        {
            "id": "safe_divide",
            "title": "safe_divide",
            "level": "Core",
            "prompt": "Return a / b. If b is 0, return None instead of crashing. Use try / except, not an if.",
            "stub": "def safe_divide(a, b):\n    '''\n    safe_divide(10, 2) returns 5.0\n    safe_divide(1, 0) returns None\n    '''\n    pass\n",
            "solution": "def safe_divide(a, b):\n    try:\n        return a / b\n    except ZeroDivisionError:\n        return None\n",
            "hints": ["Dividing by zero raises ZeroDivisionError."],
            "tests": [
                T("safe_divide(10, 2)", "5.0"),
                T("safe_divide(1, 0)", "None"),
                T("safe_divide(0, 5)", "0.0"),
                T("safe_divide(-9, 3)", "-3.0"),
            ],
        },
        {
            "id": "check_age",
            "title": "check_age (raise)",
            "level": "Core",
            "prompt": "Raise a ValueError if age is below 0 or above 150. Otherwise return age.",
            "stub": "def check_age(age):\n    '''\n    check_age(20) returns 20\n    check_age(-1) raises ValueError\n    '''\n    pass\n",
            "solution": "def check_age(age):\n    if age < 0 or age > 150:\n        raise ValueError(\"age must be between 0 and 150\")\n    return age\n",
            "hints": ["`raise ValueError(\"message\")`, not print.", "Check the boundaries: 0 and 150 are both allowed."],
            "tests": [
                T("check_age(20)", "20"),
                T("check_age(0)", "0"),
                T("check_age(150)", "150"),
                T("check_age(-1)", raises="ValueError"),
                T("check_age(151)", raises="ValueError"),
            ],
        },
        {
            "id": "parse_scores",
            "title": "parse_scores",
            "level": "Core",
            "prompt": "items is a list of strings. Convert each one with int() and return the list of ints, skipping any string that int() can't convert.",
            "stub": "def parse_scores(items):\n    '''\n    parse_scores([\"10\", \"x\", \"7\"]) returns [10, 7]\n    '''\n    pass\n",
            "solution": "def parse_scores(items):\n    scores = []\n    for item in items:\n        try:\n            scores.append(int(item))\n        except ValueError:\n            pass                     # skip this one, keep looping\n    return scores\n",
            "hints": ["Put the try inside the loop so one bad item doesn't end the whole loop.", "int(\" 5\") works because int() ignores surrounding spaces, but int(\"4.5\") raises ValueError."],
            "tests": [
                T('parse_scores(["10", "x", "7"])', "[10, 7]"),
                T("parse_scores([])", "[]"),
                T('parse_scores(["a", "b"])', "[]"),
                T('parse_scores([" 5", "-3", "4.5"])', "[5, -3]"),
            ],
        },
        {
            "id": "withdraw",
            "title": "withdraw (custom exception)",
            "level": "Stretch",
            "prompt": "Return balance - amount. Raise ValueError if amount <= 0, and raise the given InsufficientFundsError if amount is more than balance.",
            "stub": "class InsufficientFundsError(Exception):\n    pass\n\n\ndef withdraw(balance, amount):\n    '''\n    withdraw(100, 30) returns 70\n    withdraw(50, 80) raises InsufficientFundsError\n    withdraw(50, 0) raises ValueError\n    '''\n    pass\n",
            "solution": "class InsufficientFundsError(Exception):\n    pass\n\n\ndef withdraw(balance, amount):\n    if amount <= 0:\n        raise ValueError(\"amount must be positive\")\n    if amount > balance:\n        raise InsufficientFundsError(\"not enough money\")\n    return balance - amount\n",
            "hints": ["Two separate if checks, each with its own raise.", "Withdrawing exactly the balance is allowed."],
            "tests": [
                T("withdraw(100, 30)", "70"),
                T("withdraw(50, 50)", "0"),
                T("withdraw(50, 80)", raises="InsufficientFundsError"),
                T("withdraw(50, 0)", raises="ValueError"),
                T("withdraw(50, -5)", raises="ValueError"),
            ],
        },
    ],
}

# ---------------------------------------------------------------- recursion
RECURSION = {
    "id": "recursion",
    "title": "Recursion",
    "nav": "Recursion",
    "exam": "One exam question (must be recursive)",
    "summary": "Solve a problem by calling the same function on a smaller version of it. The instructor said an iterative answer to this question gets zero.",
    "notes": r"""
## Three questions, every time
1. **Base case**: what is the smallest input I can answer directly?
2. **Smaller problem**: how do I make the input smaller so it moves toward the base case?
3. **Combine**: if the recursive call hands me the right answer for the smaller input, how do I finish?

```
def solve(data):
    if <data is the smallest case>:     # 1. base case
        return <direct answer>
    rest = solve(<smaller data>)        # 2. trust the recursive call
    return <combine first piece with rest>   # 3. finish the job
```

## Ways to make the input smaller
| Input | Peel off | Smaller input | Base case |
| number n | `n` | `n - 1` | `n == 0` (or 1) |
| digits of n | `n % 10` | `n // 10` | `n < 10` |
| list | `lst[0]` | `lst[1:]` | `lst == []` |
| string | `s[0]` or `s[-1]` | `s[1:]` or `s[:-1]` | `s == ""` |

## Worked example: sum a list
```
def sum_list(nums):
    if nums == []:                       # empty list sums to 0
        return 0
    return nums[0] + sum_list(nums[1:])  # first + sum of the rest
```

Trace `sum_list([2, 4, 6])`. Each call waits for the one below it to answer:

```
sum_list([2, 4, 6]) = 2 + sum_list([4, 6])
sum_list([4, 6])    = 4 + sum_list([6])
sum_list([6])       = 6 + sum_list([])
sum_list([])        = 0                  <- base case
...then answers return upward: 6, 10, 12
```

## No loops, no comprehensions
The professor's practice questions all say: **"Use recursion without loops or comprehensions."** So `for`, `while` and `[x for x in ...]` are out, even alongside a recursive call. The checker on this site enforces the same rule.

## Need an index? Use a helper
The practice questions also allow **a recursive helper function**. When the answer is a position, or you need a running count, let the helper carry it as an extra parameter.

```
def first_space(text):
    return first_space_from(text, 0)       # start the search at index 0

def first_space_from(text, i):
    if i == len(text):                     # ran off the end: not found
        return None
    if text[i] == " ":
        return i
    return first_space_from(text, i + 1)   # same text, next index
```

The helper never slices, so it can report the original index directly.

## Lists of lists
When an item might itself be a list, recurse on that item **and** on the rest of the list.

```
def nested_sum(lst):
    if lst == []:
        return 0
    first = lst[0]
    if isinstance(first, list):
        return nested_sum(first) + nested_sum(lst[1:])
    return first + nested_sum(lst[1:])
```

!! Forgetting `return` on the recursive line makes the function return `None`, and the caller then crashes with `int + NoneType`.

!! No reachable base case means `RecursionError: maximum recursion depth exceeded`. In the Week 8 demo that happened after about 967 calls. The lecture's own `factorial` with base case `n == 1` does this for `factorial(0)`.

!! On the exam, an iterative solution to the recursion question scores zero. The checker here flags functions that never call themselves and any `for` or `while`, including comprehensions.
""",
    "quizzes": [
        {
            "code": "def mystery(n):\n    if n == 0:\n        return 0\n    return n + mystery(n - 1)\n\nprint(mystery(4))",
            "options": ["4", "10", "24", "RecursionError"],
            "answer": 1,
            "why": "4 + 3 + 2 + 1 + 0 = 10. This adds rather than multiplies, so it is not factorial.",
        },
        {
            "code": "def total(lst):\n    if lst == []:\n        return 0\n    lst[0] + total(lst[1:])\n\nprint(total([1, 2, 3]))",
            "options": ["6", "None", "TypeError", "0"],
            "answer": 2,
            "why": "The recursive line has no return. total([3]) works out 3 + 0 but returns None, and then total([2, 3]) tries 2 + None, which raises TypeError.",
        },
        {
            "code": 'def countdown(n):\n    if n == 0:\n        print("go")\n        return\n    print(n)\n    countdown(n - 1)\n    print(n)\n\ncountdown(2)',
            "options": ["2 1 go", "2 1 go 1 2", "2 1 go 2 1", "go 1 2"],
            "answer": 1,
            "why": "Lines before the recursive call run on the way down (2, 1). Lines after it run on the way back up, in reverse order (1, 2).",
        },
        {
            "ask": "How many calls does fib(4) make, counting the first?",
            "code": "def fib(n):\n    if n <= 1:\n        return n\n    return fib(n - 1) + fib(n - 2)\n\nfib(4)",
            "options": ["4", "5", "9", "16"],
            "answer": 2,
            "why": "fib(4) calls fib(3) and fib(2), and the tree repeats work: 1 + 5 calls for fib(3) + 3 calls for fib(2) = 9. The count roughly doubles as n grows, which is exponential (see Big O).",
        },
    ],
    "exercises": [
        {
            "id": "sum_list",
            "title": "sum_list",
            "level": "Core",
            "mustRecurse": "sum_list",
            "prompt": "Return the sum of a list of numbers. Use recursion, no loops.",
            "stub": "def sum_list(nums):\n    '''\n    sum_list([1, 2, 3, 4]) returns 10\n    sum_list([]) returns 0\n    '''\n    pass\n",
            "solution": "def sum_list(nums):\n    if nums == []:\n        return 0\n    return nums[0] + sum_list(nums[1:])\n",
            "hints": ["Base case: the empty list sums to 0.", "First item + sum_list of the rest (nums[1:])."],
            "tests": [
                T("sum_list([])", "0"),
                T("sum_list([5])", "5"),
                T("sum_list([1, 2, 3, 4])", "10"),
                T("sum_list([-1, 1])", "0"),
            ],
        },
        {
            "id": "reverse_string",
            "title": "reverse_string",
            "level": "Core",
            "mustRecurse": "reverse_string",
            "prompt": "Return s reversed, using recursion. No slicing with [::-1] and no loops.",
            "stub": "def reverse_string(s):\n    '''\n    reverse_string(\"abc\") returns \"cba\"\n    '''\n    pass\n",
            "solution": "def reverse_string(s):\n    if s == \"\":\n        return \"\"\n    return reverse_string(s[1:]) + s[0]   # reversed rest, then the first char\n",
            "hints": ["The reverse of \"abc\" is the reverse of \"bc\" followed by \"a\"."],
            "tests": [
                T('reverse_string("")', '""'),
                T('reverse_string("a")', '"a"'),
                T('reverse_string("abc")', '"cba"'),
                T('reverse_string("racecar")', '"racecar"'),
                T('reverse_string("CPS109")', '"901SPC"'),
            ],
        },
        {
            "id": "sum_digits",
            "title": "sum_digits",
            "level": "Core",
            "mustRecurse": "sum_digits",
            "prompt": "n is a non-negative integer. Return the sum of its digits, using recursion.",
            "stub": "def sum_digits(n):\n    '''\n    sum_digits(1234) returns 10\n    sum_digits(0) returns 0\n    '''\n    pass\n",
            "solution": "def sum_digits(n):\n    if n < 10:\n        return n\n    return n % 10 + sum_digits(n // 10)   # last digit + digits of the rest\n",
            "hints": ["n % 10 is the last digit and n // 10 drops it.", "A single digit (n < 10) is its own digit sum."],
            "tests": [
                T("sum_digits(0)", "0"),
                T("sum_digits(7)", "7"),
                T("sum_digits(1234)", "10"),
                T("sum_digits(9999)", "36"),
                T("sum_digits(1000)", "1"),
            ],
        },
        {
            "id": "count_occurrences",
            "title": "count_occurrences",
            "level": "Core",
            "mustRecurse": "count_occurrences",
            "prompt": "Return how many times target appears in lst, using recursion.",
            "stub": "def count_occurrences(lst, target):\n    '''\n    count_occurrences([1, 2, 1, 1], 1) returns 3\n    '''\n    pass\n",
            "solution": "def count_occurrences(lst, target):\n    if lst == []:\n        return 0\n    if lst[0] == target:\n        return 1 + count_occurrences(lst[1:], target)\n    return count_occurrences(lst[1:], target)\n",
            "hints": ["Same shape as sum_list, but add 1 only when lst[0] == target.", "Pass target along unchanged in the recursive call."],
            "tests": [
                T("count_occurrences([1, 2, 1, 1], 1)", "3"),
                T("count_occurrences([], 5)", "0"),
                T('count_occurrences(["a"], "b")', "0"),
                T('count_occurrences(["x", "x"], "x")', "2"),
            ],
        },
        {
            "id": "nested_sum",
            "title": "nested_sum",
            "level": "Stretch",
            "mustRecurse": "nested_sum",
            "prompt": "lst contains numbers and lists, which can themselves contain numbers and lists to any depth. Return the total of every number.",
            "stub": "def nested_sum(lst):\n    '''\n    nested_sum([1, [2, 3], [4, [5]]]) returns 15\n    '''\n    pass\n",
            "solution": "def nested_sum(lst):\n    if lst == []:\n        return 0\n    first = lst[0]\n    if isinstance(first, list):\n        return nested_sum(first) + nested_sum(lst[1:])\n    return first + nested_sum(lst[1:])\n",
            "hints": ["isinstance(first, list) tells you whether the first item needs its own recursive call.", "No loops: handle lst[0], then recurse on lst[1:]."],
            "tests": [
                T("nested_sum([1, [2, 3], [4, [5]]])", "15"),
                T("nested_sum([])", "0"),
                T("nested_sum([[[]]])", "0"),
                T("nested_sum([1, 2])", "3"),
                T("nested_sum([[1], [[2]], [[[3]]]])", "6"),
            ],
        },
    ],
}

# ---------------------------------------------------------------- classes
CLASSES = {
    "id": "classes",
    "title": "Classes and objects",
    "nav": "Classes",
    "exam": "One exam question",
    "summary": "Complete one class from a starting template: __init__ sets the attributes, and methods work with them. Inheritance, polymorphism and encapsulation are outside the stated exam scope.",
    "notes": r"""
## Blueprint and instances
```
class Rectangle:
    def __init__(self, width, height):   # runs when you create one
        self.width = width                # attributes live on self
        self.height = height

    def area(self):                       # a method: self is the object
        return self.width * self.height

r = Rectangle(3, 4)      # Python calls __init__(r, 3, 4)
r.area()                 # 12   Python passes r as self
r.width                  # 3
```

- `self` is the object the method was called on. Every method lists it first.
- `self.width` is stored on the object and lasts. A plain `width` inside a method is a local variable and disappears when the method ends.
- Each object has its own attributes: two Rectangles don't share widths.

## Methods that change state
```
class Counter:
    def __init__(self):
        self.count = 0          # start state

    def click(self):
        self.count += 1         # change the object's attribute
        return self.count
```

## A readable object with __str__ (Week 10a)
Printing an object normally shows something like `<__main__.Car object at 0x...>`. Define `__str__` to control what `print(obj)` and `str(obj)` show. It must **return** a string.

```
class Car:
    def __init__(self, make, model, year):
        self.make = make
        self.model = model
        self.year = year
        self.is_engine_on = False      # set here, not passed in

    def start_engine(self):
        self.is_engine_on = True

    def __str__(self):
        return f"Car: {self.year} {self.make} {self.model}"

my_car = Car("Toyota", "Corolla", 2020)
print(my_car)            # Car: 2020 Toyota Corolla
```

`my_car.start_engine()` is the same call as `Car.start_engine(my_car)`. That's where `self` comes from.

## Attributes that are lists or dicts
Create them inside `__init__` so each object gets its own.

```
class Playlist:
    def __init__(self, name):
        self.name = name
        self.songs = []                 # new list for every playlist

    def add(self, song):
        self.songs.append(song)

    def total_songs(self):
        return len(self.songs)
```

## Methods that refuse bad input
Classes and exceptions combine naturally: the method raises, and the caller decides what to do.

```
    def add(self, song):
        if song == "":
            raise ValueError("song title required")
        self.songs.append(song)
```

!! Leaving `self` out of the parameter list gives `TypeError: takes 0 positional arguments but 1 was given`.

!! `r.area` without parentheses is the method itself, not its result. Call it with `r.area()`.

!! `__init__` sets attributes up and must not return a value. Tests check attributes such as `r.width` directly, so use the attribute names the template gives you.
""",
    "quizzes": [
        {
            "code": "class Counter:\n    def __init__(self):\n        self.count = 0\n    def click(self):\n        self.count += 1\n        return self.count\n\na = Counter()\nb = Counter()\na.click()\na.click()\nb.click()\nprint(a.count, b.count)",
            "options": ["3 3", "2 1", "1 1", "2 2"],
            "answer": 1,
            "why": "Each object has its own count attribute: a was clicked twice and b once.",
        },
        {
            "code": 'class Dog:\n    def __init__(self, name):\n        name = name\n\nd = Dog("Rex")\nprint(d.name)',
            "options": ["Rex", "None", "AttributeError", "name"],
            "answer": 2,
            "why": "`name = name` only reassigns the local parameter, so nothing is stored on the object. It should be self.name = name.",
        },
        {
            "code": "class Rectangle:\n    def __init__(self, w, h):\n        self.w = w\n        self.h = h\n    def area(self):\n        return self.w * self.h\n\nr = Rectangle(2, 5)\nprint(r.area)",
            "options": ["10", "<bound method Rectangle.area of ...>", "None", "TypeError"],
            "answer": 1,
            "why": "Without parentheses you get the method object itself. Write r.area() to call it.",
        },
        {
            "code": 'class Pet:\n    def __init__(self, name):\n        self.name = name\n    def __str__(self):\n        print("Pet:", self.name)\n\nprint(Pet("Rex"))',
            "options": ["Pet: Rex", "Pet: Rex then None", "Pet: Rex then TypeError", "<__main__.Pet object>"],
            "answer": 2,
            "why": "__str__ prints and then returns None. print() needs a string back, so it raises TypeError: __str__ returned non-string.",
        },
    ],
    "exercises": [
        {
            "id": "rectangle",
            "title": "Rectangle",
            "level": "Core",
            "prompt": "Complete the class. Store width and height as attributes. area() and perimeter() return numbers, and is_square() returns True or False.",
            "stub": "class Rectangle:\n    def __init__(self, width, height):\n        pass\n\n    def area(self):\n        pass\n\n    def perimeter(self):\n        pass\n\n    def is_square(self):\n        pass\n",
            "solution": "class Rectangle:\n    def __init__(self, width, height):\n        self.width = width\n        self.height = height\n\n    def area(self):\n        return self.width * self.height\n\n    def perimeter(self):\n        return 2 * (self.width + self.height)\n\n    def is_square(self):\n        return self.width == self.height\n",
            "hints": ["In __init__: self.width = width, and the same for height.", "is_square can return the comparison itself: return self.width == self.height."],
            "tests": [
                T("r.width", "3", setup="r = Rectangle(3, 4)"),
                T("r.area()", "12", setup="r = Rectangle(3, 4)"),
                T("r.perimeter()", "14", setup="r = Rectangle(3, 4)"),
                T("r.is_square()", "False", setup="r = Rectangle(3, 4)"),
                T("Rectangle(5, 5).is_square()", "True"),
            ],
        },
        {
            "id": "bank_account",
            "title": "BankAccount",
            "level": "Core",
            "prompt": "Store owner and balance (default 0). deposit(amount) raises ValueError if amount <= 0. withdraw(amount) raises ValueError if amount is more than the balance. get_balance() returns the balance.",
            "stub": "class BankAccount:\n    def __init__(self, owner, balance=0):\n        pass\n\n    def deposit(self, amount):\n        pass\n\n    def withdraw(self, amount):\n        pass\n\n    def get_balance(self):\n        pass\n",
            "solution": "class BankAccount:\n    def __init__(self, owner, balance=0):\n        self.owner = owner\n        self.balance = balance\n\n    def deposit(self, amount):\n        if amount <= 0:\n            raise ValueError(\"deposit must be positive\")\n        self.balance += amount\n\n    def withdraw(self, amount):\n        if amount > self.balance:\n            raise ValueError(\"insufficient funds\")\n        self.balance -= amount\n\n    def get_balance(self):\n        return self.balance\n",
            "hints": ["The default value balance=0 already handles BankAccount(\"Ana\").", "Check first, raise if bad, and only then change self.balance."],
            "tests": [
                T("a.get_balance()", "0", setup='a = BankAccount("Ana")'),
                T("a.owner", '"Ana"', setup='a = BankAccount("Ana")'),
                T("a.get_balance()", "150", setup='a = BankAccount("Ana", 100)\na.deposit(50)'),
                T("a.get_balance()", "70", setup='a = BankAccount("Ana", 100)\na.withdraw(30)'),
                T("a.withdraw(500)", raises="ValueError", setup='a = BankAccount("Ana", 100)'),
                T("a.deposit(-5)", raises="ValueError", setup='a = BankAccount("Ana", 100)'),
            ],
        },
        {
            "id": "gradebook",
            "title": "Gradebook (class + dictionary)",
            "level": "Stretch",
            "prompt": "self.grades maps each student name to a list of grades. add_grade(name, grade) appends a grade. average(name) returns that student's mean grade and raises KeyError for an unknown student. top_student() returns the name with the highest average (on a tie, the student added first).",
            "stub": "class Gradebook:\n    def __init__(self):\n        pass\n\n    def add_grade(self, name, grade):\n        pass\n\n    def average(self, name):\n        pass\n\n    def top_student(self):\n        pass\n",
            "solution": "class Gradebook:\n    def __init__(self):\n        self.grades = {}\n\n    def add_grade(self, name, grade):\n        if name not in self.grades:\n            self.grades[name] = []\n        self.grades[name].append(grade)\n\n    def average(self, name):\n        if name not in self.grades:\n            raise KeyError(name)\n        marks = self.grades[name]\n        return sum(marks) / len(marks)\n\n    def top_student(self):\n        best = None\n        for name in self.grades:\n            if best is None or self.average(name) > self.average(best):\n                best = name\n        return best\n",
            "hints": ["add_grade uses the grouping pattern from Dictionaries.", "Methods can call other methods: self.average(name)."],
            "tests": [
                T("g.grades", '{"ana": [80, 90], "bo": [70]}', setup='g = Gradebook()\ng.add_grade("ana", 80)\ng.add_grade("ana", 90)\ng.add_grade("bo", 70)'),
                T('g.average("ana")', "85.0", setup='g = Gradebook()\ng.add_grade("ana", 80)\ng.add_grade("ana", 90)'),
                T("g.top_student()", '"ana"', setup='g = Gradebook()\ng.add_grade("ana", 80)\ng.add_grade("ana", 90)\ng.add_grade("bo", 70)'),
                T("g.top_student()", '"cy"', setup='g = Gradebook()\ng.add_grade("cy", 75)\ng.add_grade("di", 75)'),
                T('g.average("zed")', raises="KeyError", setup="g = Gradebook()"),
            ],
        },
    ],
}

# ---------------------------------------------------------------- big O
BIGO = {
    "id": "bigo",
    "title": "Big O and efficiency",
    "nav": "Big O",
    "exam": "Latest lecture",
    "summary": "How the work a program does grows as its input grows. A student reported this as the most recent lecture. It isn't one of the six named exam question areas, so focus on reading and comparing code.",
    "notes": r"""
## The idea
Big O counts how the number of steps **grows** as the input size `n` grows. It ignores the machine, the constant factors and the small terms, and keeps the part that dominates for large `n`.

| Steps counted | Big O | Why |
| `3n + 5` | O(n) | drop constants and smaller terms |
| `n² + 100n` | O(n²) | n² dominates for large n |
| `500` | O(1) | doesn't depend on n |
| `2n` (two separate loops) | O(n) | sequential blocks add, then simplify |

## Reading code for Big O
```
x = nums[0]                      # O(1): one step whatever the size

for x in nums:                   # O(n): once per item
    total += x

for i in range(n):               # O(n²): n passes of an n-step loop
    for j in range(n):
        pairs += 1

while n > 1:                     # O(log n): halves every pass
    n = n // 2
```

## Hidden loops
Some single lines loop over the whole list internally. Put one inside a loop and you get O(n²).

| Operation | Cost |
| `lst[i]`, `lst.append(x)`, `len(lst)` | O(1) |
| `x in lst`, `lst.count(x)`, `lst.index(x)`, `max(lst)`, `sum(lst)` | O(n) |
| `lst[1:]` (slicing copies) | O(n) |
| `x in some_set`, `d[key]`, `key in d` | O(1) on average |
| `sorted(lst)`, `lst.sort()` | O(n log n) |

```
def has_duplicates_slow(nums):          # O(n²)
    for i in range(len(nums)):
        if nums[i] in nums[i + 1:]:     # hidden loop + a copy
            return True
    return False

def has_duplicates_fast(nums):          # O(n)
    seen = set()
    for x in nums:
        if x in seen:                   # O(1) lookup
            return True
        seen.add(x)
    return False
```

## You already saw this in Week 7
The Week 7 timing demo ran 1,000 searches on collections of 1,000,000 items. The list took about **10 seconds** in total; the dictionary took about **0.00004 seconds**. `x in a_list` checks items one by one (O(n)), while `x in a_dict` or `x in a_set` jumps straight to the answer with a hash (O(1) on average). Indexing `lst[i]` was fast at any size, because it doesn't search.

## Linear search vs binary search
Linear search checks items one by one: O(n). If the list is **sorted**, binary search halves the range each step: O(log n). A million items take at most about 20 checks.

```
def binary_search(nums, target):
    low, high = 0, len(nums) - 1
    while low <= high:
        mid = (low + high) // 2
        if nums[mid] == target:
            return mid
        elif nums[mid] < target:
            low = mid + 1        # discard the left half
        else:
            high = mid - 1       # discard the right half
    return -1
```

## Recursion has a cost too
Recursive `fib(n)` makes two calls per call, so the work roughly doubles with each step of `n`: O(2ⁿ). The loop version from Week 8 is O(n). `sum_list(nums[1:])` is O(n²) overall, because every call copies the rest of the list.

TIP: Big O normally means the **worst case**. Linear search can get lucky and find the item first, but its Big O is still O(n).
""",
    "quizzes": [
        {
            "code": "def total(nums):\n    s = 0\n    for x in nums:\n        s += x\n    return s",
            "options": ["O(1)", "O(log n)", "O(n)", "O(n²)"],
            "answer": 2,
            "why": "One pass over the list, constant work per item.",
        },
        {
            "code": "for i in range(n):\n    for j in range(n):\n        print(i, j)",
            "options": ["O(n)", "O(2n)", "O(n²)", "O(n log n)"],
            "answer": 2,
            "why": "The inner loop runs n times for each of the n outer passes, so n × n.",
        },
        {
            "code": "i = n\nwhile i > 1:\n    i = i // 2",
            "options": ["O(1)", "O(log n)", "O(n)", "O(n/2)"],
            "answer": 1,
            "why": "Halving each time takes about log₂(n) passes to reach 1.",
        },
        {
            "code": "def has_dup(nums):\n    for i in range(len(nums)):\n        if nums[i] in nums[i + 1:]:\n            return True\n    return False",
            "options": ["O(n)", "O(n²)", "O(log n)", "O(1)"],
            "answer": 1,
            "why": "`in` on a list and the slice are both O(n), and they run inside an O(n) loop. The hidden loop makes it O(n²).",
        },
        {
            "code": "for x in nums:\n    print(x)\nfor y in nums:\n    print(y)",
            "options": ["O(n²)", "O(2n), which simplifies to O(n)", "O(log n)", "O(1)"],
            "answer": 1,
            "why": "The two loops run one after the other, not nested, so their steps add: n + n = 2n, which is O(n).",
        },
        {
            "code": "for i in range(n):\n    for j in range(5):\n        print(i * j)",
            "options": ["O(n²)", "O(5)", "O(n)", "O(n log n)"],
            "answer": 2,
            "why": "The inner loop is a fixed 5 steps, so the total is 5n, which is O(n). A nested loop is only O(n²) when both loops depend on n.",
        },
    ],
    "exercises": [
        {
            "id": "has_duplicates",
            "title": "has_duplicates in O(n)",
            "level": "Core",
            "prompt": "Return True if any value appears more than once. Aim for O(n): one pass, with a set or dict to remember what you've seen.",
            "stub": "def has_duplicates(nums):\n    '''\n    has_duplicates([1, 2, 3, 1]) returns True\n    has_duplicates([1, 2, 3]) returns False\n    '''\n    pass\n",
            "solution": "def has_duplicates(nums):\n    seen = set()\n    for x in nums:\n        if x in seen:          # O(1) average lookup\n            return True\n        seen.add(x)\n    return False\n",
            "hints": ["Keep a set called seen. `x in seen` is O(1), while `x in a_list` is O(n)."],
            "tests": [
                T("has_duplicates([1, 2, 3, 1])", "True"),
                T("has_duplicates([1, 2, 3])", "False"),
                T("has_duplicates([])", "False"),
                T('has_duplicates(["a", "b", "a"])', "True"),
                T("has_duplicates(list(range(5000)) + [4999])", "True"),
            ],
        },
        {
            "id": "binary_search",
            "title": "binary_search",
            "level": "Stretch",
            "prompt": "nums is sorted in increasing order. Return the index of target, or -1 if it's missing. Halve the search range each step so it runs in O(log n).",
            "stub": "def binary_search(nums, target):\n    '''\n    binary_search([1, 3, 5, 7, 9], 7) returns 3\n    binary_search([1, 3, 5], 4) returns -1\n    '''\n    pass\n",
            "solution": "def binary_search(nums, target):\n    low, high = 0, len(nums) - 1\n    while low <= high:\n        mid = (low + high) // 2\n        if nums[mid] == target:\n            return mid\n        elif nums[mid] < target:\n            low = mid + 1\n        else:\n            high = mid - 1\n    return -1\n",
            "hints": ["Track low and high indices, and loop while low <= high.", "Compare nums[mid] with target to decide which half to throw away."],
            "tests": [
                T("binary_search([1, 3, 5, 7, 9], 7)", "3"),
                T("binary_search([1, 3, 5], 4)", "-1"),
                T("binary_search([], 1)", "-1"),
                T("binary_search([2], 2)", "0"),
                T("binary_search(list(range(0, 2000, 2)), 1998)", "999"),
            ],
        },
    ],
}

# ---------------------------------------------------------------- mock exam
MOCK = [
    {
        "id": "mock_count_in_range",
        "title": "Q1 · Iteration: count_in_range",
        "area": "Iteration with conditions",
        "prompt": "Return how many numbers are between low and high, inclusive.",
        "stub": "def count_in_range(numbers, low, high):\n    '''\n    count_in_range([1, 5, 10, 15], 5, 10) returns 2\n    '''\n    pass\n",
        "solution": "def count_in_range(numbers, low, high):\n    count = 0\n    for n in numbers:\n        if low <= n <= high:\n            count += 1\n    return count\n",
        "hints": ["Python allows chained comparisons: low <= n <= high."],
        "tests": [
            T("count_in_range([1, 5, 10, 15], 5, 10)", "2"),
            T("count_in_range([], 0, 1)", "0"),
            T("count_in_range([3, 3, 3], 3, 3)", "3"),
            T("count_in_range([-5, 0, 5], -1, 1)", "1"),
        ],
    },
    {
        "id": "mock_find_position",
        "title": "Q2 · 2D lists: find_position",
        "area": "Two-dimensional lists",
        "prompt": "Search the grid row by row and return a tuple (row, col) for the first cell equal to target, or None if it isn't there.",
        "stub": "def find_position(grid, target):\n    '''\n    find_position([[1, 2], [3, 4]], 3) returns (1, 0)\n    find_position([[1, 2], [3, 4]], 9) returns None\n    '''\n    pass\n",
        "solution": "def find_position(grid, target):\n    for r in range(len(grid)):\n        for c in range(len(grid[r])):\n            if grid[r][c] == target:\n                return (r, c)\n    return None\n",
        "hints": ["You need positions, so loop by index.", "return None only after both loops finish."],
        "tests": [
            T("find_position([[1, 2], [3, 4]], 3)", "(1, 0)"),
            T("find_position([[1, 2], [3, 4]], 9)", "None"),
            T("find_position([[7, 7], [7]], 7)", "(0, 0)"),
            T("find_position([[], [5]], 5)", "(1, 0)"),
        ],
    },
    {
        "id": "mock_tally_votes",
        "title": "Q3 · Dictionaries: tally_votes",
        "area": "Dictionaries",
        "prompt": "votes is a non-empty list of candidate names. Return the name with the most votes. If there's a tie, return the name that comes first alphabetically.",
        "stub": "def tally_votes(votes):\n    '''\n    tally_votes([\"bo\", \"ana\", \"bo\"]) returns \"bo\"\n    tally_votes([\"zed\", \"amy\"]) returns \"amy\"   (tie)\n    '''\n    pass\n",
        "solution": "def tally_votes(votes):\n    counts = {}\n    for name in votes:\n        counts[name] = counts.get(name, 0) + 1\n    best = None\n    for name in counts:\n        if best is None or counts[name] > counts[best] or \\\n                (counts[name] == counts[best] and name < best):\n            best = name\n    return best\n",
        "hints": ["Count first, then choose.", "On equal counts, compare the names themselves: \"amy\" < \"zed\" is True."],
        "tests": [
            T('tally_votes(["bo", "ana", "bo"])', '"bo"'),
            T('tally_votes(["zed", "amy"])', '"amy"'),
            T('tally_votes(["cy"])', '"cy"'),
            T('tally_votes(["b", "a", "b", "a", "c"])', '"a"'),
        ],
    },
    {
        "id": "mock_password",
        "title": "Q4 · Exceptions: check_password / is_valid",
        "area": "Exceptions",
        "prompt": "check_password(pw) raises ValueError if pw is shorter than 8 characters or has no digit, and otherwise returns True. is_valid(pw) calls check_password and returns True or False, catching the ValueError.",
        "stub": "def check_password(pw):\n    '''\n    check_password(\"abcdefg1\") returns True\n    check_password(\"short1\") raises ValueError\n    check_password(\"abcdefgh\") raises ValueError   (no digit)\n    '''\n    pass\n\n\ndef is_valid(pw):\n    '''\n    is_valid(\"abc\") returns False\n    is_valid(\"password123\") returns True\n    '''\n    pass\n",
        "solution": "def check_password(pw):\n    if len(pw) < 8:\n        raise ValueError(\"too short\")\n    has_digit = False\n    for ch in pw:\n        if ch.isdigit():\n            has_digit = True\n    if not has_digit:\n        raise ValueError(\"needs a digit\")\n    return True\n\n\ndef is_valid(pw):\n    try:\n        return check_password(pw)\n    except ValueError:\n        return False\n",
        "hints": ["Use a flag variable to track whether you've seen a digit.", "is_valid should not repeat the checks. Call check_password inside try."],
        "tests": [
            T('check_password("abcdefg1")', "True"),
            T('check_password("short1")', raises="ValueError"),
            T('check_password("abcdefgh")', raises="ValueError"),
            T('is_valid("abc")', "False"),
            T('is_valid("password123")', "True"),
        ],
    },
    {
        "id": "mock_is_sorted",
        "title": "Q5 · Recursion: is_sorted",
        "area": "Recursion",
        "mustRecurse": "is_sorted",
        "prompt": "Return True if lst is in non-decreasing order. You must use recursion. Lists of length 0 or 1 count as sorted.",
        "stub": "def is_sorted(lst):\n    '''\n    is_sorted([1, 2, 2, 5]) returns True\n    is_sorted([3, 1]) returns False\n    '''\n    pass\n",
        "solution": "def is_sorted(lst):\n    if len(lst) <= 1:\n        return True\n    if lst[0] > lst[1]:\n        return False\n    return is_sorted(lst[1:])\n",
        "hints": ["Compare the first two items, then recurse on lst[1:]."],
        "tests": [
            T("is_sorted([])", "True"),
            T("is_sorted([1])", "True"),
            T("is_sorted([1, 2, 2, 5])", "True"),
            T("is_sorted([3, 1])", "False"),
            T("is_sorted([1, 3, 2, 4])", "False"),
        ],
    },
    {
        "id": "mock_inventory",
        "title": "Q6 · Classes: Inventory",
        "area": "Classes and objects",
        "prompt": "self.items is a dictionary of name to quantity. add(name, qty) increases a quantity. remove(name, qty) decreases it, raising ValueError if there aren't enough (including when the item is missing). count(name) returns the quantity, or 0 for an unknown item.",
        "stub": "class Inventory:\n    def __init__(self):\n        pass\n\n    def add(self, name, qty):\n        pass\n\n    def remove(self, name, qty):\n        pass\n\n    def count(self, name):\n        pass\n",
        "solution": "class Inventory:\n    def __init__(self):\n        self.items = {}\n\n    def add(self, name, qty):\n        self.items[name] = self.items.get(name, 0) + qty\n\n    def remove(self, name, qty):\n        if self.count(name) < qty:\n            raise ValueError(\"not enough \" + name)\n        self.items[name] -= qty\n\n    def count(self, name):\n        return self.items.get(name, 0)\n",
        "hints": ["get(name, 0) handles items that don't exist yet.", "remove can reuse self.count(name) for its check."],
        "tests": [
            T('inv.count("apple")', "5", setup='inv = Inventory()\ninv.add("apple", 3)\ninv.add("apple", 2)'),
            T('inv.count("pear")', "0", setup="inv = Inventory()"),
            T('inv.remove("pear", 1)', raises="ValueError", setup="inv = Inventory()"),
            T('inv.count("apple")', "0", setup='inv = Inventory()\ninv.add("apple", 5)\ninv.remove("apple", 5)'),
            T('inv.remove("apple", 6)', raises="ValueError", setup='inv = Inventory()\ninv.add("apple", 5)'),
        ],
    },
]

# ---------------------------------------------------------------- new exercises (from the lecture notes)
NEW_EXERCISES = {
    "loops": [
        {
            "id": "count_digits",
            "title": "count_digits (while loop)",
            "level": "Core",
            "prompt": "n is a non-negative integer. Return how many digits it has, using a while loop. Make sure the loop changes n every time, or it never ends and the tab will freeze.",
            "stub": "def count_digits(n):\n    '''\n    count_digits(123) returns 3\n    count_digits(0) returns 1\n    '''\n    pass\n",
            "solution": "def count_digits(n):\n    if n == 0:\n        return 1               # 0 still has one digit\n    count = 0\n    while n > 0:\n        n = n // 10            # drop the last digit: this makes progress\n        count += 1\n    return count\n",
            "hints": ["n // 10 drops the last digit. Count how many times you can do that before n reaches 0.", "0 is a special case: the loop never runs, but 0 has one digit."],
            "tests": [
                T("count_digits(123)", "3"),
                T("count_digits(7)", "1"),
                T("count_digits(0)", "1"),
                T("count_digits(1000)", "4"),
            ],
            "hidden": [
                T("count_digits(10)", "2", label="a power of ten"),
                T("count_digits(999999)", "6", label="a long number"),
                T("count_digits(1010)", "4", label="zeros in the middle"),
            ],
        },
    ],
    "grids": [
        {
            "id": "create_grid",
            "title": "create_grid",
            "level": "Core",
            "prompt": "Return a new grid with the given number of rows and columns, every cell set to fill. Each row must be its own list.",
            "stub": "def create_grid(rows, cols, fill):\n    '''\n    create_grid(2, 3, 0) returns [[0, 0, 0], [0, 0, 0]]\n    '''\n    pass\n",
            "solution": "def create_grid(rows, cols, fill):\n    grid = []\n    for r in range(rows):\n        grid.append([fill] * cols)   # a brand-new row each time\n    return grid\n",
            "hints": ["Build the rows in a loop so each one is a separate list.", "[[fill] * cols] * rows looks right but repeats one row object. A hidden test checks for that."],
            "tests": [
                T("create_grid(2, 3, 0)", "[[0, 0, 0], [0, 0, 0]]"),
                T('create_grid(1, 1, "x")', '[["x"]]'),
                T("create_grid(0, 5, 1)", "[]"),
            ],
            "hidden": [
                T("g[1][0]", "0", setup="g = create_grid(2, 2, 0)\ng[0][0] = 9", label="rows are independent"),
                T("create_grid(3, 0, 1)", "[[], [], []]", label="zero columns"),
                T("create_grid(2, 1, None)", "[[None], [None]]", label="a fill value that is not a number"),
            ],
        },
        {
            "id": "flatten",
            "title": "flatten",
            "level": "Core",
            "prompt": "Return one list containing every item of the grid, row by row (one level of nesting only).",
            "stub": "def flatten(grid):\n    '''\n    flatten([[1, 2], [3]]) returns [1, 2, 3]\n    '''\n    pass\n",
            "solution": "def flatten(grid):\n    result = []\n    for row in grid:\n        for item in row:\n            result.append(item)\n    return result\n",
            "hints": ["Nested loops: the outer one picks a row, the inner one appends that row's items."],
            "tests": [
                T("flatten([[1, 2], [3]])", "[1, 2, 3]"),
                T("flatten([])", "[]"),
                T("flatten([[], [4]])", "[4]"),
            ],
            "hidden": [
                T('flatten([["a"], ["b", "c"]])', '["a", "b", "c"]', label="strings keep their order"),
                T("flatten([[1, [2]]])", "[1, [2]]", label="only one level is removed"),
                T("flatten([[0]])", "[0]", label="single zero"),
            ],
        },
    ],
    "dicts": [
        {
            "id": "word_count",
            "title": "word_count (from the Week 7 slides)",
            "level": "Core",
            "prompt": "Return a dictionary counting each word in text. Split on whitespace, make each word lowercase, and strip the punctuation characters . , ? ! from both ends.",
            "stub": "def word_count(text):\n    '''\n    word_count(\"This is a test. This is\") returns\n        {\"this\": 2, \"is\": 2, \"a\": 1, \"test\": 1}\n    '''\n    pass\n",
            "solution": "def word_count(text):\n    counts = {}\n    for word in text.split():\n        word = word.lower().strip(\".,?!\")\n        counts[word] = counts.get(word, 0) + 1\n    return counts\n",
            "hints": ["text.split() with no argument splits on any run of spaces.", "word.lower().strip(\".,?!\") cleans one word."],
            "tests": [
                T('word_count("This is a test. This is")', '{"this": 2, "is": 2, "a": 1, "test": 1}'),
                T('word_count("")', "{}"),
                T('word_count("Hi hi HI!")', '{"hi": 3}'),
            ],
            "hidden": [
                T('word_count("Wait... what?!")', '{"wait": 1, "what": 1}', label="several punctuation marks"),
                T('word_count("a  b")', '{"a": 1, "b": 1}', label="double spaces"),
                T('word_count("end.")', '{"end": 1}', label="single word"),
            ],
        },
        {
            "id": "names_by_major",
            "title": "names_by_major (list of dictionaries)",
            "level": "Stretch",
            "prompt": "students is a list of dictionaries, each with at least \"name\" and \"major\" keys. Return a dictionary mapping each major to the list of names in that major, in their original order.",
            "stub": "def names_by_major(students):\n    '''\n    names_by_major([{\"name\": \"Alice\", \"major\": \"CS\"},\n                    {\"name\": \"Bob\", \"major\": \"Math\"},\n                    {\"name\": \"Cy\", \"major\": \"CS\"}])\n        returns {\"CS\": [\"Alice\", \"Cy\"], \"Math\": [\"Bob\"]}\n    '''\n    pass\n",
            "solution": "def names_by_major(students):\n    groups = {}\n    for student in students:\n        major = student[\"major\"]\n        if major not in groups:\n            groups[major] = []\n        groups[major].append(student[\"name\"])\n    return groups\n",
            "hints": ["Each student is a dictionary: student[\"major\"] and student[\"name\"].", "Then it's the grouping pattern."],
            "tests": [
                T('names_by_major([{"name": "Alice", "major": "CS"}, {"name": "Bob", "major": "Math"}, {"name": "Cy", "major": "CS"}])', '{"CS": ["Alice", "Cy"], "Math": ["Bob"]}'),
                T("names_by_major([])", "{}"),
            ],
            "hidden": [
                T('names_by_major([{"name": "D", "major": "Phys", "age": 20}])', '{"Phys": ["D"]}', label="records with extra keys"),
                T('names_by_major([{"name": "Al", "major": "CS"}, {"name": "Al", "major": "CS"}])', '{"CS": ["Al", "Al"]}', label="same name twice"),
            ],
        },
    ],
    "recursion": [
        {
            "id": "factorial",
            "title": "factorial (Week 8 lecture)",
            "level": "Core",
            "mustRecurse": "factorial",
            "prompt": "n is a non-negative integer. Return n! using recursion. Remember 0! is 1.",
            "stub": "def factorial(n):\n    '''\n    factorial(4) returns 24\n    factorial(0) returns 1\n    '''\n    pass\n",
            "solution": "def factorial(n):\n    if n == 0:\n        return 1\n    return n * factorial(n - 1)\n",
            "hints": ["The lecture's base case was n == 1, which never stops for 0. Use n == 0.", "n! = n × (n − 1)!"],
            "tests": [
                T("factorial(0)", "1"),
                T("factorial(1)", "1"),
                T("factorial(4)", "24"),
                T("factorial(5)", "120"),
            ],
            "hidden": [
                T("factorial(10)", "3628800", label="larger n"),
                T("factorial(6)", "720", label="n beyond the examples"),
                T("factorial(12)", "479001600", label="a very large result"),
            ],
        },
        {
            "id": "is_palindrome",
            "title": "is_palindrome (Week 8 lecture)",
            "level": "Core",
            "mustRecurse": "is_palindrome",
            "prompt": "Return True if s reads the same forwards and backwards, comparing characters exactly (case and spaces count). Use recursion.",
            "stub": "def is_palindrome(s):\n    '''\n    is_palindrome(\"radar\") returns True\n    is_palindrome(\"radio\") returns False\n    '''\n    pass\n",
            "solution": "def is_palindrome(s):\n    if len(s) <= 1:\n        return True\n    if s[0] != s[-1]:\n        return False\n    return is_palindrome(s[1:-1])\n",
            "hints": ["Strings of length 0 or 1 are palindromes.", "Compare s[0] with s[-1], then recurse on s[1:-1]."],
            "tests": [
                T('is_palindrome("radar")', "True"),
                T('is_palindrome("abba")', "True"),
                T('is_palindrome("radio")', "False"),
                T('is_palindrome("")', "True"),
            ],
            "hidden": [
                T('is_palindrome("Radar")', "False", label="capital letters count"),
                T('is_palindrome("ab")', "False", label="two different characters"),
                T('is_palindrome("a")', "True", label="one character"),
                T('is_palindrome("ab ba")', "True", label="a space in the middle"),
            ],
        },
    ],
    "classes": [
        {
            "id": "car",
            "title": "Car (Week 10 lecture style)",
            "level": "Core",
            "prompt": "Store make, model and year, and set is_engine_on to False. start_engine() and stop_engine() change is_engine_on. __str__ returns \"Car: <year> <make> <model>\".",
            "stub": "class Car:\n    def __init__(self, make, model, year):\n        pass\n\n    def start_engine(self):\n        pass\n\n    def stop_engine(self):\n        pass\n\n    def __str__(self):\n        pass\n",
            "solution": "class Car:\n    def __init__(self, make, model, year):\n        self.make = make\n        self.model = model\n        self.year = year\n        self.is_engine_on = False       # not a parameter: every car starts off\n\n    def start_engine(self):\n        self.is_engine_on = True\n\n    def stop_engine(self):\n        self.is_engine_on = False\n\n    def __str__(self):\n        return f\"Car: {self.year} {self.make} {self.model}\"\n",
            "hints": ["is_engine_on isn't a parameter. Set it to False in __init__.", "__str__ must return a string. Printing inside it doesn't count."],
            "tests": [
                T("c.make", '"Toyota"', setup='c = Car("Toyota", "Corolla", 2020)'),
                T("c.is_engine_on", "False", setup='c = Car("Toyota", "Corolla", 2020)'),
                T("c.is_engine_on", "True", setup='c = Car("Toyota", "Corolla", 2020)\nc.start_engine()'),
                T("str(c)", '"Car: 2020 Toyota Corolla"', setup='c = Car("Toyota", "Corolla", 2020)'),
            ],
            "hidden": [
                T("c.is_engine_on", "False", setup='c = Car("Honda", "Civic", 2021)\nc.start_engine()\nc.stop_engine()', label="start then stop"),
                T("b.is_engine_on", "False", setup='a = Car("A", "1", 2000)\nb = Car("B", "2", 2001)\na.start_engine()', label="cars are independent"),
                T("str(Car(\"Honda\", \"Civic\", 2021))", '"Car: 2021 Honda Civic"', label="a different car"),
            ],
        },
    ],
}

# ---------------------------------------------------------------- hidden tests for the original exercises
HIDDEN = {
    "count_vowels": [
        T('count_vowels("AEIOU xyz")', "5", label="all capitals"),
        T('count_vowels("y")', "0", label="y is not a vowel"),
        T('count_vowels("a1e2!")', "2", label="digits and punctuation"),
    ],
    "sum_of_evens": [
        T("sum_of_evens([0])", "0", label="zero is even"),
        T("sum_of_evens([-3, -5])", "0", label="only negative odd numbers"),
        T("sum_of_evens([2, 2, 2])", "6", label="repeated values"),
    ],
    "long_words": [
        T('long_words(["abc"], 3)', "[]", label="length exactly n"),
        T('long_words(["xy", "abcd", "zz", "efgh"], 2)', '["abcd", "efgh"]', label="order preserved"),
        T('long_words(["hello"], 0)', '["hello"]', label="n is zero"),
    ],
    "first_negative_index": [
        T("first_negative_index([5, -1, -2])", "1", label="two negatives"),
        T("first_negative_index([0])", "-1", label="zero is not negative"),
        T("first_negative_index([1, 2, 3, -9])", "3", label="negative at the end"),
    ],
    "row_sums": [
        T("row_sums([[0, 0], [0]])", "[0, 0]", label="zeros and uneven rows"),
        T("row_sums([[-1, -2]])", "[-3]", label="negative values"),
        T("row_sums([[1.5, 1.5]])", "[3.0]", label="floats"),
    ],
    "count_value": [
        T("count_value([], 1)", "0", label="empty grid"),
        T("count_value([[1, 2], [3, 4]], 9)", "0", label="target missing"),
        T("count_value([[0, 0], [0, 0]], 0)", "4", label="every cell matches"),
    ],
    "replace_negatives": [
        T("g", "[[]]", setup="g = [[]]\nreplace_negatives(g)", label="empty row"),
        T("g", "[[0, 0]]", setup="g = [[0, -0.5]]\nreplace_negatives(g)", label="zero stays, negative float changes"),
        T("g", "[[0], [4], [0, 6]]", setup="g = [[-3], [4], [-5, 6]]\nreplace_negatives(g)", label="uneven rows"),
    ],
    "column_sums": [
        T("column_sums([[1], [2], [3]])", "[6]", label="single column"),
        T("column_sums([[-1, 1], [1, -1]])", "[0, 0]", label="values that cancel"),
        T("column_sums([[2, 4, 6]])", "[2, 4, 6]", label="single row"),
    ],
    "char_counts": [
        T('char_counts("Aa")', '{"A": 1, "a": 1}', label="upper and lower case are different"),
        T('char_counts("zzz")', '{"z": 3}', label="one repeated character"),
        T('char_counts("a!a")', '{"a": 2, "!": 1}', label="punctuation"),
    ],
    "most_frequent": [
        T('most_frequent(["q", "r", "s"])', '"q"', label="everything tied"),
        T('most_frequent(["a", "b", "b", "a", "a"])', '"a"', label="winner appears first"),
        T('most_frequent(["x", "y", "y"])', '"y"', label="winner appears later"),
    ],
    "group_by_length": [
        T('group_by_length(["", ""])', '{0: ["", ""]}', label="empty strings"),
        T('group_by_length(["abc", "de", "fgh", "i"])', '{3: ["abc", "fgh"], 2: ["de"], 1: ["i"]}', label="several lengths"),
        T('group_by_length(["same"])', '{4: ["same"]}', label="single word"),
    ],
    "total_by_customer": [
        T('total_by_customer([("a", 0)])', '{"a": 0}', label="zero amount"),
        T('total_by_customer([("a", 1.5), ("b", 2), ("a", -0.5)])', '{"a": 1.0, "b": 2}', label="a refund"),
        T('total_by_customer([("z", 5)])', '{"z": 5}', label="single order"),
    ],
    "safe_divide": [
        T("safe_divide(7, 0)", "None", label="another zero denominator"),
        T("safe_divide(0, 0)", "None", label="a different undefined division"),
        T("safe_divide(1, 4)", "0.25", label="fraction result"),
    ],
    "check_age": [
        T("check_age(-100)", raises="ValueError", label="far below zero"),
        T("check_age(1000)", raises="ValueError", label="far above 150"),
        T("check_age(75)", "75", label="middle value"),
    ],
    "parse_scores": [
        T('parse_scores(["007"])', "[7]", label="leading zeros"),
        T('parse_scores(["", "3"])', "[3]", label="empty string"),
        T('parse_scores(["1", "2", "3"])', "[1, 2, 3]", label="all valid"),
    ],
    "withdraw": [
        T("withdraw(10, 10.5)", raises="InsufficientFundsError", label="just over the balance"),
        T("withdraw(0.5, 0.25)", "0.25", label="float amounts"),
        T("withdraw(0, 1)", raises="InsufficientFundsError", label="empty balance"),
    ],
    "sum_list": [
        T("sum_list([0, 0, 0])", "0", label="all zeros"),
        T("sum_list([10, -20, 30])", "20", label="mixed signs"),
        T("sum_list([2.5, 2.5])", "5.0", label="floats"),
    ],
    "reverse_string": [
        T('reverse_string("ab")', '"ba"', label="two characters"),
        T('reverse_string("a b")', '"b a"', label="contains a space"),
        T('reverse_string("aa")', '"aa"', label="repeated character"),
    ],
    "sum_digits": [
        T("sum_digits(101)", "2", label="zeros inside the number"),
        T("sum_digits(99999999)", "72", label="a long number"),
        T("sum_digits(10)", "1", label="ends in zero"),
    ],
    "count_occurrences": [
        T("count_occurrences([1, 1, 1], 1)", "3", label="every item matches"),
        T("count_occurrences([[1], 1], 1)", "1", label="a nested list is not the target"),
        T("count_occurrences([None, 0], 0)", "1", label="values that look false"),
    ],
    "nested_sum": [
        T("nested_sum([[1, 2], 3])", "6", label="list first"),
        T("nested_sum([[[[10]]]])", "10", label="deep nesting"),
        T("nested_sum([-1, [-2]])", "-3", label="negative numbers"),
    ],
    "rectangle": [
        T("Rectangle(1, 1).area()", "1", label="unit square"),
        T("r.area()", "10.0", setup="r = Rectangle(2.5, 4)", label="float sides"),
        T("r.height", "3", setup="r = Rectangle(7, 3)", label="height attribute"),
        T("Rectangle(0, 0).is_square()", "True", label="zero-sized square"),
    ],
    "bank_account": [
        T("a.get_balance()", "0", setup='a = BankAccount("Bo", 10)\na.withdraw(10)', label="withdraw everything"),
        T("a.deposit(0)", raises="ValueError", setup='a = BankAccount("Bo")', label="deposit at the boundary"),
        T("a.get_balance()", "8", setup='a = BankAccount("Bo", 5)\na.deposit(1)\na.deposit(2)', label="two deposits"),
        T("b.get_balance()", "0", setup='a = BankAccount("A")\nb = BankAccount("B")\na.deposit(5)', label="accounts are independent"),
    ],
    "gradebook": [
        T("g2.grades", "{}", setup='g1 = Gradebook()\ng2 = Gradebook()\ng1.add_grade("x", 1)', label="separate gradebooks"),
        T('g.average("a")', "100.0", setup='g = Gradebook()\ng.add_grade("a", 100)', label="single grade"),
        T("g.top_student()", '"bo"', setup='g = Gradebook()\ng.add_grade("ana", 60)\ng.add_grade("bo", 90)\ng.add_grade("cy", 70)', label="top student added later"),
    ],
    "has_duplicates": [
        T("has_duplicates([1])", "False", label="single item"),
        T("has_duplicates([0, 0])", "True", label="two zeros"),
        T("has_duplicates([1, 2, 3, 4, 5, 1])", "True", label="duplicates far apart"),
    ],
    "binary_search": [
        T("binary_search([1, 3], 1)", "0", label="first item"),
        T("binary_search([1, 3], 3)", "1", label="last item"),
        T("binary_search([1, 3], 0)", "-1", label="smaller than everything"),
        T("binary_search([1, 3], 4)", "-1", label="bigger than everything"),
    ],
    "mock_count_in_range": [
        T("count_in_range([1, 2, 3], 5, 9)", "0", label="nothing in range"),
        T("count_in_range([5, 10], 5, 10)", "2", label="both ends included"),
        T("count_in_range([4.5], 4, 5)", "1", label="float value"),
    ],
    "mock_find_position": [
        T("find_position([], 1)", "None", label="empty grid"),
        T("find_position([[1, 2], [2, 1]], 1)", "(0, 0)", label="first of two matches"),
        T("find_position([[3, 4], [5, 6]], 6)", "(1, 1)", label="last cell"),
    ],
    "mock_tally_votes": [
        T('tally_votes(["b", "b", "a", "a", "c", "c"])', '"a"', label="three-way tie"),
        T('tally_votes(["x", "y", "y"])', '"y"', label="clear winner"),
        T('tally_votes(["dee", "cal", "dee", "cal"])', '"cal"', label="tie where the later name wins"),
    ],
    "mock_password": [
        T('check_password("12345678")', "True", label="digits only"),
        T('check_password("abcdefg")', raises="ValueError", label="seven characters"),
        T('is_valid("")', "False", label="shortest possible input"),
        T('is_valid("abcdefg1")', "True", label="exactly eight characters"),
    ],
    "mock_is_sorted": [
        T("is_sorted([5, 5, 5])", "True", label="all equal"),
        T("is_sorted([1, 2, 3, 0])", "False", label="drop at the end"),
        T("is_sorted([2, 1, 3])", "False", label="drop at the start"),
    ],
    "mock_inventory": [
        T('inv.remove("a", 1)', raises="ValueError", setup='inv = Inventory()\ninv.add("a", 1)\ninv.remove("a", 1)', label="remove after it runs out"),
        T('i2.count("a")', "0", setup='i1 = Inventory()\ni2 = Inventory()\ni1.add("a", 4)', label="separate inventories"),
        T('inv.count("b")', "3", setup='inv = Inventory()\ninv.add("a", 2)\ninv.add("b", 3)', label="two different items"),
    ],
}

# ---------------------------------------------------------------- exam-level exercises
# Modelled on the professor's 18 practice questions (Downloads/practice_questions):
# a short scenario, every edge rule in the docstring, None for "not found",
# new list/dict returned with the input left unchanged, exact True/False/None.
# They are original questions, not copies of the professor's.
EX = "Exam level"

EXAM_LEVEL = {
    "loops": [
        {
            "id": "longest_streak",
            "title": "longest_streak",
            "level": EX,
            "prompt": "A step counter records one number per day. Return the length of the longest run of consecutive days that reach the goal.",
            "stub": "def longest_streak(values, goal):\n    '''Return the length of the longest run of consecutive values >= goal.\n\n    values is a list of integers in day order. A value equal to goal\n    counts. An empty list, or one where no value reaches goal, gives 0.\n\n    longest_streak([5, 7, 2, 8, 9, 9, 1], 5) -> 3\n    longest_streak([1, 2], 5) -> 0\n    '''\n    pass\n",
            "solution": "def longest_streak(values, goal):\n    best = 0\n    current = 0\n    for v in values:\n        if v >= goal:\n            current += 1\n            if current > best:\n                best = current\n        else:\n            current = 0          # the run is broken\n    return best\n",
            "hints": ["Track two numbers: the current run and the best run so far.", "Update best inside the loop, so a run that reaches the end of the list still counts."],
            "tests": [
                T("longest_streak([5, 7, 2, 8, 9, 9, 1], 5)", "3"),
                T("longest_streak([1, 2], 5)", "0"),
                T("longest_streak([], 3)", "0"),
                T("longest_streak([5], 5)", "1"),
                T("longest_streak([6, 6, 1, 6], 5)", "2"),
            ],
            "hidden": [
                T("longest_streak([9, 9, 9], 1)", "3", label="the run reaches the end"),
                T("longest_streak([1, 5, 1, 5], 5)", "1", label="several single-day runs"),
                T("longest_streak([-1, -1, 0], -1)", "3", label="a negative goal"),
            ],
        },
        {
            "id": "first_repeat",
            "title": "first_repeat",
            "level": EX,
            "prompt": "Return the first word that shows up for a second time, or None if every word is different.",
            "stub": "def first_repeat(words):\n    '''Return the first word whose second appearance comes earliest.\n\n    words is a list of strings. Compare exactly, including case.\n    Return None if no word appears twice.\n\n    first_repeat([\"a\", \"b\", \"b\", \"a\"]) -> \"b\"\n    first_repeat([\"x\", \"y\"]) -> None\n    '''\n    pass\n",
            "solution": "def first_repeat(words):\n    seen = []\n    for w in words:\n        if w in seen:\n            return w            # the first second appearance\n        seen.append(w)\n    return None\n",
            "hints": ["Keep a list (or set) of the words you've already seen.", "Return as soon as you meet a word that is already in it. Return None after the loop."],
            "tests": [
                T('first_repeat(["a", "b", "b", "a"])', '"b"'),
                T('first_repeat(["x", "y", "z"])', "None"),
                T("first_repeat([])", "None"),
                T('first_repeat(["Go", "go", "Go"])', '"Go"'),
                T('first_repeat(["p", "q", "p", "q"])', '"p"'),
            ],
            "hidden": [
                T('first_repeat(["", ""])', '""', label="empty strings count as words"),
                T('first_repeat(["a", "b", "c", "c", "a"])', '"c"', label="repeat near the end"),
                T('first_repeat(["k"])', "None", label="one word"),
            ],
        },
        {
            "id": "trend_labels",
            "title": "trend_labels",
            "level": EX,
            "prompt": "Label each reading as \"up\", \"down\" or \"same\" compared with the one before it.",
            "stub": "def trend_labels(temps):\n    '''Return a new list describing each change between neighbouring readings.\n\n    temps is a list of numbers. For each reading after the first, give\n    \"up\" if it is higher than the previous one, \"down\" if lower and\n    \"same\" if equal. Fewer than two readings give []. Leave temps unchanged.\n\n    trend_labels([3, 5, 5, 2]) -> [\"up\", \"same\", \"down\"]\n    '''\n    pass\n",
            "solution": "def trend_labels(temps):\n    labels = []\n    for i in range(1, len(temps)):          # start at 1: compare with i - 1\n        if temps[i] > temps[i - 1]:\n            labels.append(\"up\")\n        elif temps[i] < temps[i - 1]:\n            labels.append(\"down\")\n        else:\n            labels.append(\"same\")\n    return labels\n",
            "hints": ["You need positions, so loop with range. Start at 1 so temps[i - 1] exists.", "The result has one item fewer than temps."],
            "tests": [
                T("trend_labels([3, 5, 5, 2])", '["up", "same", "down"]'),
                T("trend_labels([7])", "[]"),
                T("trend_labels([])", "[]"),
                T("trend_labels([1.5, 1.0])", '["down"]'),
            ],
            "hidden": [
                T("trend_labels([0, 0, 0])", '["same", "same"]', label="no change at all"),
                T("trend_labels([-2, -1])", '["up"]', label="negative readings"),
                T("t", "[1, 2]", setup="t = [1, 2]\nr = trend_labels(t)", label="input left unchanged"),
            ],
        },
    ],
    "grids": [
        {
            "id": "row_winners",
            "title": "row_winners",
            "level": EX,
            "prompt": "Each row holds one heat's race times as points. Return the column of the highest score in every row.",
            "stub": "def row_winners(scores):\n    '''Return a list with the column index of the largest value in each row.\n\n    scores is a list of non-empty rows of integers. If a row has a tie for\n    the largest value, use the leftmost column. No rows gives [].\n\n    row_winners([[3, 9, 2], [7, 1, 7]]) -> [1, 0]\n    '''\n    pass\n",
            "solution": "def row_winners(scores):\n    result = []\n    for row in scores:\n        best = 0                          # column of the best so far\n        for c in range(1, len(row)):\n            if row[c] > row[best]:        # strictly greater keeps the leftmost tie\n                best = c\n        result.append(best)\n    return result\n",
            "hints": ["Track the best column index, not the best value.", "Use > rather than >= so a tie keeps the leftmost column."],
            "tests": [
                T("row_winners([[3, 9, 2], [7, 1, 7]])", "[1, 0]"),
                T("row_winners([[5]])", "[0]"),
                T("row_winners([])", "[]"),
            ],
            "hidden": [
                T("row_winners([[-4, -2, -9]])", "[1]", label="all negative"),
                T("row_winners([[2, 2, 2]])", "[0]", label="three-way tie"),
                T("row_winners([[1, 2], [2, 1], [0, 0]])", "[1, 0, 0]", label="several rows"),
            ],
        },
        {
            "id": "trees_on_edge",
            "title": "trees_on_edge",
            "level": EX,
            "prompt": "A park map marks trees with \"T\". Count the trees on the outer edge of the map.",
            "stub": "def trees_on_edge(grid):\n    '''Return how many \"T\" cells lie on the border of the grid.\n\n    grid is a rectangular list of rows of \"T\" or \".\". The border is the\n    first and last row and the first and last column. Count each cell once.\n    An empty grid gives 0.\n\n    trees_on_edge([[\"T\", \".\", \"T\"],\n                   [\".\", \"T\", \".\"],\n                   [\"T\", \"T\", \".\"]]) -> 4\n    '''\n    pass\n",
            "solution": "def trees_on_edge(grid):\n    count = 0\n    for r in range(len(grid)):\n        for c in range(len(grid[r])):\n            on_edge = r == 0 or r == len(grid) - 1 or c == 0 or c == len(grid[r]) - 1\n            if on_edge and grid[r][c] == \"T\":\n                count += 1\n    return count\n",
            "hints": ["Loop over every cell by index and test whether it is on the border.", "Checking one combined condition per cell means a corner is never counted twice."],
            "tests": [
                T('trees_on_edge([["T", ".", "T"], [".", "T", "."], ["T", "T", "."]])', "4"),
                T("trees_on_edge([])", "0"),
                T('trees_on_edge([["T"]])', "1"),
                T('trees_on_edge([["T", "T"], ["T", "T"]])', "4"),
            ],
            "hidden": [
                T('trees_on_edge([["T"], ["T"], ["."]])', "2", label="single column"),
                T("trees_on_edge([[]])", "0", label="a row with no columns"),
                T('trees_on_edge([["T"] * 4 for _ in range(4)])', "12", label="inside trees are skipped"),
            ],
        },
        {
            "id": "transpose",
            "title": "transpose",
            "level": EX,
            "prompt": "Turn the rows of a grid into its columns, returning a new grid.",
            "stub": "def transpose(grid):\n    '''Return a new grid whose rows are the columns of grid.\n\n    grid is rectangular. Row r of the result is column r of grid, read top\n    to bottom. A grid with no rows or no columns gives []. Leave grid\n    unchanged.\n\n    transpose([[1, 2, 3], [4, 5, 6]]) -> [[1, 4], [2, 5], [3, 6]]\n    '''\n    pass\n",
            "solution": "def transpose(grid):\n    if grid == [] or grid[0] == []:\n        return []\n    result = []\n    for c in range(len(grid[0])):          # one new row per column\n        new_row = []\n        for r in range(len(grid)):\n            new_row.append(grid[r][c])\n        result.append(new_row)\n    return result\n",
            "hints": ["The outer loop goes over columns, the inner loop over rows.", "Handle the empty cases first: grid == [] or grid[0] == []."],
            "tests": [
                T("transpose([[1, 2, 3], [4, 5, 6]])", "[[1, 4], [2, 5], [3, 6]]"),
                T("transpose([[7]])", "[[7]]"),
                T("transpose([])", "[]"),
            ],
            "hidden": [
                T("transpose([[1], [2]])", "[[1, 2]]", label="single column"),
                T("transpose([[], []])", "[]", label="rows with no columns"),
                T("g", "[[1, 2]]", setup="g = [[1, 2]]\nr = transpose(g)", label="input left unchanged"),
            ],
        },
    ],
    "dicts": [
        {
            "id": "team_of",
            "title": "team_of",
            "level": EX,
            "prompt": "Flip a dictionary of team rosters into a dictionary that gives each player's team.",
            "stub": "def team_of(rosters):\n    '''Return a dictionary mapping each player to their team.\n\n    rosters maps a team name to a list of player names. If a player is on\n    more than one roster, keep the team that comes first in rosters.\n\n    team_of({\"Red\": [\"A\", \"B\"], \"Blue\": [\"C\"]}) -> {\"A\": \"Red\", \"B\": \"Red\", \"C\": \"Blue\"}\n    '''\n    pass\n",
            "solution": "def team_of(rosters):\n    result = {}\n    for team in rosters:\n        for player in rosters[team]:\n            if player not in result:      # the first team wins\n                result[player] = team\n    return result\n",
            "hints": ["Loop over the teams, then over each team's list.", "Only add a player who isn't already a key."],
            "tests": [
                T('team_of({"Red": ["A", "B"], "Blue": ["C"]})', '{"A": "Red", "B": "Red", "C": "Blue"}'),
                T("team_of({})", "{}"),
                T('team_of({"X": []})', "{}"),
            ],
            "hidden": [
                T('team_of({"R": ["A"], "B": ["A"]})', '{"A": "R"}', label="player on two teams"),
                T('team_of({"T": ["Z", "Z"]})', '{"Z": "T"}', label="listed twice on one team"),
                T('team_of({"Up": ["a"], "Down": ["b", "a"]})', '{"a": "Up", "b": "Down"}', label="repeat in a later team"),
            ],
        },
        {
            "id": "stock_after",
            "title": "stock_after",
            "level": EX,
            "prompt": "Fill orders from a stock dictionary, skipping any order the shop can't cover.",
            "stub": "def stock_after(stock, orders):\n    '''Return a new dictionary of what is left after filling the orders.\n\n    stock maps an item to the quantity on hand. orders is a list of\n    (item, quantity) pairs, handled in order. Fill an order only if the item\n    is in stock and enough is left; otherwise skip it. Keep items whose\n    quantity reaches 0. Leave stock unchanged.\n\n    stock_after({\"pen\": 5}, [(\"pen\", 2), (\"pen\", 4)]) -> {\"pen\": 3}\n    '''\n    pass\n",
            "solution": "def stock_after(stock, orders):\n    left = dict(stock)                   # a copy, so stock is unchanged\n    for item, qty in orders:\n        if item in left and left[item] >= qty:\n            left[item] -= qty\n    return left\n",
            "hints": ["Copy the dictionary first with dict(stock).", "An order that can't be filled is skipped; later, smaller orders can still go through."],
            "tests": [
                T('stock_after({"pen": 5}, [("pen", 2), ("pen", 4)])', '{"pen": 3}'),
                T('stock_after({"a": 1}, [("b", 1)])', '{"a": 1}'),
                T("stock_after({}, [])", "{}"),
                T('stock_after({"pen": 5, "ink": 1}, [("ink", 1), ("pen", 5)])', '{"pen": 0, "ink": 0}'),
            ],
            "hidden": [
                T("s", '{"x": 2}', setup='s = {"x": 2}\nr = stock_after(s, [("x", 2)])', label="input left unchanged"),
                T('stock_after({"x": 3}, [("x", 4), ("x", 3)])', '{"x": 0}', label="a skipped order, then a smaller one"),
                T('stock_after({"a": 2}, [("a", 1), ("a", 1), ("a", 1)])', '{"a": 0}', label="runs out partway"),
            ],
        },
    ],
    "exceptions": [
        {
            "id": "price_of",
            "title": "price_of",
            "level": EX,
            "prompt": "Work out a line total from a price list and a typed quantity, using try/except for both kinds of bad input.",
            "stub": "def price_of(prices, item, qty_text):\n    '''Return prices[item] * int(qty_text).\n\n    Look up the item first, then convert the quantity. Use dictionary\n    indexing and try/except: return \"Unknown item\" for a KeyError and\n    \"Bad quantity\" for a ValueError.\n\n    price_of({\"tea\": 2}, \"tea\", \"3\") -> 6\n    price_of({\"tea\": 2}, \"cake\", \"1\") -> \"Unknown item\"\n    '''\n    pass\n",
            "solution": "def price_of(prices, item, qty_text):\n    try:\n        price = prices[item]\n    except KeyError:\n        return \"Unknown item\"\n    try:\n        qty = int(qty_text)\n    except ValueError:\n        return \"Bad quantity\"\n    return price * qty\n",
            "hints": ["Two separate try blocks make the order of the checks explicit.", "int(\" 2 \") is 2, but int(\"two\") raises ValueError."],
            "tests": [
                T('price_of({"tea": 2}, "tea", "3")', "6"),
                T('price_of({"tea": 2}, "cake", "1")', '"Unknown item"'),
                T('price_of({"tea": 2}, "tea", "two")', '"Bad quantity"'),
                T('price_of({"tea": 2.5}, "tea", " 2 ")', "5.0"),
            ],
            "hidden": [
                T('price_of({}, "x", "y")', '"Unknown item"', label="both problems: the item is checked first"),
                T('price_of({"a": 3}, "a", "0")', "0", label="a quantity of zero"),
                T('price_of({"a": 3}, "a", "1.5")', '"Bad quantity"', label="a decimal quantity"),
            ],
        },
        {
            "id": "average_valid",
            "title": "average_valid (catch and raise)",
            "level": EX,
            "prompt": "Average the entries that are numbers, skipping the rest. If none are, raise ValueError.",
            "stub": "def average_valid(entries):\n    '''Return the average of the entries that float() can convert.\n\n    entries is a list of strings. Skip any entry where float() raises\n    ValueError. If no entry converts, raise ValueError.\n\n    average_valid([\"4\", \"x\", \"6\"]) -> 5.0\n    average_valid([\"a\"]) raises ValueError\n    '''\n    pass\n",
            "solution": "def average_valid(entries):\n    total = 0\n    count = 0\n    for e in entries:\n        try:\n            total += float(e)\n            count += 1\n        except ValueError:\n            pass                          # skip this entry\n    if count == 0:\n        raise ValueError(\"no valid entries\")\n    return total / count\n",
            "hints": ["Keep a total and a count. Put the try inside the loop.", "After the loop, raise ValueError if the count is still 0."],
            "tests": [
                T('average_valid(["4", "x", "6"])', "5.0"),
                T('average_valid(["2.5"])', "2.5"),
                T('average_valid(["a"])', raises="ValueError"),
                T("average_valid([])", raises="ValueError"),
            ],
            "hidden": [
                T('average_valid(["1", "2", "3", "n/a"])', "2.0", label="one bad entry at the end"),
                T('average_valid([" 3 "])', "3.0", label="spaces around a number"),
                T('average_valid(["-1", "1"])', "0.0", label="the average is zero"),
            ],
        },
    ],
    "recursion": [
        {
            "id": "steps_to_one",
            "title": "steps_to_one",
            "level": EX,
            "mustRecurse": "steps_to_one",
            "prompt": "Count the steps to reach 1, halving even numbers and subtracting 1 from odd ones. Recursion only: no loops or comprehensions.",
            "stub": "def steps_to_one(n):\n    '''Return how many steps it takes to bring n down to 1.\n\n    n is a positive integer. Each step halves n if it is even, or subtracts 1\n    if it is odd. Use recursion without loops or comprehensions.\n\n    steps_to_one(10) -> 4      (10, 5, 4, 2, 1)\n    steps_to_one(1) -> 0\n    '''\n    pass\n",
            "solution": "def steps_to_one(n):\n    if n == 1:\n        return 0\n    if n % 2 == 0:\n        return 1 + steps_to_one(n // 2)\n    return 1 + steps_to_one(n - 1)\n",
            "hints": ["Base case: n == 1 takes 0 steps.", "One step, plus the steps for whatever n becomes."],
            "tests": [
                T("steps_to_one(1)", "0"),
                T("steps_to_one(8)", "3"),
                T("steps_to_one(7)", "4"),
                T("steps_to_one(10)", "4"),
            ],
            "hidden": [
                T("steps_to_one(2)", "1", label="smallest even number"),
                T("steps_to_one(15)", "6", label="several odd numbers in a row"),
                T("steps_to_one(1024)", "10", label="a large power of two"),
            ],
        },
        {
            "id": "last_index",
            "title": "last_index (helper allowed)",
            "level": EX,
            "mustRecurse": "last_index",
            "prompt": "Return the index of the last occurrence of target, or None. Recursion only; a recursive helper function is allowed.",
            "stub": "def last_index(lst, target):\n    '''Return the zero-based index of the last item equal to target.\n\n    Return None if target is not in lst. Use recursion without loops or\n    comprehensions. A recursive helper function is allowed.\n\n    last_index([1, 2, 1, 3], 1) -> 2\n    last_index([], 5) -> None\n    '''\n    pass\n",
            "solution": "def last_index(lst, target):\n    return last_index_from(lst, target, len(lst) - 1)   # start at the end\n\n\ndef last_index_from(lst, target, i):\n    if i < 0:\n        return None\n    if lst[i] == target:\n        return i\n    return last_index_from(lst, target, i - 1)\n",
            "hints": ["A helper with an index parameter lets you report the original position.", "Search from the end (len(lst) - 1) down to 0, so the first match you find is the last one."],
            "tests": [
                T("last_index([1, 2, 1, 3], 1)", "2"),
                T("last_index([], 5)", "None"),
                T('last_index(["a"], "a")', "0"),
                T("last_index([4, 4], 5)", "None"),
            ],
            "hidden": [
                T("last_index([0, 0, 0], 0)", "2", label="every item matches"),
                T("last_index([1, 2, 3], 3)", "2", label="match at the end"),
                T('last_index(["x", "y"], "x")', "0", label="match only at the start"),
            ],
        },
        {
            "id": "squeeze",
            "title": "squeeze",
            "level": EX,
            "mustRecurse": "squeeze",
            "prompt": "Collapse each run of the same character into one copy. Recursion only: no loops or comprehensions.",
            "stub": "def squeeze(text):\n    '''Return text with each run of identical neighbouring characters\n    reduced to a single character. Compare exactly, including case.\n    Use recursion without loops or comprehensions.\n\n    squeeze(\"aabccc\") -> \"abc\"\n    squeeze(\"abba\") -> \"aba\"\n    '''\n    pass\n",
            "solution": "def squeeze(text):\n    if len(text) <= 1:\n        return text\n    if text[0] == text[1]:\n        return squeeze(text[1:])          # drop the first of a pair\n    return text[0] + squeeze(text[1:])\n",
            "hints": ["Compare the first two characters.", "If they match, the first one is redundant: recurse on text[1:] without it."],
            "tests": [
                T('squeeze("aabccc")', '"abc"'),
                T('squeeze("")', '""'),
                T('squeeze("abc")', '"abc"'),
                T('squeeze("aaaa")', '"a"'),
            ],
            "hidden": [
                T('squeeze("aAa")', '"aAa"', label="case matters"),
                T('squeeze("abba")', '"aba"', label="a run in the middle"),
                T('squeeze("  x")', '" x"', label="spaces count as characters"),
            ],
        },
    ],
    "classes": [
        {
            "id": "thermostat",
            "title": "Thermostat",
            "level": EX,
            "prompt": "Complete the class. A thermostat starts at a target of 20 in \"off\" mode. set_target accepts 10 to 30 only. update switches modes based on the room temperature.",
            "stub": "class Thermostat:\n    '''A thermostat with a target temperature and a mode.\n\n    t = Thermostat()      # t.target is 20, t.mode is \"off\"\n    t.set_target(25)      -> True   (t.target is 25)\n    t.set_target(40)      -> False  (t.target stays 25)\n    t.update(22)          -> None   (t.mode is \"heat\")\n    '''\n\n    def __init__(self):\n        '''Set target to 20 and mode to \"off\".'''\n        pass\n\n    def set_target(self, temp):\n        '''If 10 <= temp <= 30, store it and return True.\n        Otherwise leave target unchanged and return False.'''\n        pass\n\n    def update(self, current):\n        '''Set mode to \"heat\" if current is more than 1 below target,\n        \"cool\" if more than 1 above, otherwise \"off\". Return None.'''\n        pass\n",
            "solution": "class Thermostat:\n    def __init__(self):\n        self.target = 20\n        self.mode = \"off\"\n\n    def set_target(self, temp):\n        if 10 <= temp <= 30:\n            self.target = temp\n            return True\n        return False\n\n    def update(self, current):\n        if current < self.target - 1:\n            self.mode = \"heat\"\n        elif current > self.target + 1:\n            self.mode = \"cool\"\n        else:\n            self.mode = \"off\"\n",
            "hints": ["Return True or False exactly. The tests check with `is`.", "update changes self.mode and has no return statement."],
            "tests": [
                T("(t.target, t.mode)", '(20, "off")', setup="t = Thermostat()"),
                T("t.set_target(25)", "True", setup="t = Thermostat()"),
                T("(t.set_target(31), t.target)", "(False, 20)", setup="t = Thermostat()"),
                T("t.mode", '"heat"', setup="t = Thermostat()\nt.update(17)"),
                T("t.mode", '"cool"', setup="t = Thermostat()\nt.update(22)"),
                T("t.update(20)", "None", setup="t = Thermostat()"),
            ],
            "hidden": [
                T("(t.set_target(10), t.set_target(30), t.target)", "(True, True, 30)", setup="t = Thermostat()", label="both limits are allowed"),
                T("t.mode", '"off"', setup="t = Thermostat()\nt.update(17)\nt.update(21)", label="exactly 1 away is off"),
                T("b.target", "20", setup="a = Thermostat()\nb = Thermostat()\na.set_target(12)", label="thermostats are independent"),
            ],
        },
        {
            "id": "locker",
            "title": "Locker and swap_contents",
            "level": EX,
            "prompt": "Complete the Locker class and the separate swap_contents function, which works on two Locker objects.",
            "stub": "class Locker:\n    '''A locker holds at most one item.\n\n    a = Locker(7)          # a.number is 7, a.contents is None\n    a.store(\"bag\")         -> True\n    a.store(\"hat\")         -> False   (still holds \"bag\")\n    a.take()               -> \"bag\"   (now empty)\n    '''\n\n    def __init__(self, number):\n        '''Store number and set contents to None.'''\n        pass\n\n    def store(self, item):\n        '''If empty, put item in and return True. Otherwise return False.'''\n        pass\n\n    def take(self):\n        '''Remove and return the contents (None if empty).'''\n        pass\n\n\ndef swap_contents(a, b):\n    '''Swap the contents of two Locker objects. Return None.'''\n    pass\n",
            "solution": "class Locker:\n    def __init__(self, number):\n        self.number = number\n        self.contents = None\n\n    def store(self, item):\n        if self.contents is not None:\n            return False\n        self.contents = item\n        return True\n\n    def take(self):\n        item = self.contents\n        self.contents = None\n        return item\n\n\ndef swap_contents(a, b):\n    a.contents, b.contents = b.contents, a.contents\n",
            "hints": ["take must save the contents before emptying the locker.", "swap_contents is a plain function: it reads and changes a.contents and b.contents."],
            "tests": [
                T("(a.number, a.contents)", "(7, None)", setup="a = Locker(7)"),
                T('a.store("bag")', "True", setup="a = Locker(7)"),
                T('(a.store("hat"), a.contents)', '(False, "bag")', setup='a = Locker(7)\na.store("bag")'),
                T("(a.take(), a.contents)", '("bag", None)', setup='a = Locker(7)\na.store("bag")'),
                T("(a.contents, b.contents)", '(None, "x")', setup='a = Locker(1)\nb = Locker(2)\na.store("x")\nswap_contents(a, b)'),
            ],
            "hidden": [
                T("a.take()", "None", setup="a = Locker(3)", label="take from an empty locker"),
                T('a.store("new")', "True", setup='a = Locker(3)\na.store("old")\na.take()', label="store again after take"),
                T("(a.contents, b.contents)", '("p", "q")', setup='a = Locker(1)\nb = Locker(2)\na.store("p")\nb.store("q")\nswap_contents(a, b)\nswap_contents(a, b)', label="swapping twice restores both"),
            ],
        },
    ],
}

MOCK_EXAM_LEVEL = [
    {
        "id": "mock_cut_at_stop",
        "title": "Q1 · Iteration: cut_at_stop",
        "area": "Iteration with conditions",
        "prompt": "Return the words that come before the first stop word, as a new list.",
        "stub": "def cut_at_stop(words, stop):\n    '''Return a new list of the words before the first word equal to stop.\n\n    Compare exactly, including case. If stop never appears, return all\n    the words. Leave words unchanged.\n\n    cut_at_stop([\"go\", \"on\", \"STOP\", \"x\"], \"STOP\") -> [\"go\", \"on\"]\n    '''\n    pass\n",
        "solution": "def cut_at_stop(words, stop):\n    result = []\n    for w in words:\n        if w == stop:\n            break\n        result.append(w)\n    return result\n",
        "hints": ["Build a new list and break out of the loop at the stop word."],
        "tests": [
            T('cut_at_stop(["go", "on", "STOP", "x"], "STOP")', '["go", "on"]'),
            T('cut_at_stop([], "x")', "[]"),
            T('cut_at_stop(["a"], "a")', "[]"),
            T('cut_at_stop(["a", "b"], "z")', '["a", "b"]'),
        ],
        "hidden": [
            T('cut_at_stop(["stop", "STOP"], "STOP")', '["stop"]', label="case matters"),
            T('cut_at_stop(["x", "x"], "x")', "[]", label="stop word repeated"),
            T("r is not w", "True", setup='w = ["a"]\nr = cut_at_stop(w, "z")', label="returns a new list"),
        ],
    },
    {
        "id": "mock_fill_gaps",
        "title": "Q2 · 2D lists: fill_gaps",
        "area": "Two-dimensional lists",
        "prompt": "Fill each missing reading (None) with the last real value to its left in the same row, or 0 if there isn't one.",
        "stub": "def fill_gaps(grid):\n    '''Return a new grid with every None replaced.\n\n    Replace each None with the nearest real value to its left in the same\n    row, or 0 if the row has no real value before it. Each row starts fresh.\n    Leave grid unchanged.\n\n    fill_gaps([[1, None, None, 4], [None, 2]]) -> [[1, 1, 1, 4], [0, 2]]\n    '''\n    pass\n",
        "solution": "def fill_gaps(grid):\n    result = []\n    for row in grid:\n        new_row = []\n        last = 0                       # each row starts fresh\n        for cell in row:\n            if cell is None:\n                new_row.append(last)\n            else:\n                new_row.append(cell)\n                last = cell\n        result.append(new_row)\n    return result\n",
        "hints": ["Keep a 'last real value' variable and reset it to 0 at the start of every row.", "Build new rows; don't assign into grid."],
        "tests": [
            T("fill_gaps([[1, None, None, 4]])", "[[1, 1, 1, 4]]"),
            T("fill_gaps([[None, 2]])", "[[0, 2]]"),
            T("fill_gaps([])", "[]"),
            T("fill_gaps([[3, None], [None, 7]])", "[[3, 3], [0, 7]]"),
        ],
        "hidden": [
            T("g", "[[None, 1]]", setup="g = [[None, 1]]\nr = fill_gaps(g)", label="input left unchanged"),
            T("fill_gaps([[]])", "[[]]", label="an empty row"),
            T("fill_gaps([[0, None]])", "[[0, 0]]", label="zero is a real value"),
        ],
    },
]

# Easiest exercises, replaced by the exam-level ones above.
REMOVED = {"long_words", "count_value", "column_sums", "flatten", "group_by_length",
           "total_by_customer", "sum_digits", "count_occurrences",
           "mock_count_in_range", "mock_find_position"}
LEVEL_ORDER = {"Warm-up": 0, "Core": 1, EX: 2, "Stretch": 3}

TOPICS = [REFRESHER, LOOPS, GRIDS, DICTS, EXCEPTIONS, RECURSION, CLASSES, BIGO]

for _topic in TOPICS:
    _topic["exercises"].extend(NEW_EXERCISES.get(_topic["id"], []))
    _topic["exercises"].extend(EXAM_LEVEL.get(_topic["id"], []))
    _topic["exercises"] = sorted((e for e in _topic["exercises"] if e["id"] not in REMOVED),
                                 key=lambda e: LEVEL_ORDER.get(e.get("level"), 1))
MOCK[:] = MOCK_EXAM_LEVEL + [e for e in MOCK if e["id"] not in REMOVED]
for _ex in [e for t in TOPICS for e in t["exercises"]] + MOCK:
    if _ex["id"] in HIDDEN:
        _ex.setdefault("hidden", []).extend(HIDDEN[_ex["id"]])

# ---------- "Watch it run" demos ----------
# Which call the step-by-step player replays for an exercise. Without an entry the
# first visible test is used; these replace first tests that are only a base case.
DEMOS = {
    "sum_list": {"call": "sum_list([1, 2, 3, 4])"},
    "reverse_string": {"call": 'reverse_string("abc")'},
    "factorial": {"call": "factorial(4)"},
    "steps_to_one": {"call": "steps_to_one(7)"},
    "mock_is_sorted": {"call": "is_sorted([1, 3, 2, 4])"},
    "safe_divide": {"call": "safe_divide(1, 0)"},
    "check_age": {"call": "check_age(-1)"},
    "withdraw": {"call": "withdraw(50, 80)"},
    "rectangle": {"setup": "r = Rectangle(3, 4)", "call": "r.area()"},
    "bank_account": {"setup": 'a = BankAccount("Ana", 100)\na.deposit(50)', "call": "a.get_balance()"},
    "car": {"setup": 'c = Car("Toyota", "Corolla", 2020)\nc.start_engine()', "call": "str(c)"},
    "thermostat": {"setup": "t = Thermostat()\nt.set_target(25)\nt.update(17)", "call": "t.mode"},
    "locker": {"setup": 'a = Locker(1)\nb = Locker(2)\na.store("x")\nswap_contents(a, b)', "call": "(a.contents, b.contents)"},
}
for _ex in [e for t in TOPICS for e in t["exercises"]] + MOCK:
    if _ex["id"] in DEMOS:
        _ex["demo"] = DEMOS[_ex["id"]]

# Players placed in the notes with a "TRACE: name" line.
TRACE_DEMOS = {
    "by_index": {
        "code": "def times_ten(grid):\n    for row in grid:\n        for x in row:\n            x = x * 10            # only renames x: the grid stays the same\n    for r in range(len(grid)):\n        for c in range(len(grid[r])):\n            grid[r][c] = grid[r][c] * 10   # changes the cell itself\n    return grid\n",
        "call": "times_ten([[1, 2], [3, 4]])",
    },
    "shared_rows": {
        "code": "def make_grids():\n    shared = [[0] * 3] * 3        # one row, three references to it\n    shared[0][0] = 9\n    separate = []\n    for r in range(3):\n        separate.append([0] * 3)  # a brand-new row each time\n    separate[0][0] = 9\n    return shared, separate\n",
        "call": "make_grids()",
    },
}

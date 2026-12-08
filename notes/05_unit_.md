# UNIT 5: File Handling and Exception Handling

## Topics Covered
1. File Handling
2. File Modes
3. Working with Text Files
4. Working with CSV Files
5. Exception Handling
6. try-except Blocks
7. Multiple Exceptions
8. Custom Exceptions
9. Safe File Operations

---

## 1. File Handling

### Why File Handling?

Variables, lists, and dictionaries live in memory (RAM), so everything is lost when the program ends. A **file** stores data permanently on disk, so it can be saved now and read again later, even after the program has stopped. File handling is the set of operations used to create, read, write, and close files from a Python program.

**Common uses:** saving user records, reading configuration, storing logs, processing data sets (CSV), generating reports.

### Types of Files

| Type | Description | Examples |
|---|---|---|
| Text file | Stores human-readable characters | `.txt`, `.csv`, `.py`, `.log` |
| Binary file | Stores raw bytes, not meant to be read as text | `.jpg`, `.pdf`, `.mp3`, `.exe` |

This unit focuses mainly on text files, including CSV (a text format for tabular data).

### Steps in File Handling

Every file operation follows three steps:
1. **Open** the file.
2. **Read or write** its contents.
3. **Close** the file.

### The `open()` Function

```python
file_object = open(filename, mode)
```

- `filename` — name or path of the file.
- `mode` — what you want to do with it (read, write, append, and so on). If omitted, the default is `"r"` (read, text).

```python
f = open("notes.txt", "w")      # open for writing (creates the file if needed)
f.write("Hello, file!")
f.close()                        # always close the file
```

### Why Closing Matters

- Data written to a file may be held in a memory buffer, and `close()` makes sure it is actually saved to disk.
- Open files use system resources, and an operating system limits how many files can be open at once.
- On some systems, an unclosed file cannot be deleted or moved.

### The `with` Statement (Recommended)

The `with` statement closes the file **automatically** when its block ends, even if something goes wrong inside the block. It is the recommended way to work with files.

```python
with open("notes.txt", "w") as f:
    f.write("Hello, file!")
# file is closed automatically here

print(f.closed)       # True
```

### File Object Attributes

```python
f = open("notes.txt", "r")
print(f.name)       # notes.txt
print(f.mode)       # r
print(f.closed)     # False
f.close()
print(f.closed)     # True
```

### File Paths

| Path Type | Meaning | Example |
|---|---|---|
| Relative path | Relative to the folder where the program is running | `"data/students.txt"` |
| Absolute path | Full path from the root of the drive | `"C:/Users/Ravi/data/students.txt"` |

On Windows, backslashes in a normal string are escape characters (`"\n"` is a newline), so use forward slashes, a raw string (`r"C:\Users\Ravi\file.txt"`), or doubled backslashes.

```python
path1 = "C:/Users/Ravi/notes.txt"          # forward slashes work on Windows
path2 = r"C:\Users\Ravi\notes.txt"         # raw string
path3 = "C:\\Users\\Ravi\\notes.txt"       # escaped backslashes
```

### Opening a File That Does Not Exist

Opening a missing file in read mode raises an error and stops the program (handling such errors properly is covered later in this unit).

```python
f = open("missing.txt", "r")
# FileNotFoundError: [Errno 2] No such file or directory: 'missing.txt'
```

### The `os` Module for File Checks

```python
import os

print(os.path.exists("notes.txt"))      # True or False
print(os.path.isfile("notes.txt"))      # True if it is a file
print(os.path.isdir("data"))            # True if it is a folder
print(os.path.getsize("notes.txt"))     # size in bytes
print(os.getcwd())                      # current working directory

os.rename("notes.txt", "old_notes.txt")   # rename a file
os.remove("old_notes.txt")                # delete a file
```

---

## 2. File Modes

The mode tells Python what you intend to do with the file.

### Text Modes

| Mode | Name | Behavior | If the file does not exist | Existing content |
|---|---|---|---|---|
| `"r"` | Read (default) | Read only | Error (`FileNotFoundError`) | Kept |
| `"w"` | Write | Write only | Created | **Erased** |
| `"a"` | Append | Write at the end | Created | Kept |
| `"x"` | Exclusive create | Write only | Created | Error if the file already exists |
| `"r+"` | Read and write | Read and write | Error | Kept (writes overwrite from the current position) |
| `"w+"` | Write and read | Read and write | Created | **Erased** |
| `"a+"` | Append and read | Append and read | Created | Kept |

### Binary Modes

Adding `b` to a mode works with raw bytes instead of text: `"rb"`, `"wb"`, `"ab"`.

```python
with open("photo.jpg", "rb") as src:
    data = src.read()

with open("copy.jpg", "wb") as dst:
    dst.write(data)
```

### Write Mode (`"w"`) Erases Existing Content

```python
with open("data.txt", "w") as f:
    f.write("First version\n")

with open("data.txt", "w") as f:        # opens again in "w"
    f.write("Second version\n")

with open("data.txt", "r") as f:
    print(f.read())                      # Second version   (first version is gone)
```

This is the most common beginner mistake: using `"w"` when `"a"` was intended.

### Append Mode (`"a"`) Keeps Existing Content

```python
with open("log.txt", "w") as f:
    f.write("Line 1\n")

with open("log.txt", "a") as f:
    f.write("Line 2\n")
    f.write("Line 3\n")

with open("log.txt", "r") as f:
    print(f.read())
# Line 1
# Line 2
# Line 3
```

### Exclusive Creation Mode (`"x"`)

`"x"` creates a new file but refuses to overwrite one that already exists. It is useful for protecting existing data.

```python
with open("report.txt", "x") as f:
    f.write("New report")

with open("report.txt", "x") as f:     # run again
    f.write("Another report")
# FileExistsError: [Errno 17] File exists: 'report.txt'
```

### Read-and-Write Modes (`r+`, `w+`, `a+`)

```python
with open("data.txt", "w+") as f:
    f.write("Python")
    f.seek(0)                  # move back to the start before reading
    print(f.read())            # Python
```

After writing, the file position is at the end, so `seek(0)` is needed to read from the beginning.

### Encoding

Text files are stored as bytes, and the encoding says how characters map to bytes. Specifying `encoding="utf-8"` avoids problems with non-English characters across different systems.

```python
with open("hindi.txt", "w", encoding="utf-8") as f:
    f.write("नमस्ते")

with open("hindi.txt", "r", encoding="utf-8") as f:
    print(f.read())            # नमस्ते
```

### Choosing the Right Mode

| Goal | Mode |
|---|---|
| Read an existing file | `"r"` |
| Create a file or replace its content | `"w"` |
| Add to the end of an existing file | `"a"` |
| Create a file only if it does not exist yet | `"x"` |
| Read and modify an existing file | `"r+"` |

---

## 3. Working with Text Files

### Writing to a File

**`write(string)`** writes a string and returns the number of characters written. It does **not** add a newline automatically.

```python
with open("students.txt", "w") as f:
    f.write("Ravi\n")
    f.write("Priya\n")
    f.write("Aman\n")
```

**`writelines(list)`** writes a list of strings. It also does not add newlines, so each string must contain its own `"\n"`.

```python
names = ["Ravi\n", "Priya\n", "Aman\n"]

with open("students.txt", "w") as f:
    f.writelines(names)
```

**Writing with `print()`:** `print()` can write into a file using its `file` parameter, and adds the newline for you.

```python
with open("students.txt", "w") as f:
    print("Ravi", file=f)
    print("Priya", file=f)
```

**Writing numbers:** `write()` accepts only strings, so convert other types first.

```python
with open("data.txt", "w") as f:
    f.write(str(100))             # correct
    # f.write(100)                # TypeError: write() argument must be str, not int
```

### Reading from a File

Assume `students.txt` contains:

```
Ravi
Priya
Aman
```

**`read()`** reads the entire file as one string.

```python
with open("students.txt", "r") as f:
    content = f.read()
    print(content)
# Ravi
# Priya
# Aman
```

**`read(n)`** reads only the next `n` characters.

```python
with open("students.txt", "r") as f:
    print(f.read(4))       # Ravi
    print(f.read(3))       # \nPr   (continues from where it stopped)
```

**`readline()`** reads one line at a time (including its `"\n"`).

```python
with open("students.txt", "r") as f:
    print(f.readline())     # Ravi\n
    print(f.readline())     # Priya\n
```

**`readlines()`** reads all lines into a list.

```python
with open("students.txt", "r") as f:
    lines = f.readlines()
    print(lines)            # ['Ravi\n', 'Priya\n', 'Aman\n']
```

### Looping Over a File (Best for Large Files)

A file object can be used directly in a `for` loop. It reads one line at a time, so even very large files do not fill up memory.

```python
with open("students.txt", "r") as f:
    for line in f:
        print(line.strip())      # strip() removes the trailing newline
# Ravi
# Priya
# Aman
```

### Comparison of Read Methods

| Method | Returns | Best for |
|---|---|---|
| `read()` | One string with the whole file | Small files |
| `read(n)` | The next `n` characters | Reading in chunks |
| `readline()` | One line | Reading line by line manually |
| `readlines()` | A list of all lines | When a list of lines is needed |
| `for line in f` | One line per iteration | Large files, memory-efficient |

### File Position: `tell()` and `seek()`

Python keeps track of the current position in a file.

```python
with open("students.txt", "r") as f:
    print(f.tell())          # 0     (at the start)
    f.read(4)
    print(f.tell())          # 4
    f.seek(0)                # jump back to the start
    print(f.readline())      # Ravi
```

### Example: Counting Lines, Words, and Characters

```python
lines = 0
words = 0
chars = 0

with open("students.txt", "r") as f:
    for line in f:
        lines += 1
        words += len(line.split())
        chars += len(line)

print("Lines:", lines)
print("Words:", words)
print("Characters:", chars)
```

### Example: Saving User Input to a File

```python
n = int(input("How many names? "))

with open("names.txt", "w") as f:
    for i in range(n):
        name = input("Enter name: ")
        f.write(name + "\n")

print("Saved.")
```

### Example: Searching for a Word in a File

```python
search = input("Enter word to search: ")
found = False

with open("students.txt", "r") as f:
    for number, line in enumerate(f, start=1):
        if search in line:
            print(f"Found on line {number}: {line.strip()}")
            found = True

if not found:
    print("Not found")
```

### Example: Copying a File

```python
with open("students.txt", "r") as src, open("backup.txt", "w") as dst:
    for line in src:
        dst.write(line)
```

Two files can be opened in a single `with` statement, separated by a comma.

### Example: Storing a Dictionary as Text

```python
marks = {"Ravi": 85, "Priya": 92, "Aman": 78}

with open("marks.txt", "w") as f:
    for name, score in marks.items():
        f.write(f"{name},{score}\n")

loaded = {}
with open("marks.txt", "r") as f:
    for line in f:
        name, score = line.strip().split(",")
        loaded[name] = int(score)

print(loaded)       # {'Ravi': 85, 'Priya': 92, 'Aman': 78}
```

---

## 4. Working with CSV Files

CSV (Comma-Separated Values) is a plain-text format for table-like data. Each line is a row, and values in a row are separated by commas. It is widely used to exchange data with spreadsheets (Excel, Google Sheets) and databases.

**Example `students.csv`:**

```
name,age,marks
Ravi,20,85
Priya,22,92
Aman,21,78
```

The first row is usually the **header** (column names).

### Why Use the `csv` Module Instead of `split(",")`?

Splitting on commas breaks when a value itself contains a comma or quotes, for example `"Sharma, Ravi"`. The `csv` module handles quoting and escaping correctly.

```python
import csv
```

### Writing CSV with `csv.writer`

Always open CSV files with `newline=""`, otherwise extra blank lines may appear between rows on Windows.

```python
import csv

with open("students.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["name", "age", "marks"])        # header
    writer.writerow(["Ravi", 20, 85])
    writer.writerow(["Priya", 22, 92])
    writer.writerow(["Aman", 21, 78])
```

**`writerows()`** writes many rows at once.

```python
rows = [
    ["Ravi", 20, 85],
    ["Priya", 22, 92],
    ["Aman", 21, 78]
]

with open("students.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["name", "age", "marks"])
    writer.writerows(rows)
```

### Reading CSV with `csv.reader`

Each row is returned as a **list of strings**.

```python
import csv

with open("students.csv", "r") as f:
    reader = csv.reader(f)
    for row in reader:
        print(row)

# ['name', 'age', 'marks']
# ['Ravi', '20', '85']
# ['Priya', '22', '92']
# ['Aman', '21', '78']
```

**Important:** every value read from a CSV is a **string**. Convert numbers explicitly.

```python
with open("students.csv", "r") as f:
    reader = csv.reader(f)
    next(reader)                          # skip the header row
    for row in reader:
        name = row[0]
        marks = int(row[2])               # convert to int
        print(name, marks + 5)
```

### Writing with `csv.DictWriter`

Writes dictionaries, using the keys as column names.

```python
import csv

students = [
    {"name": "Ravi", "age": 20, "marks": 85},
    {"name": "Priya", "age": 22, "marks": 92},
    {"name": "Aman", "age": 21, "marks": 78}
]

with open("students.csv", "w", newline="") as f:
    fields = ["name", "age", "marks"]
    writer = csv.DictWriter(f, fieldnames=fields)
    writer.writeheader()                  # writes the header row
    writer.writerows(students)
```

### Reading with `csv.DictReader`

Each row becomes a dictionary keyed by the header names, so values are accessed by column name instead of position.

```python
import csv

with open("students.csv", "r") as f:
    reader = csv.DictReader(f)
    for row in reader:
        print(row["name"], row["marks"])

# Ravi 85
# Priya 92
# Aman 78
```

### `reader` vs `DictReader`

| Feature | `csv.reader` | `csv.DictReader` |
|---|---|---|
| Each row is a | List | Dictionary |
| Access a value by | Position: `row[2]` | Column name: `row["marks"]` |
| Header row | Returned as an ordinary row | Used automatically as keys |
| Readability | Lower (depends on column order) | Higher |

### Appending to a CSV File

```python
with open("students.csv", "a", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["Neha", 20, 88])
```

### Using a Different Delimiter

CSV-style files sometimes use a tab, semicolon, or pipe instead of a comma.

```python
with open("data.tsv", "r") as f:
    reader = csv.reader(f, delimiter="\t")
    for row in reader:
        print(row)
```

### Example: Average Marks from a CSV File

```python
import csv

total = 0
count = 0

with open("students.csv", "r") as f:
    reader = csv.DictReader(f)
    for row in reader:
        total += int(row["marks"])
        count += 1

print("Average marks:", total / count)
```

### Example: Finding the Topper

```python
import csv

topper_name = ""
highest = -1

with open("students.csv", "r") as f:
    for row in csv.DictReader(f):
        marks = int(row["marks"])
        if marks > highest:
            highest = marks
            topper_name = row["name"]

print("Topper:", topper_name, "with", highest)
```

### Example: Filtering Rows into a New CSV File

```python
import csv

with open("students.csv", "r") as src, open("toppers.csv", "w", newline="") as dst:
    reader = csv.DictReader(src)
    writer = csv.DictWriter(dst, fieldnames=reader.fieldnames)
    writer.writeheader()
    for row in reader:
        if int(row["marks"]) >= 80:
            writer.writerow(row)
```

---

## 5. Exception Handling

### What is an Error?

Errors in a program fall into three broad types:

| Type | When it happens | Example |
|---|---|---|
| Syntax error | While Python reads the code, before it runs | Missing colon, unmatched bracket |
| Runtime error (exception) | While the program is running | Dividing by zero, opening a missing file |
| Logical error | Program runs but gives a wrong result | Using `+` instead of `*` |

```python
print("Hello"        # SyntaxError: '(' was never closed
```

```python
print(10 / 0)        # ZeroDivisionError: division by zero
```

### What is an Exception?

An **exception** is an error that occurs **while the program is running**. When an exception is not handled, Python stops the program immediately and prints a **traceback** describing what went wrong and where.

```python
a = 10
b = 0
print("Before")
print(a / b)
print("After")       # never runs

# Before
# Traceback (most recent call last):
#   File "demo.py", line 4, in <module>
#     print(a / b)
# ZeroDivisionError: division by zero
```

**Exception handling** is the technique of catching such errors so the program can respond gracefully (show a helpful message, retry, clean up) instead of crashing.

### Common Built-in Exceptions

| Exception | Raised when | Example |
|---|---|---|
| `ZeroDivisionError` | Dividing by zero | `10 / 0` |
| `ValueError` | Right type, but unsuitable value | `int("abc")` |
| `TypeError` | Operation on the wrong type | `"5" + 5` |
| `NameError` | A variable name does not exist | `print(xyz)` |
| `IndexError` | List index out of range | `[1, 2, 3][10]` |
| `KeyError` | Dictionary key does not exist | `{"a": 1}["b"]` |
| `AttributeError` | Object has no such attribute or method | `"hi".append("x")` |
| `FileNotFoundError` | File does not exist | `open("missing.txt")` |
| `PermissionError` | No permission to access a file | Writing to a protected file |
| `FileExistsError` | File already exists (with mode `"x"`) | `open("a.txt", "x")` twice |
| `ImportError` / `ModuleNotFoundError` | Module cannot be imported | `import nomodule` |
| `RecursionError` | Recursion goes too deep | Function with no base case |

```python
print(int("abc"))             # ValueError
print("5" + 5)                # TypeError
print([1, 2, 3][10])          # IndexError
print({"a": 1}["b"])          # KeyError
print(undefined_name)         # NameError
```

### Exception Hierarchy (Simplified)

Exceptions are organized as classes in a hierarchy, which is why a single `except` can catch a whole family of errors.

```
BaseException
 ├── KeyboardInterrupt
 ├── SystemExit
 └── Exception
      ├── ArithmeticError
      │    └── ZeroDivisionError
      ├── LookupError
      │    ├── IndexError
      │    └── KeyError
      ├── OSError
      │    ├── FileNotFoundError
      │    ├── FileExistsError
      │    └── PermissionError
      ├── ValueError
      ├── TypeError
      ├── NameError
      └── AttributeError
```

Most exceptions a program should handle inherit from `Exception`.

---

## 6. try-except Blocks

### Basic Syntax

```python
try:
    # code that might cause an exception
except ExceptionType:
    # code that runs if that exception occurs
```

### Simple Example

```python
try:
    result = 10 / 0
    print(result)
except ZeroDivisionError:
    print("Cannot divide by zero")

print("Program continues")

# Cannot divide by zero
# Program continues
```

### How It Works
1. Python runs the `try` block line by line.
2. If an exception occurs, the rest of the `try` block is **skipped** and Python looks for a matching `except`.
3. If a matching `except` exists, its code runs, and the program **continues normally** after the whole `try-except`.
4. If no `except` matches, the program crashes as usual.
5. If no exception occurs, the `except` block is skipped entirely.

### Example: Safe Number Input

```python
try:
    age = int(input("Enter your age: "))
    print("Next year you will be", age + 1)
except ValueError:
    print("Please enter a valid number")
```

### Getting the Exception Message: `as e`

```python
try:
    x = int("abc")
except ValueError as e:
    print("Error occurred:", e)

# Error occurred: invalid literal for int() with base 10: 'abc'
```

### The `else` Block

The `else` block runs **only if no exception occurred** in the `try` block. It keeps the "success" code separate from the code being guarded.

```python
try:
    num = int(input("Enter a number: "))
except ValueError:
    print("Invalid input")
else:
    print("You entered:", num)
```

### The `finally` Block

The `finally` block runs **always** — whether an exception occurred or not, and even if the exception was not caught. It is used for cleanup work.

```python
try:
    f = open("data.txt", "r")
    print(f.read())
except FileNotFoundError:
    print("File not found")
finally:
    print("Finished (this always runs)")
```

### Full Structure

```python
try:
    # risky code
except SomeError:
    # runs if SomeError occurs
else:
    # runs if NO exception occurred
finally:
    # runs ALWAYS
```

| Block | Runs when |
|---|---|
| `try` | Always (it is the start) |
| `except` | A matching exception occurs |
| `else` | The `try` block finishes with no exception |
| `finally` | Always, at the very end |

```python
def divide(a, b):
    try:
        result = a / b
    except ZeroDivisionError:
        print("Division by zero")
        return None
    else:
        print("Division successful")
        return result
    finally:
        print("Done")

print(divide(10, 2))
# Division successful
# Done
# 5.0

print(divide(10, 0))
# Division by zero
# Done
# None
```

Note that `finally` runs even when `return` is executed inside `try`, `except`, or `else`.

### Retrying Until Valid Input

Combining `try-except` with a `while` loop is a very common pattern.

```python
while True:
    try:
        number = int(input("Enter a number: "))
        break                          # leave the loop only if conversion worked
    except ValueError:
        print("That is not a number. Try again.")

print("You entered", number)
```

### Using `raise` to Trigger an Exception Yourself

A program can deliberately raise an exception using `raise`, which is useful for rejecting invalid values.

```python
def set_age(age):
    if age < 0:
        raise ValueError("Age cannot be negative")
    return age

try:
    set_age(-5)
except ValueError as e:
    print("Error:", e)          # Error: Age cannot be negative
```

### Re-raising an Exception

An `except` block can handle an exception partly (for example, log it) and then pass it along using a bare `raise`.

```python
try:
    x = 10 / 0
except ZeroDivisionError:
    print("Logging the error...")
    raise                        # raises the same exception again
```

### The `assert` Statement (Brief)

`assert` checks that a condition is true, and raises `AssertionError` if it is not. It is mainly used for debugging and sanity checks.

```python
age = -5
assert age >= 0, "Age must not be negative"
# AssertionError: Age must not be negative
```

### Common Mistakes with try-except

**1. Catching everything with a bare `except:`** hides real bugs and even catches `KeyboardInterrupt`.

```python
try:
    risky()
except:                  # avoid: catches everything, including mistakes in your own code
    print("Something went wrong")
```

Prefer a specific exception type. If a broad catch is truly needed, use `except Exception`.

**2. Putting too much code inside `try`.** Only wrap the lines that can actually fail, so the real source of an error stays clear.

**3. Silently ignoring errors with `pass`.** An empty `except` makes problems invisible, so at least print or log the error.

---

## 7. Multiple Exceptions

A single block of code can fail in several different ways. Python allows handling each separately, or several together.

### Multiple `except` Blocks

Each `except` handles a different exception type. Python checks them **from top to bottom** and runs the **first** one that matches.

```python
try:
    a = int(input("Enter first number: "))
    b = int(input("Enter second number: "))
    print("Result:", a / b)
except ValueError:
    print("Please enter whole numbers only")
except ZeroDivisionError:
    print("Second number cannot be zero")
```

| Input | Output |
|---|---|
| `10` and `2` | `Result: 5.0` |
| `10` and `abc` | `Please enter whole numbers only` |
| `10` and `0` | `Second number cannot be zero` |

### Catching Several Exceptions in One `except`

Group them in a tuple when the same response suits all of them.

```python
try:
    value = int(input("Enter a number: "))
    print(10 / value)
except (ValueError, ZeroDivisionError):
    print("Invalid input")
```

### Getting the Message with Several Types

```python
try:
    value = int(input("Enter a number: "))
    print(10 / value)
except (ValueError, ZeroDivisionError) as e:
    print("Error:", e)
```

### Order Matters: Specific Before General

Because the first matching `except` wins, a general exception placed first hides the specific ones after it.

```python
# Wrong order: the specific handler can never run
try:
    print(10 / 0)
except Exception:
    print("General error")
except ZeroDivisionError:          # never reached
    print("Division by zero")
```

```python
# Correct order
try:
    print(10 / 0)
except ZeroDivisionError:
    print("Division by zero")
except Exception:
    print("General error")
```

### Catching a Parent Exception Catches Its Children

Since `FileNotFoundError` and `PermissionError` are both kinds of `OSError`, one `except OSError` handles both.

```python
try:
    f = open("data.txt", "r")
except OSError as e:
    print("File problem:", e)
```

`LookupError` similarly covers both `IndexError` and `KeyError`.

```python
data = {"a": 1}
try:
    print(data["b"])
except LookupError:
    print("Key or index not found")
```

### Handling Different File Errors Differently

```python
try:
    with open("report.txt", "r") as f:
        print(f.read())
except FileNotFoundError:
    print("The file does not exist")
except PermissionError:
    print("You do not have permission to read this file")
except Exception as e:
    print("Unexpected error:", e)
```

### Nested try-except

A `try-except` can sit inside another one, when different steps need separate handling.

```python
try:
    n = int(input("Enter a number: "))
    try:
        print(100 / n)
    except ZeroDivisionError:
        print("Cannot divide by zero")
except ValueError:
    print("Not a valid number")
```

### Example: A Safe Calculator

```python
def calculate(a, op, b):
    try:
        a = float(a)
        b = float(b)
        if op == "+":
            return a + b
        elif op == "-":
            return a - b
        elif op == "*":
            return a * b
        elif op == "/":
            return a / b
        else:
            raise ValueError("Unknown operator")
    except ZeroDivisionError:
        return "Cannot divide by zero"
    except ValueError as e:
        return f"Invalid input: {e}"

print(calculate("10", "+", "5"))      # 15.0
print(calculate("10", "/", "0"))      # Cannot divide by zero
print(calculate("ten", "+", "5"))     # Invalid input: could not convert string to float: 'ten'
print(calculate("10", "%", "5"))      # Invalid input: Unknown operator
```

---

## 8. Custom Exceptions

Built-in exceptions cover common problems, but a program often has its **own rules** (for example, "marks must be between 0 and 100" or "insufficient balance"). A **custom exception** is a new exception class that you define, so errors can have meaningful names specific to your program.

Custom exceptions use the classes and inheritance covered in Unit 4: a custom exception is simply a class that inherits from `Exception`.

### Defining a Custom Exception

```python
class InvalidMarksError(Exception):
    pass
```

### Raising and Catching It

```python
class InvalidMarksError(Exception):
    pass

def set_marks(marks):
    if marks < 0 or marks > 100:
        raise InvalidMarksError("Marks must be between 0 and 100")
    return marks

try:
    set_marks(150)
except InvalidMarksError as e:
    print("Error:", e)

# Error: Marks must be between 0 and 100
```

### Custom Exception with Extra Data

Override `__init__` to attach extra information to the exception.

```python
class InsufficientBalanceError(Exception):
    def __init__(self, balance, amount):
        self.balance = balance
        self.amount = amount
        message = f"Cannot withdraw {amount}. Available balance is {balance}"
        super().__init__(message)

class BankAccount:
    def __init__(self, balance):
        self.balance = balance

    def withdraw(self, amount):
        if amount > self.balance:
            raise InsufficientBalanceError(self.balance, amount)
        self.balance -= amount
        return self.balance

acc = BankAccount(1000)

try:
    acc.withdraw(5000)
except InsufficientBalanceError as e:
    print(e)                          # Cannot withdraw 5000. Available balance is 1000
    print("Short by:", e.amount - e.balance)     # Short by: 4000
```

### A Base Exception for an Application

A common design is a single base exception for the whole program, with specific exceptions inheriting from it. A single `except` on the base class can then handle every error from that program.

```python
class StudentError(Exception):
    """Base class for all student-related errors"""
    pass

class InvalidAgeError(StudentError):
    pass

class InvalidMarksError(StudentError):
    pass

def add_student(name, age, marks):
    if age < 5 or age > 100:
        raise InvalidAgeError(f"Invalid age: {age}")
    if marks < 0 or marks > 100:
        raise InvalidMarksError(f"Invalid marks: {marks}")
    print(f"{name} added successfully")

for data in [("Ravi", 20, 85), ("Priya", 2, 90), ("Aman", 21, 120)]:
    try:
        add_student(*data)
    except InvalidAgeError as e:
        print("Age problem ->", e)
    except InvalidMarksError as e:
        print("Marks problem ->", e)

# Ravi added successfully
# Age problem -> Invalid age: 2
# Marks problem -> Invalid marks: 120
```

Catching `StudentError` alone would handle both specific errors together.

### Chaining Exceptions with `raise ... from`

When one exception causes another, `from` keeps the original cause visible in the traceback.

```python
class ConfigError(Exception):
    pass

def read_config(value):
    try:
        return int(value)
    except ValueError as e:
        raise ConfigError("Config value must be a number") from e

try:
    read_config("abc")
except ConfigError as e:
    print("Error:", e)
    print("Caused by:", e.__cause__)

# Error: Config value must be a number
# Caused by: invalid literal for int() with base 10: 'abc'
```

### Guidelines for Custom Exceptions
- Inherit from `Exception`, not from `BaseException`.
- Name them ending in `Error` (`InvalidMarksError`), following the built-in convention.
- Write a clear message that says what went wrong and what value caused it.
- Create custom exceptions only when a built-in one does not describe the problem well. For a plain bad value, `ValueError` is often enough.

---

## 9. Safe File Operations

Files can fail in many ways outside the program's control: the file may be missing, protected, already in use, corrupted, or the disk may be full. Safe file operations combine file handling with exception handling so the program survives these problems and never leaves data damaged.

### Rule 1: Always Use `with`

`with` guarantees the file is closed, even when an exception occurs inside the block.

```python
with open("data.txt", "r") as f:
    content = f.read()
```

### Rule 2: Handle the Errors You Expect

```python
try:
    with open("students.txt", "r") as f:
        for line in f:
            print(line.strip())
except FileNotFoundError:
    print("students.txt was not found")
except PermissionError:
    print("Permission denied for students.txt")
except OSError as e:
    print("Could not read the file:", e)
```

### Rule 3: Check Before You Act (When It Makes Sense)

```python
import os

if os.path.exists("students.txt"):
    with open("students.txt", "r") as f:
        print(f.read())
else:
    print("File does not exist")
```

Checking first is simple, but the file could still disappear between the check and the open. For critical code, use `try-except` as well (or instead).

### Rule 4: Choose the Mode Carefully

| Risk | Safer choice |
|---|---|
| Accidentally erasing an existing file with `"w"` | Use `"x"` to refuse overwriting, or `"a"` to add instead |
| Reading a file you do not mean to change | Open with `"r"` |

### Safe Creation with `"x"`

```python
try:
    with open("report.txt", "x") as f:
        f.write("Report v1")
except FileExistsError:
    print("report.txt already exists, not overwriting")
```

### Reading a File with a Default

```python
def read_file(filename, default=""):
    try:
        with open(filename, "r") as f:
            return f.read()
    except FileNotFoundError:
        return default

print(read_file("config.txt", "no config"))
```

### Safe Numeric Reading from a File

File contents are text, so conversions can fail on bad data. Handle bad lines individually so one bad line does not stop the whole file.

```python
total = 0
bad_lines = 0

try:
    with open("numbers.txt", "r") as f:
        for number, line in enumerate(f, start=1):
            try:
                total += int(line.strip())
            except ValueError:
                print(f"Skipping invalid line {number}: {line.strip()!r}")
                bad_lines += 1
except FileNotFoundError:
    print("numbers.txt not found")
else:
    print("Total:", total)
    print("Invalid lines:", bad_lines)
```

### Safe CSV Reading

```python
import csv

def load_students(filename):
    students = []
    try:
        with open(filename, "r", newline="") as f:
            for row in csv.DictReader(f):
                try:
                    students.append({"name": row["name"], "marks": int(row["marks"])})
                except (KeyError, ValueError):
                    print("Skipping bad row:", row)
    except FileNotFoundError:
        print(filename, "not found")
    return students

print(load_students("students.csv"))
```

### Safe Writing: Backup Before Overwriting

Before replacing a file, keep a copy so the old data can be recovered if something goes wrong.

```python
import os
import shutil

filename = "data.txt"

if os.path.exists(filename):
    shutil.copy(filename, filename + ".bak")      # create a backup copy

with open(filename, "w") as f:
    f.write("New content")
```

### Safe Writing: Write to a Temporary File, Then Replace

A crash in the middle of writing can leave a half-written, corrupted file. Writing to a temporary file first, and replacing the real file only after everything succeeds, avoids that.

```python
import os

filename = "data.txt"
temp_name = filename + ".tmp"

try:
    with open(temp_name, "w") as f:
        f.write("Line 1\n")
        f.write("Line 2\n")
    os.replace(temp_name, filename)          # swap in the finished file
except OSError as e:
    print("Write failed:", e)
    if os.path.exists(temp_name):
        os.remove(temp_name)                 # clean up the leftover temp file
```

### Cleaning Up with `finally` (When `with` Is Not Used)

If a file is opened without `with`, `finally` guarantees it still gets closed.

```python
f = None
try:
    f = open("data.txt", "r")
    print(f.read())
except FileNotFoundError:
    print("File not found")
finally:
    if f is not None:
        f.close()
        print("File closed")
```

### Validating Input Before Using It as a Filename

```python
import os

name = input("Enter file name: ").strip()

if name == "":
    print("File name cannot be empty")
elif os.path.exists(name):
    print("File already exists")
else:
    with open(name, "w") as f:
        f.write("Created safely")
    print("File created")
```

### Combining Everything: A Safe Contact Book

```python
import csv
import os

FILE = "contacts.csv"
FIELDS = ["name", "phone"]

class DuplicateContactError(Exception):
    pass

def load_contacts():
    contacts = []
    if not os.path.exists(FILE):
        return contacts
    try:
        with open(FILE, "r", newline="") as f:
            contacts = list(csv.DictReader(f))
    except (OSError, csv.Error) as e:
        print("Could not read contacts:", e)
    return contacts

def add_contact(name, phone):
    contacts = load_contacts()
    for c in contacts:
        if c["name"].lower() == name.lower():
            raise DuplicateContactError(f"{name} already exists")
    contacts.append({"name": name, "phone": phone})

    temp = FILE + ".tmp"
    try:
        with open(temp, "w", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=FIELDS)
            writer.writeheader()
            writer.writerows(contacts)
        os.replace(temp, FILE)
        print("Saved", name)
    except OSError as e:
        print("Could not save contact:", e)

try:
    add_contact("Ravi", "9876543210")
    add_contact("Priya", "9123456780")
    add_contact("ravi", "9000000000")
except DuplicateContactError as e:
    print("Error:", e)

# Saved Ravi
# Saved Priya
# Error: ravi already exists
```

### Safe File Operations Checklist

| Practice | Why |
|---|---|
| Use `with open(...)` | The file is always closed |
| Catch specific exceptions (`FileNotFoundError`, `PermissionError`) | Gives helpful messages and avoids hiding bugs |
| Use `newline=""` for CSV and specify `encoding` when needed | Avoids blank rows and character problems |
| Pick the mode deliberately (`"w"` erases, `"x"` protects, `"a"` adds) | Prevents accidental data loss |
| Convert and validate data read from files | File contents are always text and may be wrong |
| Back up or write to a temp file before replacing | Protects against corruption if a write fails |
| Never use a bare `except:` that silently passes | Hidden errors are the hardest to fix |

---

## Unit 5 Summary

- File handling lets a program store data permanently; the steps are open, read or write, and close, and `open(filename, mode)` returns a file object. The `with` statement is recommended because it closes the file automatically, even when an error occurs.
- File modes decide what is allowed: `"r"` reads, `"w"` writes and erases existing content, `"a"` appends, `"x"` creates only if the file does not exist, `"r+"`, `"w+"`, `"a+"` allow both reading and writing, and `b` switches to binary mode.
- Text files are written with `write()` and `writelines()` (neither adds newlines) and read with `read()`, `readline()`, `readlines()`, or a `for` loop over the file, which is the most memory-efficient; `tell()` and `seek()` track and move the file position.
- CSV files store table data as text; the `csv` module provides `reader`/`writer` (rows as lists) and `DictReader`/`DictWriter` (rows as dictionaries), files should be opened with `newline=""`, and every value read is a string that must be converted explicitly.
- An exception is a runtime error that stops the program unless handled; common ones include `ZeroDivisionError`, `ValueError`, `TypeError`, `IndexError`, `KeyError`, and `FileNotFoundError`, all organized in a class hierarchy under `Exception`.
- A `try-except` block catches exceptions so the program can continue; `else` runs only when no exception occurred, `finally` always runs for cleanup, `as e` gives the error message, and `raise` triggers an exception deliberately.
- Multiple exceptions can be handled with several `except` blocks (first match wins, so specific types go before general ones) or grouped in a tuple; catching a parent class such as `OSError` or `LookupError` also catches its children.
- Custom exceptions are classes inheriting from `Exception`, named ending in `Error`, and let a program report its own rules clearly; they can carry extra data and be organized under a common base exception, and `raise ... from` preserves the original cause.
- Safe file operations combine `with`, specific exception handling, careful mode choice, data validation, and techniques like backups and temporary-file replacement, so a program neither crashes nor corrupts data when a file operation fails.

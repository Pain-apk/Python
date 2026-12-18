# 🐍 Comprehensive Python Masterclass: Organized Notes

Welcome to the ultimate guide to Python! This document consolidates, organizes, and expands upon your existing snippets into a structured learning path.

---

## 📑 Table of Contents
1. [Variables & Primitive Data Types](#1-variables--primitive-data-types)
2. [Strings: Practical Operations](#2-strings-practical-operations)
3. [String Interpolation & Formatting](#3-string-interpolation--formatting)
4. [Collections: Lists, Tuples, Sets, & Dicts](#4-collections-lists-tuples-sets--dicts)
5. [Logic: Functions & Functional Tools](#5-logic-functions--functional-tools)
6. [Advanced: *args & **kwargs](#6-advanced-args--kwargs)

---

## 1. Variables & Primitive Data Types
Python is **dynamically typed**, meaning you don't need to declare types explicitly.

### The Foundation
| Type | Description | Example |
| :--- | :--- | :--- |
| **Integer (`int`)** | Whole numbers | `x = 10` |
| **Float (`float`)** | Decimal numbers | `y = 3.14` |
| **String (`str`)** | Sequence of characters | `name = "Aditya"` |
| **Boolean (`bool`)** | Logical states | `is_valid = True` |
| **Complex (`complex`)** | Numbers with real/imaginary parts | `z = 2 + 3j` |
| **NoneType** | Absence of value | `res = None` |

### Typecasting & Conversion
```python
# Convert to String
x = str(3) # "3"

# Convert to Integer
val = int("10") # 10
print(int(3.21)) # 3 (Truncates decimals)
print(int(True))  # 1
print(int(False)) # 0

# Convert to Complex
z = complex(2, 3) # 2+3j
```

---

## 2. Strings: Practical Operations
Strings are immutable sequences of characters.

### Indexing & Slicing
Python uses 0-based indexing.

```mermaid
graph LR
    A[P] --- B[y] --- C[t] --- D[h] --- E[o] --- F[n]
    A -.->|0| A
    B -.->|1| B
    F -.->|5| F
    F -.->|-1| F
    A -.->|-6| A
```

```python
mystring = "python is cool"

# Basic Slicing [start:stop:step]
print(mystring[0:5])   # "pytho"
print(mystring[::2])    # "pto sc" (Skips every 1)
print(mystring[::-1])   # "looc si nohtyp" (Reverse)
```

### Essential In-built Methods
| Method | Description |
| :--- | :--- |
| `.split(char)` | Splits into a list at the specified character. |
| `.upper()` / `.lower()` | Changes case. |
| `.capitalize()` | Capitalizes the first letter. |
| `.find(sub)` | Returns the index of a substring. |
| `.replace(old, new)`| Swaps characters/words. |

---

## 3. String Interpolation & Formatting
Three ways to inject variables into strings:

### A. f-Strings (Recommended ✅)
*Python 3.6+* - Fast and readable.
```python
name = "Aditya"
print(f"Hello, {name}!")

# Decimal Formatting
pi = 3.14159
print(f"Pi to 2 places: {pi:.2f}") # Output: 3.14
```

### B. `.format()` Method
Flexible and explicit.
```python
print("I like {} and {}.".format("Apples", "Oranges"))
print("I like {1} and {0}.".format("Apples", "Oranges")) # Indexed
```

### C. % Operator (Legacy)
```python
print("Hello %s" % name)
```

---

## 4. Collections: Lists, Tuples, Sets, & Dicts
The "Big Four" data structures in Python.

| Structure | Ordered? | Mutable? | Unique? | Syntax |
| :--- | :--- | :--- | :--- | :--- |
| **List** | Yes | Yes | No | `[a, b]` |
| **Tuple** | Yes | No | No | `(a, b)` |
| **Set** | No | Yes | Yes | `{a, b}` |
| **Dictionary** | Yes* | Yes | Yes (keys) | `{'k': 'v'}` |
*\*Dictionaries are ordered starting from Python 3.7+.*

---

## 5. Logic: Functions & Functional Tools

### Functional Programming
| Tool | Description |
| :--- | :--- |
| **Map** | Applies a function to every item in an iterable. |
| **Filter** | Filters items based on a condition (Boolean). |
| **Lambda** | Anonymous, one-liner functions. |

```python
# Map Example
nums = [1, 2, 3]
squared = list(map(lambda x: x**2, nums)) # [1, 4, 9]

# Filter Example
evens = list(filter(lambda x: x % 2 == 0, [1, 2, 3, 4])) # [2, 4]
```

---

## 6. Advanced: *args & **kwargs
Use these when you don't know how many arguments will be passed to a function.

### *args (Arbitrary Arguments)
Passes arguments as a **Tuple**.
```python
def add_all(*args):
    return sum(args)

print(add_all(1, 2, 3, 4)) # 10
```

### **kwargs (Keyword Arguments)
Passes arguments as a **Dictionary**.
```python
def user_info(**kwargs):
    for key, value in kwargs.items():
        print(f"{key}: {value}")

user_info(name="Aditya", role="Developer")
```

---

> [!TIP]
> **Pro Tip:** Use `enumerate()` when you need both the index and the value during a loop!
> ```python
> for index, value in enumerate(["a", "b"]):
>     print(index, value)
> ```

---
*Organized for your Python Journey*

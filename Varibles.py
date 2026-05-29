"""
🐍 MASTERING PYTHON VARIABLES & DATA TYPES
==========================================
Python is a dynamically typed language, meaning variables do not need an 
explicit declaration of type. This script covers the 9 core data types 
and the process of Typecasting (conversion).
"""

# -----------------------------------------------------------------------------
# 1. THE 9 CORE DATA TYPES
# -----------------------------------------------------------------------------

# [1] Integers (int): Whole numbers
age = 25
negative_num = -10

# [2] Float: Decimal numbers
price = 99.99
scientific_notation = 2.5e3  # 2500.0

# [3] Strings (str): Sequence of characters
name = "Aditya"

# [4] Boolean (bool): Logical True or False
is_python_fun = True

# [5] Lists (list): Ordered, mutable collection
skills = ["Python", "SQL", "Web Dev"]

# [6] Dictionaries (dict): Key-Value pairs
user_data = {"id": 1, "name": "Aditya"}

# [7] Tuples (tuple): Ordered, IMMUTABLE sequence
coordinates = (10.5, 20.0)

# [8] Sets (set): Unordered collection of UNIQUE objects
unique_ids = {101, 102, 103, 101} # Duplicates are auto-removed

# [9] NoneType: Represents the absence of a value (Null)
result = None

# -----------------------------------------------------------------------------
# 2. TYPECASTING (CONVERSION)
# -----------------------------------------------------------------------------
# Process of converting one data type to another.

print("--- Typecasting Examples ---")

# String to Integer
val_str = "100"
val_int = int(val_str)
print(f"String '{val_str}' converted to {val_int} type: {type(val_int)}")

# Integer to Float
x = float(10) # 10.0

# Boolean to Integer/Float
print(int(True))  # 1
print(int(False)) # 0

# Complex Numbers
# complex(real, imaginary)
c1 = complex(2, 3) # 2+3j
c2 = complex(5)    # 5+0j
print(f"Complex Number: {c1}")

# -----------------------------------------------------------------------------
# 3. DYNAMIC TYPING & MEMORY
# -----------------------------------------------------------------------------
# Variables in Python are pointers to objects in memory.
a = 10
print(f"Value of a: {a}, ID: {id(a)}")
a = "Ten" # Type changed dynamically
print(f"New Value of a: {a}, ID: {id(a)}")

# -----------------------------------------------------------------------------
# 4. USER INPUT & CASTING
# -----------------------------------------------------------------------------
# input() always returns a string. We must cast it for arithmetic.
# Example:
# val1 = int(input("Enter first number: "))
# val2 = int(input("Enter second number: "))
# print(f"Sum: {val1 + val2}")
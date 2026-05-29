"""
 MASTERING PYTHON STRINGS
==========================
Strings are immutable sequences of Unicode characters. This script 
demonstrates indexing, sophisticated slicing, and powerful string methods.
"""

# -----------------------------------------------------------------------------
# 1. INDEXING & SLICING
# -----------------------------------------------------------------------------
# Positive Index:  0   1   2   3   4   5
# String Sample:   P   y   t   h   o   n
# Negative Index: -6  -5  -4  -3  -2  -1

text = "Python is powerful"

# Basic Indexing
print(f"First character: {text[0]}")
print(f"Last character: {text[-1]}")

# Slicing [start : stop : step]
print(f"Slice (0 to 6): '{text[0:6]}'")     # Python
print(f"Skip every 2nd: '{text[::2]}'")      # Pto spwru
print(f"Reverse String: '{text[::-1]}'")     # lufrewop si nohtyP

# -----------------------------------------------------------------------------
# 2. STRING CONCATENATION & MULTIPLICATION
# -----------------------------------------------------------------------------
greeting = "Hello"
name = "Aditya"
msg = greeting + " " + name + "!" # Concatenation
banner = "-" * 20                 # Multiplication
print(banner)
print(msg)
print(banner)

# -----------------------------------------------------------------------------
# 3. BUILT-IN STRING METHODS
# -----------------------------------------------------------------------------
sample = "  python is amazing  "

print(f"Original: '{sample}'")
print(f"Handy Methods:")
print(f"  Upper:      {sample.upper()}")                    # Converts all characters to uppercase
print(f"  Lower:      {sample.lower()}")                    # Converts all characters to lowercase
print(f"  Strip:      '{sample.strip()}'")                  # Removes leading & trailing whitespace
print(f"  Capitalize: {sample.strip().capitalize()}")        # Removes whitespace and uppercases only the first letter
print(f"  Title Case: {sample.strip().title()}")             # Removes whitespace and uppercases first letter of every word
print(f"  Replace:    {sample.replace('amazing', 'awesome')}") # Replaces a substring with a new one
print(f"  Find 'is':  Index {sample.find('is')}")           # Returns the index where 'is' starts
print(f"  Split:      {sample.split()}")                    # Splits the string into a list of words

# -----------------------------------------------------------------------------
# 4. ESCAPE SEQUENCES
# -----------------------------------------------------------------------------
# \n -> New Line
# \t -> Tab
# \\ -> Backslash
# \" -> Double Quote
# \' -> Single Quote

print("Path: C:\\Users\\Desktop")
print("He said, \"Python is the best!\"")
print("Line 1\nLine 2\t(Tabbed)")

# -----------------------------------------------------------------------------
# 5. MULTILINE STRINGS (DOCSTRINGS)
# -----------------------------------------------------------------------------
multiline = """
This is a docstring or multiline string.
It preserves line breaks and is often
used for documentation.
"""
print(multiline)

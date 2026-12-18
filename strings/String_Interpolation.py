"""
 MASTERING STRING INTERPOLATION
================================
Interpolation is the process of putting values inside a string.
Python offers three primary ways to do this.
"""

name = "Aditya"
age = 22
pi = 3.14159265

# -----------------------------------------------------------------------------
# 1. F-STRINGS (Python 3.6+) - RECOMMENDED 
# -----------------------------------------------------------------------------
# Most readable, fastest, and allows expressions inside {}.
print(f"--- F-Strings ---")
print(f"My name is {name} and I am {age} years old.")
print(f"Next year I will be {age + 1}.") # Expressions

# Precision Formatting: {value : width . precision type}
# width (10): Total characters for the string (adds spaces if number is shorter)
# .precision (.4): Number of digits AFTER the decimal point
# type (f): Fixed-point decimal (floating point)
print(f"Pi to 2 decimal places: {pi:.2f}")
print(f"Pi with padding:        {pi:10.4f}") # Result: "    3.1416" (Total 10 chars)

# -----------------------------------------------------------------------------
# 2. THE .FORMAT() METHOD
# -----------------------------------------------------------------------------
# Highly flexible, useful for dynamic formatting.
print(f"\n--- .format() Method ---")

# Positional
print("The {2} {1} {0}".format("fox", "brown", "quick"))

# Indexed / Named
print("The {q} {b} {f}".format(f="fox", b="brown", q="quick"))

# Using variables
print("User: {uname}, Age: {uage}".format(uname=name, uage=age))

# -----------------------------------------------------------------------------
# 3. PERCENTAGE (%) OPERATOR (Legacy)
# -----------------------------------------------------------------------------
# Old style, similar to C printf.
# %s -> String
# %d -> Integer
# %f -> Float
print(f"\n--- % Operator ---")
print("Hello %s, your age is %d." % (name, age))
print("Pi is approximately %.3f" % pi)

# -----------------------------------------------------------------------------
# SUMMARY TABLE
# -----------------------------------------------------------------------------
# Approach    | Complexity | Performance | Cleanliness
# ------------|------------|-------------|------------
# % Operator  | Medium     | Average     | Low
# .format()   | High       | Good        | Medium
# f-Strings   | Low        | Best        | High

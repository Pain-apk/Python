"""
🚀 FUNCTIONAL PROGRAMMING IN PYTHON
===================================
Lambda expressions, Map, and Filter allow for writing concise, powerful, 
and readable code. These are often used in data processing.
"""

# -----------------------------------------------------------------------------
# 1. LAMBDA EXPRESSIONS (Anonymous Functions)
# -----------------------------------------------------------------------------
# Syntax: lambda arguments : expression
# Lambdas are one-line functions without a name.

square = lambda n: n**2
print(f"Square of 5: {square(5)}")

add = lambda a, b: a + b
print(f"Sum of 10 + 20: {add(10, 20)}")

# -----------------------------------------------------------------------------
# 2. THE MAP FUNCTION
# -----------------------------------------------------------------------------
# Applies a given function to each item in an iterable.
# map(function, iterable)

nums = [1, 2, 3, 4, 5]

# Using a standard function
def cube(x): return x**3
cubes = list(map(cube, nums))                        # Returns [1, 8, 27, 64, 125]
print(f"Cubes: {cubes}")

# Using a lambda (Cleaner)
power_of_two = list(map(lambda n: 2**n, nums))      # Returns [2, 4, 8, 16, 32]
print(f"Powers of 2: {power_of_two}")

# -----------------------------------------------------------------------------
# 3. THE FILTER FUNCTION
# -----------------------------------------------------------------------------
# Filters elements that satisfy a condition (return True).
# filter(function_returning_bool, iterable)

numbers = range(1, 11)

# Filter even numbers
evens = list(filter(lambda x: x % 2 == 0, numbers))  # Keeps [2, 4, 6, 8, 10]
print(f"Evens: {evens}")

# Filter words longer than 3 letters
words = ["cat", "apple", "dog", "python"]
long_words = list(filter(lambda w: len(w) > 3, words)) # Keeps ["apple", "python"]
print(f"Long words: {long_words}")

# -----------------------------------------------------------------------------
# 4. PRACTICAL WORKFLOW
# -----------------------------------------------------------------------------
# Combining Map and Filter
# Problem: Take odd numbers from a list and square them.

init_list = [1, 2, 3, 4, 5, 6]
# Process: Filter [1, 3, 5] -> Map [1, 9, 25]
result = list(map(lambda x: x**2, filter(lambda x: x % 2 != 0, init_list)))
print(f"Squared Odds: {result}")

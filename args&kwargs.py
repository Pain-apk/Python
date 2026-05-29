"""
📦 MASTERING *ARGS & **KWARGS
=============================
Flexibility in function parameters allows you to pass as many arguments 
as you need.
"""

# -----------------------------------------------------------------------------
# 1. *ARGS (Positional Arguments)
# -----------------------------------------------------------------------------
# Inside the function, 'args' is treated as a TUPLE.
# Use this when you don't know how many values will be passed.

def multi_sum(*args):
    """Adds any number of integers."""
    print(f"Received Tuple: {args}")                 # args is a TUPLE (e.g., (1, 10, 100))
    return sum(args)

print(f"Total: {multi_sum(1, 10, 100)}")

# -----------------------------------------------------------------------------
# 2. **KWARGS (Keyword Arguments)
# -----------------------------------------------------------------------------
# Inside the function, 'kwargs' is treated as a DICTIONARY.
# Use this for named parameters.

def profile(**kwargs):
    """Prints user metadata."""
    print(f"Received Dictionary: {kwargs}")          # kwargs is a DICTIONARY (e.g., {'name': 'Aditya', ...})
    for key, val in kwargs.items():
        print(f"  {key.capitalize()}: {val}")

profile(name="Aditya", level="Senior", region="India")

# -----------------------------------------------------------------------------
# 3. COMBINING ARGUMENTS
# -----------------------------------------------------------------------------
# The order MUST be: 1. Positional, 2. *args, 3. Keyword, 4. **kwargs

def master_func(fixed, *args, default="empty", **kwargs):
    print(f"\n--- Master Func Execution ---")
    print(f"Fixed:   {fixed}")
    print(f"Args:    {args}")
    print(f"Default: {default}")
    print(f"Kwargs:  {kwargs}")

master_func("Project-A", 1, 2, 3, status="In Progress", Priority="High")

# -----------------------------------------------------------------------------
# 4. UNPACKING OPERATORS
# -----------------------------------------------------------------------------
# You can also use * and ** to unpack lists/dicts into function calls.

my_list = [5, 10, 15]
my_dict = {"a": 1, "b": 2}

def demo(x, y, z): return x + y + z
print(f"\nUnpacked List Result: {demo(*my_list)}")

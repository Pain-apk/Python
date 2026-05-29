"""
📂 MASTERING DATA STRUCTURES
============================
Python's built-in collections are optimized for different use cases. 
Understanding Mutability and Order is key.
"""

# -----------------------------------------------------------------------------
# 1. LISTS: Ordered & Mutable
# -----------------------------------------------------------------------------
# Best for: Lists of items that might change or need to keep order.
my_list = ["Alpha", "Beta", "Gamma"]
my_list.append("Delta")
my_list[0] = "Omega" # Mutable
print(f"List: {my_list}")

# -----------------------------------------------------------------------------
# 2. DICTIONARIES: Key-Value Pairs
# -----------------------------------------------------------------------------
# Best for: Fast lookups (Hash map) and structured data.
my_dict = {"id": 101, "name": "Aditya"}
print(f"Name from Dict: {my_dict['name']}")

# -----------------------------------------------------------------------------
# 3. TUPLES: Ordered & IMMUTABLE
# -----------------------------------------------------------------------------
# Best for: Data that shouldn't change (Constants, geographic points).
# Benefits: Memory efficient and safe from accidental modification.
my_tuple = (1, 2, 3)
# my_tuple[0] = 100 # THIS WOULD ERROR

# -----------------------------------------------------------------------------
# 4. SETS: Unordered & UNIQUE
# -----------------------------------------------------------------------------
# Best for: Deduplication and high-speed membership testing.
my_set = {1, 2, 2, 3, 3, 3}
print(f"Set (Unique): {my_set}") # Output: {1, 2, 3}

# -----------------------------------------------------------------------------
# 5. CORE COMPARISON
# -----------------------------------------------------------------------------
# Feature      | List    | Tuple   | Set     | Dictionary
# -------------|---------|---------|---------|-----------
# Ordered?     | Yes     | Yes     | No      | Yes (3.7+)
# Mutable?     | Yes     | No      | Yes     | Yes
# Unique only? | No      | No      | Yes     | Yes (Keys)
# Syntax       | []      | ()      | {}      | {k:v}

# -----------------------------------------------------------------------------
# 6. SPECIAL TYPES
# -----------------------------------------------------------------------------
# None: Represents Null
database_connection = None 

# Boolean: True/False logic
status = True

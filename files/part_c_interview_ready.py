"""
Day 7 PM Take-Home Assignment — Part C
Interview Ready: Conceptual, Coding & Debug
IIT Gandhinagar · PG Diploma AI-ML
"""

# ─────────────────────────────────────────────────────────────
# Q1: Data Types Deep Dive — Explain EACH output before running
# ─────────────────────────────────────────────────────────────
#
# print(type(True))
#   → <class 'bool'>
#   True is a bool literal; type() returns its class.
#
# print(isinstance(True, int))
#   → True
#   In Python, bool is a subclass of int. True IS an int (value 1).
#
# print(True + True + False)
#   → 2
#   True = 1, False = 0 in arithmetic.  1 + 1 + 0 = 2.
#
# print(int(3.99))
#   → 3
#   int() truncates (floors toward zero), it does NOT round.
#
# print(bool("False"))
#   → True
#   Any non-empty string is truthy, even the string "False".
#
# print(bool(""))
#   → False
#   An empty string is the only str that is falsy.
#
# print(0.1 + 0.2 == 0.3)
#   → False
#   IEEE 754 floating-point: 0.1 + 0.2 = 0.30000000000000004,
#   which is NOT equal to the float 0.3.
#
# print("5" + "3")
#   → 53
#   String concatenation (not addition). "5" + "3" = "53".
#
# print(5 + 3)
#   → 8
#   Integer addition.

print("=" * 50)
print("Q1 — Verification run:")
print("=" * 50)
print(type(True))               # <class 'bool'>
print(isinstance(True, int))    # True
print(True + True + False)      # 2
print(int(3.99))                # 3
print(bool("False"))            # True
print(bool(""))                 # False
print(0.1 + 0.2 == 0.3)        # False
print("5" + "3")                # 53
print(5 + 3)                    # 8


# ─────────────────────────────────────────────────────────────
# Q2: Type Analyzer Function
# ─────────────────────────────────────────────────────────────

def analyze_value(value) -> str:
    """
    Analyze any Python value and return a formatted description.

    Returns a string containing:
    - The value itself
    - Its type name
    - Its truthiness (True or False)
    - Its length if the type supports len(), otherwise 'N/A'

    Args:
        value: Any Python object.

    Returns:
        A formatted string like:
        "Value: 42 | Type: int | Truthy: True | Length: N/A"
    """
    value_type = type(value).__name__
    is_truthy = bool(value)

    try:
        length = len(value)
        length_str = str(length)
    except TypeError:
        length_str = "N/A"

    return f"Value: {value} | Type: {value_type} | Truthy: {is_truthy} | Length: {length_str}"


print("\n" + "=" * 50)
print("Q2 — analyze_value() tests:")
print("=" * 50)
print(analyze_value(42))           # Value: 42 | Type: int | Truthy: True | Length: N/A
print(analyze_value(""))           # Value:  | Type: str | Truthy: False | Length: 0
print(analyze_value([1, 2, 3]))    # Value: [1, 2, 3] | Type: list | Truthy: True | Length: 3
print(analyze_value(0))            # Value: 0 | Type: int | Truthy: False | Length: N/A
print(analyze_value(None))         # Value: None | Type: NoneType | Truthy: False | Length: N/A
print(analyze_value((1, 2)))       # Value: (1, 2) | Type: tuple | Truthy: True | Length: 2
print(analyze_value({"a": 1}))     # Value: {'a': 1} | Type: dict | Truthy: True | Length: 1


# ─────────────────────────────────────────────────────────────
# Q3: Debug — 4 Bugs Found & Fixed
# ─────────────────────────────────────────────────────────────
#
# ORIGINAL BUGGY CODE:
# --------------------
# name = input("Name: ")
# age = input("Age: ")           ← BUG 1: input() returns str, age is "18" not 18
#
# if age >= 18:                  ← BUG 2: comparing str to int raises TypeError
#     status = "Adult"
# else:
#     status = "Minor"
#
# print(f"name is {age} years old and is a {status}")
#                                ← BUG 3: uses literal "name" instead of variable {name}
#
# print(f"In 5 years: {age + 5}")
#                                ← BUG 4: can't add str + int; age must be int
#
# score = 85.5
# print(f"Score: {score:.0}")    ← BUG 5 (bonus): invalid format spec, must be {score:.0f}
#
# FIXES APPLIED:
# 1. Cast age to int:  age = int(input("Age: "))
# 2. Comparison now works after fix 1
# 3. Use {name} instead of "name" in the f-string
# 4. age is already int after fix 1, so age + 5 works
# 5. Use {score:.0f} for valid zero-decimal float formatting

print("\n" + "=" * 50)
print("Q3 — Fixed code (demo with hard-coded values):")
print("=" * 50)

# Using hard-coded values here so the script is non-interactive for demo;
# in real usage, replace the assignments with the input() calls below.

# name = input("Name: ")
# age = int(input("Age: "))   # FIX 1 & 2: cast to int

name = "Ravi"      # demo value
age = int("17")    # FIX 1: input returns str, must cast to int

if age >= 18:      # FIX 2: comparison now valid (int vs int)
    status = "Adult"
else:
    status = "Minor"

print(f"{name} is {age} years old and is a {status}")   # FIX 3: {name} not "name"
print(f"In 5 years: {age + 5}")                          # FIX 4: works because age is int

score = 85.5
print(f"Score: {score:.0f}")   # FIX 5: .0f is valid; .0 alone is not

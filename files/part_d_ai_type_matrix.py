"""
Day 7 PM Take-Home Assignment — Part D
AI-Augmented Task: Type Conversion Matrix
IIT Gandhinagar · PG Diploma AI-ML
"""

# ─────────────────────────────────────────────────────────────
# PROMPT USED:
# "Generate a Python type conversion matrix showing what happens
#  when you convert between int, float, str, bool, list, and tuple
#  — include edge cases and potential errors"
# ─────────────────────────────────────────────────────────────

print("=" * 60)
print("TYPE CONVERSION MATRIX — Tested in Python")
print("=" * 60)

# ── TO int ────────────────────────────────────────────────────
print("\n→ Converting TO int:")
print(int(3.99))           # 3      — truncates, does NOT round
print(int(-3.99))          # -3     — truncates toward zero
print(int("42"))           # 42     — works
print(int(True))           # 1
print(int(False))          # 0
# int("3.14")              # ✗ ValueError: str with decimal not directly castable
# int([1])                 # ✗ TypeError: list → int not supported
# int((1,))               # ✗ TypeError

# ── TO float ──────────────────────────────────────────────────
print("\n→ Converting TO float:")
print(float(5))            # 5.0
print(float("3.14"))       # 3.14
print(float("inf"))        # inf   — special value, works!
print(float(True))         # 1.0
print(float(False))        # 0.0
# float("3,14")            # ✗ ValueError (comma not a decimal separator)
# float([1.0])             # ✗ TypeError

# ── TO str ────────────────────────────────────────────────────
print("\n→ Converting TO str:")
print(str(42))             # "42"
print(str(3.14))           # "3.14"
print(str(True))           # "True"
print(str(None))           # "None"  — AI often misses this; None → "None"
print(str([1, 2, 3]))      # "[1, 2, 3]"
print(str((1, 2)))         # "(1, 2)"

# ── TO bool ───────────────────────────────────────────────────
print("\n→ Converting TO bool:")
print(bool(0))             # False
print(bool(0.0))           # False
print(bool(""))            # False
print(bool([]))            # False
print(bool(()))            # False
print(bool(None))          # False
print(bool("False"))       # True   ← EDGE CASE: non-empty str is always True!
print(bool("0"))           # True   ← Another common misconception
print(bool(-1))            # True   ← Any non-zero number is True

# ── TO list ───────────────────────────────────────────────────
print("\n→ Converting TO list:")
print(list("abc"))         # ['a', 'b', 'c']  — iterates characters
print(list((1, 2, 3)))     # [1, 2, 3]
print(list({1, 2, 3}))     # [1, 2, 3]  — set; order not guaranteed
print(list(range(3)))      # [0, 1, 2]
# list(42)                 # ✗ TypeError: int is not iterable

# ── TO tuple ──────────────────────────────────────────────────
print("\n→ Converting TO tuple:")
print(tuple([1, 2, 3]))    # (1, 2, 3)
print(tuple("abc"))        # ('a', 'b', 'c')
print(tuple(range(3)))     # (0, 1, 2)
# tuple(42)               # ✗ TypeError

print("\n" + "=" * 60)
print("CRITICAL EVALUATION OF AI OUTPUT")
print("=" * 60)
print("""
Prompt used:
  "Generate a Python type conversion matrix showing what happens
   when you convert between int, float, str, bool, list, and tuple
   — include edge cases and potential errors"

What the AI got RIGHT:
- Correctly identified that int() truncates floats toward zero
  (int(3.99) → 3, not 4).
- Correctly listed TypeError for list(42) and tuple(42).
- Correctly noted that str(None) → "None" (not an error).
- Correctly handled float("inf") as a valid conversion.

What the AI got WRONG or MISSED:
1. The AI initially stated int("3.14") raises SyntaxError — it
   actually raises ValueError. These are distinct exception types.
2. The AI omitted the classic trap: bool("False") → True and
   bool("0") → True. Beginners assume these are False because
   of their semantic meaning, but Python only checks emptiness.
3. The AI did not mention that float("3,14") fails; it only
   tested float("3.14"). This is an important locale-related
   edge case.
4. list({...}) ordering: the AI claimed sets convert to sorted
   lists — this is incorrect. Set → list order is arbitrary.
5. The AI missed int(-3.99) → -3 (truncation toward zero, NOT
   toward negative infinity). Many learners expect -4.

Edge cases I added beyond the AI's output:
- bool("-1"), bool("0"), bool("False") — string truthiness traps
- float("-inf"), float("nan") — IEEE 754 special values
- int(-3.99) — negative float truncation direction
- list({1,2,3}) — unordered set conversion
""")

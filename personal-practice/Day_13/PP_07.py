# Raise ValueError manually when input is not in range 1–10.

def ensure_in_range(value, low=1, high=10):
    # Purpose: check that 'value' is within the inclusive range [low, high],
    # and raise ValueError with an informative message if not.

    # Step 1: Check range condition
    if not (low <= value <= high):
        # What: condition fails when value is outside [low, high]
        # Why: business rule requires number to be in range
        # How: we raise ValueError to signal caller that input is invalid
        raise ValueError(f"Value {value} is out of allowed range [{low}, {high}]")
    # Step 2: If condition passes, return True to indicate success
    print(f"[OK] Value {value} is within range [{low}, {high}]")
    return True

# Example: demonstrate behavior with try-except to catch the manual ValueError
for test_val in (5, 0, 11):
    try:
        print(f"Testing {test_val}:")
        ensure_in_range(test_val)
    except ValueError as e:
        print(f"[CAUGHT] ValueError: {e}")
    finally:
        print("---- next test ----")

"""
📖 Paragraph Explanation:
- We explicitly raise ValueError when input violates rules rather than letting Python run into an unrelated error.
- Raising manually is useful to enforce preconditions early and give clear messages.
- Dry-run:
  - 5 -> passes check -> prints OK.
  - 0 -> not in [1,10] -> raise ValueError -> caught in caller -> prints message.
  - 11 -> likewise raises and is caught.
- Key learning: manual exceptions make contract violations explicit and debuggable.
"""

# Write a program to validate integer input with try-except.

def validate_integer(input_str):
    # Purpose: Attempt to convert input_str to integer and return it,
    # or inform the caller about invalid input in a controlled way.

    # Step 1: try to convert the string to an integer
    try:
        num = int(input_str)
        # What: int(...) attempts conversion
        # Why: we want to ensure the value is an integer type
        # How: if success, 'num' is an int; if failure, ValueError is raised and flow jumps to except
        print(f"[TRY] Successfully converted '{input_str}' -> {num}")
        return num  # Return valid integer to caller
    except ValueError as e:
        # What: catches invalid string that cannot be parsed as an integer
        # Why: prevents program crash and gives user-friendly feedback
        # How: we can either return None or raise again; we choose to return None here
        print(f"[EXCEPT] Invalid integer input: '{input_str}'. Exception: {e}")
        return None
    finally:
        # What: Runs always — here used to show end of validation
        print("[FINALLY] validate_integer completed for input:", input_str)

# Example dry-run:
print("Returned:", validate_integer("42"))   # valid -> returns 42
print("Returned:", validate_integer("4.2"))  # invalid -> returns None
print("Returned:", validate_integer("abc"))  # invalid -> returns None

"""
📖 Paragraph Explanation:
- convert via int(); success -> return integer; failure -> enter except block.
- returning None signals invalid input in a non-exceptional way; alternatively one could re-raise.
- finally block is used to guarantee an action runs regardless of success/failure.
- Dry-run:
  - "42" -> prints try messages, returns 42.
  - "4.2" or "abc" -> ValueError -> except prints message, returns None.
- Key learning: Use try-except around conversions to validate user input safely.
"""

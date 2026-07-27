# Demonstrate else block in exception handling.

def divide_with_else(numerator, denominator):
    # Purpose: Show when else executes: only when try block raises no exception.
    #
    # We pass actual numeric arguments here (not strings) so ValueError is not expected.
    try:
        print(f"[TRY] Attempting division: {numerator} / {denominator}")
        result = numerator / denominator
        # Danger: if denominator==0, ZeroDivisionError will be raised and we won't reach next lines.
    except ZeroDivisionError as e:
        # Handles division-by-zero specific case
        print(f"[EXCEPT] ZeroDivisionError: cannot divide by zero -> {e}")
    else:
        # Runs only when try ended successfully (no exceptions)
        # Safe to use 'result' here because it was created in try without error
        print(f"[ELSE] Division succeeded, result = {result}")
    finally:
        # Always runs for final logging/cleanup
        print("[FINALLY] divide_with_else finished.")
    print("---- end of call ----\n")

# Example dry-run calls:
divide_with_else(20, 4)  # succeeds -> else executes
divide_with_else(20, 0)  # causes ZeroDivisionError -> except executes, else skipped

"""
📖 Paragraph Explanation:
- try: perform risky operation (division).
- except: handles specific failure (ZeroDivisionError).
- else: executes only when try had no exceptions — ideal for code that should not run if an error occurred.
- finally: always executes for cleanup/logging.
- Dry-run:
  - 20/4 -> prints TRY, computes result, enters ELSE and prints result, then FINALLY.
  - 20/0 -> prints TRY, ZeroDivisionError thrown, except prints message, else skipped, finally prints.
- Key learning: use else to separate success path code from exception handling.
"""

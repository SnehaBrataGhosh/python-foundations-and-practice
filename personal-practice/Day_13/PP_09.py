# Create a nested try-except block example.

def nested_example(num_str, denom_str):
    # Purpose: show nested try-except structure separating parsing errors from arithmetic errors
    # Outer try handles parsing errors (ValueError), inner try handles division errors (ZeroDivisionError).

    try:
        print(f"[OUTER TRY] Converting inputs '{num_str}' and '{denom_str}' to integers...")
        numerator = int(num_str)   # May raise ValueError if not numeric
        denominator = int(denom_str)  # May raise ValueError
        print(f"[OUTER TRY] Converted: numerator={numerator}, denominator={denominator}")

        # Inner try: perform division; handle division-specific errors separately
        try:
            print(f"[INNER TRY] Attempting division: {numerator} / {denominator}")
            result = numerator / denominator  # May raise ZeroDivisionError
            print(f"[INNER TRY] Division result: {result}")
        except ZeroDivisionError as zde:
            # Handle division by zero specifically
            print(f"[INNER EXCEPT] ZeroDivisionError: {zde}")
        else:
            # If inner try succeeds, optionally do more work with 'result'
            print(f"[INNER ELSE] Safe to use result here: {result}")
    except ValueError as ve:
        # Outer except handles invalid integer conversions
        print(f"[OUTER EXCEPT] ValueError while converting inputs: {ve}")
    finally:
        print("[FINALLY] nested_example finished for inputs:", num_str, denom_str)
    print("---- end of nested_example call ----\n")

# Dry-run calls demonstrating combinations:
nested_example("10", "2")    # Normal path: conversion OK, division OK
nested_example("10", "0")    # Conversion OK, division by zero handled by inner except
nested_example("ten", "2")   # Conversion fails at outer try, handled by outer except

"""
📖 Paragraph Explanation:
- Outer try covers parsing steps (int conversions). If parsing fails, ValueError is raised and outer except handles it.
- Inner try isolates division step so we can handle arithmetic errors separately (ZeroDivisionError).
- This separation avoids conflating different error types and allows specific recovery strategies.
- Dry-run:
  - ("10","2"): outer converts, inner divides -> prints result and inner else.
  - ("10","0"): outer converts, inner catches ZeroDivisionError.
  - ("ten","2"): outer catches ValueError before reaching division.
- Key learning: nested try-except patterns allow granular control over different failure points.
"""

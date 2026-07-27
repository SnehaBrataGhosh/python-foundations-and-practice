# Show how to catch multiple exceptions (ValueError, ZeroDivisionError).

def process_and_divide(input_str):
    # Purpose: convert input_str to int and divide 100 by that integer,
    # handling both ValueError (bad conversion) and ZeroDivisionError (division by zero).
    #
    # We accept input_str as a parameter so we can demonstrate multiple dry-run scenarios
    # without requiring interactive input().

    # Step 1: Start the try block where we do two risky operations:
    #   a) int(...) conversion — may raise ValueError
    #   b) division 100 / x — may raise ZeroDivisionError
    try:
        # What: convert the string to integer
        x = int(input_str)
        # Why: we need a numeric value to perform division
        # How it affects variables: if conversion succeeds, x becomes an int with that value;
        # if conversion fails, Python raises ValueError and jumps to except block.

        print(f"[TRY] Converted input '{input_str}' -> x = {x}")

        # What: perform division
        result = 100 / x
        # Why: demonstration of arithmetic that may fail for x==0
        # How it affects variables: result will hold a float when successful;
        # if x == 0, ZeroDivisionError is raised and control jumps to except.

        print(f"[TRY] Division performed: 100 / {x} = {result}")
    # Step 2: Catch either ValueError or ZeroDivisionError here
    except (ValueError, ZeroDivisionError) as e:
        # What: this except catches either of the two exception types
        # Why: both are plausible in the try block; grouping keeps related handling together
        # How it affects variables: 'e' is the exception instance; no result variable created
        print(f"[EXCEPT] Caught exception: {type(e).__name__} -> {e}")
    else:
        # What: executes only if try block completed without raising any exceptions
        # Why: we may want to run code that should only happen when all went well
        # How it affects variables: can safely use x and result here
        print(f"[ELSE] Safe result: {result}")
    finally:
        # What: always executes no matter what
        # Why: cleanup or guaranteed messaging
        print("[FINALLY] process_and_divide finished for input:", input_str)
    print("---- end of call ----\n")

# Example dry-run calls showing different behaviors:
process_and_divide("10")   # valid integer, not zero -> success path
process_and_divide("0")    # valid integer zero -> ZeroDivisionError path
process_and_divide("abc")  # invalid integer -> ValueError path

"""
📖 Paragraph Explanation:
- Line-by-line:
  1. We attempt int(input_str); this can raise ValueError if input_str isn't numeric.
  2. If conversion succeeds, we perform 100 / x; this can raise ZeroDivisionError when x == 0.
  3. The except clause lists both exceptions in a tuple, so either exception is caught here.
  4. The else clause runs only when no exception occurred — safe place to use result.
  5. finally always runs; useful to guarantee actions like logging or releasing resources.
- Dry-run summary:
  - input "10": conversion OK (x=10), division OK (result=10.0) → else -> prints Safe result.
  - input "0": conversion OK (x=0), division raises ZeroDivisionError → except prints error.
  - input "abc": conversion fails → except prints ValueError.
- Key learning: grouping exceptions is convenient; else/finally give structured control over successful vs. cleanup actions.
"""

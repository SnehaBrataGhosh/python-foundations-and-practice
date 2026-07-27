# Show how exception propagation works inside a function.

def divide_propagating(a, b):
    # Purpose: Demonstrate that exceptions raised in a function propagate to the caller
    # unless handled inside the function.
    # We intentionally do not catch ZeroDivisionError here.
    print(f"[FUNC] About to compute {a} / {b}")
    result = a / b  # If b == 0, ZeroDivisionError is raised here and will propagate up
    print(f"[FUNC] Computation succeeded: {result}")
    return result

# Caller demonstrates catching propagated exception
try:
    print("[CALLER] Calling divide_propagating(10, 2)")
    print("Returned:", divide_propagating(10, 2))  # Works, prints and returns 5.0

    print("[CALLER] Calling divide_propagating(10, 0)")
    print("Returned:", divide_propagating(10, 0))  # Will raise ZeroDivisionError inside function
except ZeroDivisionError as e:
    # This except runs because the exception from inside divide_propagating propagated out
    print("[CALLER EXCEPT] Caught propagated ZeroDivisionError:", e)
finally:
    print("[CALLER FINALLY] Done testing propagation.")

"""
📖 Paragraph Explanation:
- When divide_propagating performs a / b and b == 0, Python raises ZeroDivisionError inside the function.
- Because the function does not catch it, the exception bubbles up (propagates) to the caller.
- The caller's try-except can catch that propagated exception and handle it centrally.
- Dry-run:
  - divide_propagating(10,2): prints FUNC messages, returns 5.0, caller prints it.
  - divide_propagating(10,0): ZeroDivisionError raised in function, caller's except catches it.
- Key learning: Decide whether to handle exceptions inside the function (local handling) or let them propagate so the caller can decide how to handle them (centralized handling).
"""

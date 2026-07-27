# Write a program to handle dictionary key error.

def safe_get_role(person_dict, key="role"):
    # Purpose: Try to read person_dict[key], but handle missing key gracefully.
    # This demonstrates how KeyError arises and how to catch it.

    # Step 1: Try to access the dictionary key
    try:
        print(f"[TRY] Accessing key '{key}' in dictionary...")
        value = person_dict[key]
        # If key exists: assignment succeeds and 'value' holds the data
        print(f"[TRY] Found value: {value}")
        return value
    except KeyError as e:
        # If key does not exist: KeyError is raised and caught here
        print(f"[EXCEPT] KeyError: The key {e} is not present in the dictionary.")
        # We could return a default value or re-raise; here we return None to show safe handling
        return None
    finally:
        print("[FINALLY] safe_get_role completed.")

# Example dictionaries
person_with_role = {"name": "Alex", "role": "DevOps"}
person_without_role = {"name": "Sam"}

# Dry-run calls:
print("Result 1:", safe_get_role(person_with_role))    # should return "DevOps"
print("Result 2:", safe_get_role(person_without_role)) # should handle KeyError and return None

"""
📖 Paragraph Explanation:
- Accessing missing dict key raises KeyError immediately at runtime.
- The try-except catches KeyError, allowing graceful fallback rather than crashing.
- Dry-run:
  - person_with_role: key exists -> prints Found value -> returns it.
  - person_without_role: KeyError raised -> except prints message -> returns None.
- Key learning: For external data (JSON, user input), always code defensively around dictionary access.
"""

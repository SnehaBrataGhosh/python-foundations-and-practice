# Remove duplicates from a list using a set.
def remove_duplicates():
    # Step 1: Create a list with duplicate elements
    numbers = [1, 2, 2, 3, 4, 4, 5]
    # Here we intentionally put repeating values: 2 and 4 appear twice.

    print("Original list:", numbers)

    # Step 2: Convert list → set (removes duplicates automatically)
    numbers_set = set(numbers)
    # Why? Because sets cannot contain duplicates.
    # Internally:
    # Insert 1 → OK
    # Insert 2 → OK
    # Insert 2 again → ignored
    # Insert 3 → OK
    # Insert 4 → OK
    # Insert 4 again → ignored
    # Insert 5 → OK
    # So result = {1,2,3,4,5}

    print("Converted to set (duplicates removed):", numbers_set)

    # Step 3: Convert back to list if we need list form
    numbers_unique = list(numbers_set)

    print("Final list without duplicates:", numbers_unique)


# Run function
remove_duplicates()

"""
📖 Paragraph Explanation:
1. We started with a list [1,2,2,3,4,4,5].
2. Converting it into a set automatically removed duplicates → {1,2,3,4,5}.
3. If we want a list again, we convert back using list().
4. Key learning: sets are the quickest way to eliminate duplicates.
"""

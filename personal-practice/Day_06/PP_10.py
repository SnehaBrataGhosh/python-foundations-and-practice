# Merge two dictionaries into one.
def merge_dicts():
    # Step 1: Define two dictionaries
    dict1 = {"a": 1, "b": 2}
    dict2 = {"c": 3, "d": 4}

    print("Dict1:", dict1)
    print("Dict2:", dict2)

    # Step 2: Merge them
    merged = {**dict1, **dict2}
    # {**dict1, **dict2} unpacks both dictionaries into a new one.
    # Internally:
    # Start with {}
    # Add dict1: {"a":1,"b":2}
    # Add dict2: {"c":3,"d":4}
    # Final = {"a":1,"b":2,"c":3,"d":4}

    print("Merged dictionary:", merged)


# Run function
merge_dicts()

"""
📖 Paragraph Explanation:
1. We had two dictionaries: {"a":1,"b":2} and {"c":3,"d":4}.
2. Using {**dict1, **dict2}, both were merged into one.
3. If duplicate keys existed, dict2 would overwrite dict1’s values.
"""

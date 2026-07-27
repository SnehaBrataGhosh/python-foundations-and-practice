# Write a program to find the key with the maximum value in a dictionary.
def max_value_key():
    # Step 1: Create dictionary
    scores = {"A": 40, "B": 85, "C": 72, "D": 95}

    print("Scores dictionary:", scores)

    # Step 2: Find key with max value
    max_key = max(scores, key=scores.get)
    # Explanation:
    # max() checks dictionary keys.
    # key=scores.get → compare values instead of keys.
    # Internally:
    # Compare 40,85,72,95 → maximum = 95
    # 95 belongs to key "D"

    print("Key with maximum value:", max_key)


# Run function
max_value_key()

"""
📖 Paragraph Explanation:
1. We used max() with key=scores.get to find which key has the largest value.
2. It compared values (40,85,72,95) → found maximum = 95.
3. That value belongs to key 'D'.
4. Key learning: key=scores.get tells Python to compare dictionary values.
"""

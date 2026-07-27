# Handle multiple exceptions (ValueError, TypeError).
# Step 1: Define test inputs
inputs = ["abc", 5]

# Step 2: Try block with multiple exceptions
for val in inputs:
    try:
        result = val + 10  # may raise TypeError
        print("Result:", result)
    except ValueError:
        print("ValueError occurred!")
    except TypeError:
        print("TypeError occurred!")

"""
📖 Paragraph Explanation:

1. val + 10 raises TypeError for non-numeric input.
2. Multiple except blocks can catch different exception types.
3. Key learning: Allows precise handling of various error types.
"""

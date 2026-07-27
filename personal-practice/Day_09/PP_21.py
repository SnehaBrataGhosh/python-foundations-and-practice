# Combine try-except-else-finally in one program.
# Step 1: Try to convert string to integer
try:
    val = int("10")
    # What: Converts string "10" to integer
    # Effect: val = 10 if successful

# Step 2: Handle ValueError if conversion fails
except ValueError:
    print("ValueError occurred")

# Step 3: else executes if no exception occurred
else:
    print("No exception, value is:", val)

# Step 4: finally always executes
finally:
    print("Execution Completed.")

"""
📖 Paragraph Explanation:

1. else block executes only if try succeeds without exception.
2. finally block executes no matter what.
3. Key learning: Combining try-except-else-finally allows robust error handling and guaranteed cleanup.
"""

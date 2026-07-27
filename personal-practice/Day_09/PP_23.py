# Write a function with multiple return values (sum, avg, max, min).
# Step 1: Define function
def stats(numbers):
    # numbers: list of numbers

    total = sum(numbers)
    # What: sum() adds all numbers
    # Effect: total stores sum

    avg = total / len(numbers)
    # What: average = sum / count
    # Effect: avg stores mean

    maximum = max(numbers)
    # What: max() returns largest number
    # Effect: maximum stores highest value

    minimum = min(numbers)
    # What: min() returns smallest number
    # Effect: minimum stores lowest value

    return total, avg, maximum, minimum
    # What: Return four values as tuple

# Step 2: Call function
numbers = [10, 20, 30, 40, 50]
t, a, ma, mi = stats(numbers)
print("Sum:", t, "Avg:", a, "Max:", ma, "Min:", mi)

"""
📖 Paragraph Explanation:

1. Function calculates multiple statistics in one call.
2. Multiple return values are returned as a tuple.
3. Caller can unpack into separate variables.
4. Key learning: Multiple return values make functions versatile and informative.
"""

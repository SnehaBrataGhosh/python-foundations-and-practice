# Use random to shuffle a list.
# Step 1: Import random module
import random

# Step 2: Create a list
numbers = [1, 2, 3, 4, 5]
print("Original list:", numbers)

# Step 3: Shuffle list
random.shuffle(numbers)
# What: random.shuffle(list) rearranges the elements in random order
# Why: To randomize sequence
# Effect: 'numbers' is now modified in-place (original list changes)

print("Shuffled list:", numbers)

"""
📖 Paragraph Explanation:
1. random.shuffle() randomly rearranges elements of a list.
2. The original list is modified in-place.
3. Useful for games, random sampling, and simulations where order should be randomized.
"""

# Use random to generate a random integer between 1–100.
# Step 1: Import random module
import random
# 'random' provides functions for random numbers generation.

# Step 2: Generate random integer between 1 and 100
rand_num = random.randint(1, 100)
# What: randint(a, b) returns a random integer N such that a <= N <= b
# Why: To get a random integer in a specified range
# Effect: Stores the generated random number in 'rand_num'

print("Random integer between 1 and 100:", rand_num)

"""
📖 Paragraph Explanation:
1. random.randint(1,100) gives one random integer within the inclusive range 1–100.
2. Useful for simulations, games, and random sampling.
3. Key learning: random module simplifies generating random values in Python.
"""

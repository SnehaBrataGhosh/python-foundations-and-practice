# 107. Use random to generate a random integer between 1 and 100.
# Step 1: Import random module
import random
# Effect: Access to functions for random number generation

# Step 2: Generate random integer
rand_num = random.randint(1, 100)
# What: randint(a, b) returns a random integer N such that a <= N <= b
# Effect: rand_num stores a random integer between 1 and 100

print("Random number between 1 and 100:", rand_num)

"""
📖 Paragraph Explanation:

1. randint() is commonly used for simulations, games, or testing.
2. Random number generation helps in dynamic and unpredictable outputs.
3. Key learning: random module is essential for probabilistic or random-based applications.
"""

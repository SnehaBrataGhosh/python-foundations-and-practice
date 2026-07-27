# Use random.randint() to generate a random number between 1 and 100.
import random  # Import random module for generating random numbers.

# Generate a random integer between 1 and 100 (inclusive)
rand_num = random.randint(1, 100)  
# Internally: randint(a, b) chooses a random number n such that 1 <= n <= 100.

print("Random number between 1 and 100:", rand_num)  
# The variable 'rand_num' now holds a random integer between 1 and 100.
# Printing makes the output visible.

"""
📖 Paragraph Explanation:
1. random module is used for randomness in Python.
2. random.randint(1,100) picks a random integer between 1 and 100 inclusive.
3. Each execution gives a different number, simulating randomness.
4. Key learning: randint() is useful in games, simulations, and testing.
"""

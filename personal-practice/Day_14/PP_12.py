# Demonstrate @staticmethod with a utility function.

# Demonstrate @staticmethod usage (utility function inside a class)

class MathUtils:
    @staticmethod
    def is_even(n):
        # What: staticmethod that determines whether n is even.
        # Why: logic does not require access to class (cls) or instance (self) state.
        # How: returns boolean result; can be called via class or instance.
        if not isinstance(n, int):
            raise TypeError("is_even expects an integer")
        return (n % 2) == 0

    @staticmethod
    def gcd(a, b):
        # Another utility implemented as staticmethod (Euclidean algorithm)
        # What: compute greatest common divisor
        # Why: no need for class or instance data; it's a pure utility function
        a, b = abs(int(a)), abs(int(b))
        while b != 0:
            a, b = b, a % b
        return a

# Usage: call static methods via class or instance
print("is_even(10):", MathUtils.is_even(10))  # True
print("is_even(7):", MathUtils.is_even(7))    # False

print("gcd(54,24):", MathUtils.gcd(54, 24))   # 6

"""
📖 Paragraph Explanation:
1. @staticmethod marks methods that neither need 'self' nor 'cls' — they're standalone utilities logically grouped inside the class.
2. is_even checks the type and returns True/False. gcd implements the Euclidean algorithm and returns integer GCD.
3. Static methods can be called on the class (MathUtils.is_even(...)) or via an instance; they do not access or modify class/instance state.
4. Key learning: staticmethods are handy for utilities that are conceptually related to the class but do not require object state.
"""

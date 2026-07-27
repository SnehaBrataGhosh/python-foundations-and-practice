# Create a MathUtils class with static methods add, sub.

# Step 1: Define a class named MathUtils
class MathUtils:
    # Step 1a: We are creating a utility class. It will only contain static methods.
    # Step 1b: Why: Some methods don't need instance variables; they just perform computations.
    # Step 1c: How: By using @staticmethod, we can call methods without creating an object.

    @staticmethod
    def add(a, b):
        # Step 2a: What: add two numbers
        # Step 2b: Why: utility method to perform addition without needing instance state
        # Step 2c: How it affects variables: inputs a and b are used locally; function returns sum
        result = a + b
        print(f"[MathUtils.add] Adding {a} + {b} = {result}")
        return result

    @staticmethod
    def sub(a, b):
        # Step 3a: What: subtract b from a
        # Step 3b: Why: provide subtraction utility without needing instance
        # Step 3c: How it affects variables: inputs a and b used locally; result returned
        result = a - b
        print(f"[MathUtils.sub] Subtracting {b} from {a} = {result}")
        return result


# Step 4: Demonstrate usage of static methods without creating objects
print("Step 4: Using static methods directly via class name:")
add_result = MathUtils.add(10, 5)
sub_result = MathUtils.sub(10, 5)
print(f"Addition Result: {add_result}, Subtraction Result: {sub_result}")

"""
📖 Paragraph Explanation:
1. MathUtils is a utility class containing static methods add() and sub().
2. @staticmethod decorator indicates these methods do not depend on any object attributes (self).
3. Dry-run:
   - MathUtils.add(10,5) → prints "[MathUtils.add] Adding 10 + 5 = 15" → returns 15
   - MathUtils.sub(10,5) → prints "[MathUtils.sub] Subtracting 5 from 10 = 5" → returns 5
4. Key learning:
   - Static methods are ideal for helper functions that are logically grouped in a class.
   - No need to create an object; call directly using ClassName.method().
5. This demonstrates **reusability** and **organized code structure**.
"""

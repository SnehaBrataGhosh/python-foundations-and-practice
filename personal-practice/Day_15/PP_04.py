# Use super() to call parent class method from child.

# Step 1: Define Parent class
class Parent:
    def greet(self):
        # Step 1a: What: simple greeting method in Parent
        # Step 1b: Why: base behavior that Child can extend
        # Step 1c: How: prints a greeting message
        print("[Parent.greet] Hello from Parent!")

# Step 2: Define Child class that inherits from Parent
class Child(Parent):
    def greet(self):
        # Step 2a: What: override Parent.greet
        # Step 2b: Why: we want Child to have its own greeting AND also call Parent greeting
        # Step 2c: How: call super().greet() to access parent method
        print("[Child.greet] Hello from Child!")
        # Step 2d: Call parent method using super()
        super().greet()  # This executes Parent.greet within the Child method

# Step 3: Create Child object and call greet()
print("Step 3: Creating Child object and calling greet():")
c = Child()
c.greet()

"""
📖 Paragraph Explanation:
1. Parent has a greet() method which prints a basic message.
2. Child overrides greet() to add its own message.
3. Using super().greet(), Child can call the Parent method inside its own method.
4. Dry-run:
   - c.greet() executes:
       - print "[Child.greet] Hello from Child!" → Child-specific greeting
       - super().greet() → calls Parent.greet(), prints "[Parent.greet] Hello from Parent!"
5. Key learning:
   - `super()` allows calling parent methods without explicitly naming the parent class.
   - This helps maintain **DRY principle** and ensures child can extend or reuse parent behavior.
6. Output sequence clearly shows child first, then parent.
"""

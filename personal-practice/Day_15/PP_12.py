# Write a program where parent has a method and child overrides it differently.

# Step 1: Define the parent class
class Parent:
    def greet(self):
        # Step 1a: What: parent class method
        # Step 1b: Why: demonstrates base behavior
        # Step 1c: How it affects variables: prints message; no variables modified
        print("[Parent.greet] Hello from Parent")

# Step 2: Define the child class overriding greet()
class Child(Parent):
    def greet(self):
        # Step 2a: What: child overrides parent's greet method
        # Step 2b: Why: child wants its own behavior
        # Step 2c: How it affects variables: prints message; no other state
        print("[Child.greet] Hello from Child")

# Step 3: Create objects
print("Step 3: Creating Parent and Child objects")
parent_obj = Parent()
child_obj = Child()

# Step 4: Call greet() on both objects
print("Step 4: Calling greet() on Parent object")
parent_obj.greet()  # Calls Parent's greet()

print("\nStep 4: Calling greet() on Child object")
child_obj.greet()   # Calls Child's overridden greet()

"""
📖 Paragraph Explanation:
1. Parent defines a method greet() → generic greeting.
2. Child overrides greet() → custom greeting.
3. Dry-run:
   - parent_obj.greet() → prints "[Parent.greet] Hello from Parent"
   - child_obj.greet() → prints "[Child.greet] Hello from Child"
4. Key learning:
   - Method overriding allows child classes to modify or extend parent behavior.
   - At runtime, the method called depends on the actual object type (runtime polymorphism).
   - If Child did not override, it would inherit Parent’s greet() method.
5. This example demonstrates one of the core principles of OOP: **polymorphism via method overriding**.
"""

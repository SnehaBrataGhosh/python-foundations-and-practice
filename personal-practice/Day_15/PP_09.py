# Show constructor overriding in inheritance.

# Step 1: Define the parent class with a constructor
class Parent:
    def __init__(self):
        # Step 1a: What: parent class constructor
        # Step 1b: Why: runs automatically when a Parent object is created
        # Step 1c: How it affects variables: prints a message; no other variables needed
        print("[Parent.__init__] Parent constructor called")

# Step 2: Define the child class that overrides the constructor
class Child(Parent):
    def __init__(self):
        # Step 2a: What: child class constructor overrides Parent's constructor
        # Step 2b: Why: to customize initialization for Child objects
        # Step 2c: How it affects variables: prints a message; can optionally call Parent's constructor
        print("[Child.__init__] Child constructor called")
        # Step 2d: Call Parent constructor using super()
        super().__init__()  # This executes Parent.__init__ inside Child

# Step 3: Create object of Child class
print("Step 3: Creating Child object")
child_obj = Child()  # Triggers Child constructor, which calls Parent constructor via super()

"""
📖 Paragraph Explanation:
1. Parent has a constructor (__init__) that runs automatically when a Parent object is created.
2. Child overrides __init__ to provide its own initialization.
3. Using super().__init__(), Child can also execute Parent's constructor.
4. Dry-run:
   - child_obj = Child()
       - Prints: "[Child.__init__] Child constructor called"
       - Then super().__init__() prints: "[Parent.__init__] Parent constructor called"
5. Key learning:
   - Constructor overriding allows child classes to customize object initialization.
   - super() ensures parent class initialization is not lost, maintaining proper setup.
   - This demonstrates both **inheritance** and **constructor chaining**.
"""

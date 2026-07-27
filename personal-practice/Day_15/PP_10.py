# Demonstrate how method resolution order (MRO) works.
# Step 1: Define the base class A
class A:
    def show(self):
        # Step 1a: What: method in base class
        # Step 1b: Why: provides a common behavior
        # Step 1c: How it affects variables: prints a message; no variables used
        print("[A.show] Method in class A")

# Step 2: Define class B inheriting from A
class B(A):
    def show(self):
        # Step 2a: Override show() in B
        # Step 2b: Why: B has its own version of the method
        # Step 2c: How it affects variables: prints a message
        print("[B.show] Method in class B")

# Step 3: Define class C inheriting from A
class C(A):
    def show(self):
        # Step 3a: Override show() in C
        # Step 3b: Why: C has its own version
        # Step 3c: How it affects variables: prints a message
        print("[C.show] Method in class C")

# Step 4: Define class D inheriting from B and C (multiple inheritance)
class D(B, C):
    pass  # D does not define show(); relies on parent classes

# Step 5: Create object of D
print("Step 5: Creating object of D")
d_obj = D()

# Step 6: Call show() method
print("Step 6: Calling show() on D object")
d_obj.show()  # MRO determines which parent’s show() is called

# Step 7: Print the MRO of D
print("\nStep 7: Method Resolution Order of class D:")
for cls in D.__mro__:
    print(cls)

"""
📖 Paragraph Explanation:
1. Class hierarchy: A <- B <- D and A <- C <- D (D inherits from B and C)
2. MRO determines the order Python searches for a method:
   - D → B → C → A → object
3. Dry-run:
   - d_obj.show() → B has show(), so "[B.show] Method in class B" is printed.
   - If B did not have show(), C.show() would be called.
4. D.__mro__ shows the exact search order for methods at runtime.
5. Key learning:
   - MRO ensures Python knows which method to call in multiple inheritance.
   - Prevents ambiguity in diamond inheritance patterns.
   - Always check D.__mro__ for clarity when using multiple parents.
"""

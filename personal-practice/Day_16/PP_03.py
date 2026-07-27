# Implement operator overloading for + in a Vector class.

# Step 1: Define the Vector class
class Vector:
    def __init__(self, x, y):
        # What: Constructor to initialize Vector coordinates
        # Why: every Vector object needs x and y components
        # How it affects variables: sets self.x and self.y for the instance
        self.x = x
        self.y = y
        print(f"[__init__] Vector created: ({self.x}, {self.y})")

    # Step 2: Overload + operator using __add__
    def __add__(self, other):
        # What: defines behavior of v1 + v2
        # Why: allows intuitive addition of vectors
        # How it affects variables: returns a new Vector object, doesn't modify originals
        new_x = self.x + other.x
        new_y = self.y + other.y
        print(f"[__add__] Adding Vectors: ({self.x},{self.y}) + ({other.x},{other.y}) = ({new_x},{new_y})")
        return Vector(new_x, new_y)

    # Step 3: Define __str__ for readable print
    def __str__(self):
        return f"Vector({self.x}, {self.y})"

# Step 4: Create Vector objects
print("Step 4: Creating Vector objects v1 and v2")
v1 = Vector(2, 3)
v2 = Vector(4, 5)

# Step 5: Add vectors using overloaded +
print("\nStep 5: Adding v1 + v2 using overloaded +")
v3 = v1 + v2  # Calls __add__
print("Result:", v3)

"""
📖 Paragraph Explanation:
1. Operator overloading allows Python operators (+, -, *, etc.) to work with user-defined objects.
2. Dry-run:
   - v1 = Vector(2,3), v2 = Vector(4,5)
   - v1 + v2 → triggers v1.__add__(v2)
   - Calculates new_x = 2+4=6, new_y = 3+5=8
   - Returns new Vector(6,8)
3. Key learning:
   - __add__ defines how + behaves for Vector objects
   - Original vectors are not modified; a new object is returned
   - __str__ helps in printing objects in human-readable format
4. This demonstrates **polymorphism with operators** in Python OOP.
"""

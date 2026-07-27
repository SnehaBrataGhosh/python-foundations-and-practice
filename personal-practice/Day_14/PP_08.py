# Create a class Circle with radius and a method to calculate area.

# Circle class with radius attribute and area calculation

import math  # import math to get accurate pi

class Circle:
    def __init__(self, radius):
        # What: store radius (as float) in the instance
        # Why: radius is needed to compute area/circumference
        # How: self.radius becomes the stored attribute representing circle size
        self.radius = float(radius)
        print(f"[__init__] Circle created with radius = {self.radius}")

    def area(self):
        # What: calculate area using formula π * r^2
        # Why: demonstrates instance method operating on object data
        # How: reads self.radius; does not mutate it
        a = math.pi * (self.radius ** 2)
        # We return the computed float
        return a

    def set_radius(self, new_radius):
        # Example mutator to update radius after creation
        self.radius = float(new_radius)
        print(f"[set_radius] Radius updated to {self.radius}")


# Dry-run:
c = Circle(3)
print("Area of circle (radius 3):", c.area())  # expects pi * 9 ≈ 28.274333...
c.set_radius(5)  # changes radius to 5
print("New area (radius 5):", c.area())       # expects pi * 25 ≈ 78.5398...

"""
📖 Paragraph Explanation:
1. Circle.__init__ stores radius in self.radius converting to float for numeric consistency.
2. area() computes π * r^2 using math.pi for precision and returns computed value.
3. set_radius() shows how to update object state after creation (mutator method).
4. Dry-run:
   - Circle(3) -> radius=3.0; area() returns about 28.27.
   - After set_radius(5) -> area() returns about 78.54.
5. Key learning: object methods can compute derived values from stored attributes and mutators can change the stored state.
"""

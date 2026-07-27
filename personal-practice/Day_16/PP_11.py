# Create an abstract class Shape with methods area and perimeter. Implement it in Circle & Rectangle.

# Step 1: Import ABC module
from abc import ABC, abstractmethod

# Step 2: Define abstract class Shape
class Shape(ABC):
    @abstractmethod
    def area(self):
        # What: Abstract method for calculating area
        # Why: All shapes must provide their own area calculation
        # How it affects variables: enforces subclasses to implement, no variable changes
        pass

    @abstractmethod
    def perimeter(self):
        # What: Abstract method for calculating perimeter
        # Why: All shapes must provide their own perimeter calculation
        pass

# Step 3: Define Circle subclass implementing Shape
class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius
        print(f"[__init__] Circle created with radius {self.radius}")

    def area(self):
        result = 3.14159 * self.radius ** 2
        print(f"[area] Circle area = {result}")
        return result

    def perimeter(self):
        result = 2 * 3.14159 * self.radius
        print(f"[perimeter] Circle perimeter = {result}")
        return result

# Step 4: Define Rectangle subclass implementing Shape
class Rectangle(Shape):
    def __init__(self, length, width):
        self.length = length
        self.width = width
        print(f"[__init__] Rectangle created with length {self.length} and width {self.width}")

    def area(self):
        result = self.length * self.width
        print(f"[area] Rectangle area = {result}")
        return result

    def perimeter(self):
        result = 2 * (self.length + self.width)
        print(f"[perimeter] Rectangle perimeter = {result}")
        return result

# Step 5: Create objects and demonstrate polymorphism
print("Step 5: Create objects and demonstrate polymorphism")
shapes = [Circle(7), Rectangle(5, 10)]
for shape in shapes:
    print(f"\nWorking with {shape.__class__.__name__}")
    print("Area:", shape.area())
    print("Perimeter:", shape.perimeter())

"""
📖 Paragraph Explanation:
1. Abstract class Shape defines the required interface (area & perimeter) for any shape.
2. Circle and Rectangle implement this interface, providing concrete calculations.
3. Dry-run:
   - Circle(7) → area = 153.93801, perimeter = 43.98226
   - Rectangle(5,10) → area = 50, perimeter = 30
4. Polymorphism allows treating different shapes uniformly through the common interface.
5. Key learning:
   - ABC ensures code consistency in large systems
   - Polymorphism enables writing generic code
   - Abstract methods enforce critical method implementation in subclasses
"""

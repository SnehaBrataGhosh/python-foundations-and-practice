# Show polymorphism with abstract base class (abc module).

# Step 1: Import abc module for abstract classes
from abc import ABC, abstractmethod

# Step 2: Define abstract base class Shape
class Shape(ABC):
    @abstractmethod
    def area(self):
        # What: Declare an abstract method for area
        # Why: All shapes must implement their own area calculation
        # How it affects variables: no implementation here, forces subclasses to override
        pass

    @abstractmethod
    def perimeter(self):
        # What: Abstract method for perimeter
        # Why: Every shape must define perimeter
        pass

# Step 3: Define Circle subclass
class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius
        print(f"[__init__] Circle created with radius: {self.radius}")

    def area(self):
        # What: Implement abstract area method
        # Why: Required by Shape ABC
        result = 3.14159 * self.radius ** 2
        print(f"[area] Circle area = {result}")
        return result

    def perimeter(self):
        # What: Implement abstract perimeter method
        result = 2 * 3.14159 * self.radius
        print(f"[perimeter] Circle perimeter = {result}")
        return result

# Step 4: Define Rectangle subclass
class Rectangle(Shape):
    def __init__(self, length, width):
        self.length = length
        self.width = width
        print(f"[__init__] Rectangle created: {self.length} x {self.width}")

    def area(self):
        result = self.length * self.width
        print(f"[area] Rectangle area = {result}")
        return result

    def perimeter(self):
        result = 2 * (self.length + self.width)
        print(f"[perimeter] Rectangle perimeter = {result}")
        return result

# Step 5: Demonstrate polymorphism
print("Step 5: Polymorphism demonstration")
shapes = [Circle(5), Rectangle(4, 6)]
for shape in shapes:
    print(f"\nWorking with {shape.__class__.__name__}")
    print("Area:", shape.area())          # Calls respective subclass method
    print("Perimeter:", shape.perimeter())  # Calls respective subclass method

"""
📖 Paragraph Explanation:
1. ABC (Abstract Base Class) enforces interface rules; subclasses must implement abstract methods.
2. Dry-run:
   - Circle(5) → area = 78.53975, perimeter = 31.4159
   - Rectangle(4,6) → area = 24, perimeter = 20
3. Polymorphism:
   - Both Circle and Rectangle share the same interface: area() & perimeter()
   - We can iterate through a list of Shape objects and call these methods without knowing the concrete type.
4. Key learning:
   - Polymorphism allows treating objects uniformly via a common interface
   - ABC ensures subclasses implement essential methods
   - Demonstrates clean and scalable object-oriented design
"""

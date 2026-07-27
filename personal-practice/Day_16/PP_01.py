# Demonstrate polymorphism using same method name in different classes.

# Step 1: Define two different classes with same method name
class Dog:
    def speak(self):
        # What: Dog's version of speak
        # Why: each class has its own behavior
        # How it affects variables: prints message, no attributes modified
        print("[Dog.speak] Woof! Woof!")

class Cat:
    def speak(self):
        # What: Cat's version of speak
        # Why: demonstrates polymorphism by method overriding across classes
        # How it affects variables: prints message
        print("[Cat.speak] Meow! Meow!")

# Step 2: Create objects
print("Step 2: Creating Dog and Cat objects")
dog = Dog()
cat = Cat()

# Step 3: Demonstrate polymorphism
print("\nStep 3: Calling speak() method on both objects")
dog.speak()  # Calls Dog's speak
cat.speak()  # Calls Cat's speak

# Step 4: Use same interface
print("\nStep 4: Using same interface for both objects")
for animal in [dog, cat]:
    animal.speak()  # Same method call, different behavior based on object

"""
📖 Paragraph Explanation:
1. Polymorphism allows objects of different classes to respond differently to the same method call.
2. Dry-run:
   - dog.speak() → "[Dog.speak] Woof! Woof!"
   - cat.speak() → "[Cat.speak] Meow! Meow!"
   - for loop demonstrates that we can write generic code (animal.speak()) that works with multiple types.
3. Key learning:
   - Same method name across classes → runtime polymorphism
   - Enables flexible and reusable code
   - Foundation for interface-based programming in OOP
"""

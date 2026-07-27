# Write a program showing hierarchical inheritance.

# Step 1: Define the base class
class Animal:
    def sound(self):
        # Step 1a: What: method to print a generic sound
        # Step 1b: Why: base behavior for all animals
        # Step 1c: How it affects variables: no variables needed; prints a message
        print("[Animal.sound] Generic animal sound")

# Step 2: Define first derived class (Dog) inheriting from Animal
class Dog(Animal):
    def sound(self):
        # Step 2a: What: override Animal's sound method
        # Step 2b: Why: Dog has a specific sound
        # Step 2c: How it affects variables: just prints a message; no state change
        print("[Dog.sound] Woof Woof!")

# Step 3: Define second derived class (Cat) inheriting from Animal
class Cat(Animal):
    def sound(self):
        # Step 3a: What: override Animal's sound method
        # Step 3b: Why: Cat has its own sound
        # Step 3c: How it affects variables: prints a message; no state change
        print("[Cat.sound] Meow!")

# Step 4: Create objects of derived classes
print("Step 4: Creating Dog and Cat objects")
dog_obj = Dog()
cat_obj = Cat()

# Step 5: Call sound() method for both objects
print("Step 5: Calling sound() for Dog object:")
dog_obj.sound()  # calls Dog's sound, not Animal's

print("\nStep 5: Calling sound() for Cat object:")
cat_obj.sound()  # calls Cat's sound, not Animal's

"""
📖 Paragraph Explanation:
1. Animal is the parent class providing generic behavior (sound()).
2. Dog and Cat inherit from Animal, demonstrating **hierarchical inheritance** (one parent, multiple children).
3. Each child overrides the parent's sound() to implement its own specific behavior.
4. Dry-run:
   - dog_obj.sound() → "[Dog.sound] Woof Woof!"
   - cat_obj.sound() → "[Cat.sound] Meow!"
5. Key learning:
   - Hierarchical inheritance allows multiple classes to share a common base.
   - Child classes can override parent methods to implement their specific functionality.
   - Parent method is not called unless explicitly using super().
6. This demonstrates **runtime polymorphism**: the method called depends on the object type at runtime.
"""

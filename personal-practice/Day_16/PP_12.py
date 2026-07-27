# Write a program demonstrating duck typing.

# Step 1: Define a class Bird
class Bird:
    def speak(self):
        # What: Bird class has a speak() method
        # Why: Each type of animal can speak differently
        # How it affects variables: nothing stored; prints output
        print("Bird says: Chirp Chirp!")

# Step 2: Define a class Dog
class Dog:
    def speak(self):
        # What: Dog class has a speak() method
        # Why: Demonstrates polymorphism without inheritance
        print("Dog says: Woof Woof!")

# Step 3: Define a function that uses duck typing
def make_speak(animal):
    # What: Calls speak() method of any object passed
    # Why: Function doesn't care about the object type, only that it has speak()
    # How it affects variables: uses animal reference to call method
    print(f"[make_speak] Calling speak() on {animal.__class__.__name__}")
    animal.speak()

# Step 4: Create objects
print("Step 4: Creating Bird and Dog objects")
b = Bird()
d = Dog()

# Step 5: Demonstrate duck typing
print("\nStep 5: Demonstrating duck typing")
for animal in [b, d]:
    make_speak(animal)  # Works because both have speak()

"""
📖 Paragraph Explanation:
1. Duck Typing principle: "If it walks like a duck and talks like a duck, it's a duck."
2. We don't require Bird and Dog to inherit from a common base class.
3. Dry-run:
   - make_speak(b) → calls b.speak() → "Bird says: Chirp Chirp!"
   - make_speak(d) → calls d.speak() → "Dog says: Woof Woof!"
4. Key learning:
   - Python emphasizes behavior over type
   - Functions can operate on any object that supports the expected interface
   - No strict inheritance required for polymorphism
5. Benefits:
   - More flexible, generic code
   - Encourages code reuse without rigid class hierarchies
"""

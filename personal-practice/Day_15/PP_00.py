# Q153: Create a base class Animal and a derived class Dog
# This demonstrates simple inheritance (single inheritance).

# Base class
class Animal:
    def __init__(self, species):
        # What: constructor that initializes species of the animal
        # Why: all animals (dog, cat, etc.) should know their species
        # How: self.species is stored as instance attribute
        self.species = species
        print(f"[Animal.__init__] Created Animal of species = {self.species}")

    def make_sound(self):
        # What: generic method to represent animal sound
        # Why: common interface that derived classes may override
        # How: base version prints a generic message
        print(f"[Animal.make_sound] A {self.species} makes a sound.")

# Derived class
class Dog(Animal):
    def __init__(self, name, breed):
        # What: constructor for Dog
        # Why: dogs need both species information (from base) and dog-specific details
        # How: calls base constructor using super().__init__("Dog") to set species
        super().__init__("Dog")  # initialize base part
        self.name = name         # unique dog name
        self.breed = breed       # dog breed
        print(f"[Dog.__init__] Created Dog: {self.name} ({self.breed})")

    def make_sound(self):
        # Overriding base class method
        # What: specialized sound for Dog
        # Why: dogs bark, so override base behavior
        # How: replaces Animal.make_sound for Dog objects
        print(f"[Dog.make_sound] {self.name} the {self.breed} barks: Woof Woof!")


# --- Dry-run usage ---
print("Creating an Animal object:")
a = Animal("Generic Animal")   # calls Animal.__init__
a.make_sound()                 # calls Animal.make_sound

print("\nCreating a Dog object:")
d = Dog("Bruno", "Labrador")   # calls Dog.__init__ which calls Animal.__init__ via super
d.make_sound()                 # calls Dog.make_sound (overridden)


"""
📖 Paragraph Explanation:
1. Animal is the base class. Its constructor (__init__) initializes species and prints confirmation.
   - make_sound() in Animal is generic, showing that an animal makes some sound.
2. Dog is derived from Animal. Its constructor first calls Animal.__init__("Dog") via super().__init__.
   Then it initializes its own attributes: name and breed.
3. Dog overrides make_sound(). When d.make_sound() is called, the Dog version executes instead of Animal's.
4. Dry-run:
   - a = Animal("Generic Animal") -> sets species, prints created message.
   - a.make_sound() -> prints generic sound message.
   - d = Dog("Bruno", "Labrador") -> Animal.__init__ sets species="Dog", then Dog.__init__ sets name and breed.
   - d.make_sound() -> overridden method runs, printing "Woof Woof".
5. Key learning: Inheritance allows reusing and extending base behavior. Method overriding provides specialized behavior in child classes.
"""

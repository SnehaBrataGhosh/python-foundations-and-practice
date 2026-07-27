# Write a program showing multilevel inheritance.

# Step 1: Define the base class (top of the hierarchy)
class Vehicle:
    def type(self):
        # Step 1a: What: method to describe a generic vehicle
        # Step 1b: Why: base behavior for all vehicles
        # Step 1c: How it affects variables: none, just prints a message
        print("[Vehicle.type] Generic Vehicle")

# Step 2: Define intermediate class (Car) inheriting from Vehicle
class Car(Vehicle):
    def type(self):
        # Step 2a: What: override Vehicle.type
        # Step 2b: Why: Car is a specific type of Vehicle
        # Step 2c: How it affects variables: prints a message, no state change
        print("[Car.type] This is a car")

# Step 3: Define derived class (ElectricCar) inheriting from Car
class ElectricCar(Car):
    def type(self):
        # Step 3a: What: override Car.type
        # Step 3b: Why: ElectricCar is a specialized Car
        # Step 3c: How it affects variables: prints message, no state change
        print("[ElectricCar.type] This is an electric car")

# Step 4: Create object of the most derived class
print("Step 4: Creating ElectricCar object")
ecar = ElectricCar()

# Step 5: Call type() method
print("Step 5: Calling type() on ElectricCar object")
ecar.type()  # Calls overridden method in ElectricCar

"""
📖 Paragraph Explanation:
1. Vehicle → Car → ElectricCar forms a multilevel inheritance chain (parent → child → grandchild).
2. Each class can override the method type() to provide specialized behavior.
3. Dry-run:
   - ecar.type() → calls ElectricCar.type() → prints "[ElectricCar.type] This is an electric car"
   - If ElectricCar did not override type(), Car.type() would be called.
   - If Car also didn’t override, Vehicle.type() would be called.
4. Key learning:
   - Multilevel inheritance passes attributes/methods down a chain.
   - Method overriding ensures the most specific behavior is executed at runtime.
   - Demonstrates **polymorphism**: same method name behaves differently depending on class.
5. This helps structure classes in a hierarchy and promotes code reuse.
"""

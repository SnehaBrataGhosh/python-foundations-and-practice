# Create a Car class with attributes brand & model. Make two objects.

# Step 1: Define a Car class
class Car:
    # __init__ is the constructor -> called when we create a new object
    def __init__(self, brand, model):
        # What: assign 'brand' parameter to instance variable self.brand
        # Why: so each Car object "remembers" its own brand
        # How it affects variables: creates a new attribute 'brand' inside the object
        self.brand = brand

        # What: assign 'model' parameter to instance variable self.model
        # Why: so each Car object "remembers" its own model
        # How it affects variables: creates a new attribute 'model' inside the object
        self.model = model

    # A method to display car details
    def show_details(self):
        # What: prints brand and model
        # Why: to demonstrate we can access object attributes inside methods
        print(f"Car: {self.brand} {self.model}")


# Step 2: Create objects (instances of Car)
car1 = Car("Toyota", "Corolla")  # brand="Toyota", model="Corolla"
car2 = Car("Honda", "Civic")     # brand="Honda", model="Civic"

# Step 3: Call show_details() method
car1.show_details()  # Expected -> "Car: Toyota Corolla"
car2.show_details()  # Expected -> "Car: Honda Civic"

"""
📖 Big Picture Explanation:
1. We defined a class `Car` with an __init__ constructor that accepts two parameters:
   brand and model.
2. Inside __init__, we assign them to self.brand and self.model — meaning each object
   stores its own brand and model values separately.
3. We created two objects: car1 (Toyota Corolla) and car2 (Honda Civic).
   Each object keeps its own data because 'self' binds the attributes to that object.
4. The show_details() method prints details by accessing self.brand and self.model.
5. Dry-run:
   - car1 = Car("Toyota", "Corolla")
       → __init__ runs with brand="Toyota", model="Corolla"
       → self.brand="Toyota", self.model="Corolla"
   - car2 = Car("Honda", "Civic")
       → self.brand="Honda", self.model="Civic"
   - car1.show_details() prints "Car: Toyota Corolla"
   - car2.show_details() prints "Car: Honda Civic"
6. Key learning: Each object of a class is independent, and attributes are stored
   separately inside each instance.
"""

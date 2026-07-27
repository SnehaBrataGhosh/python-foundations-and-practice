# Create a class with both instance methods and class methods.

# Q151: Example showing instance methods vs class methods

class Product:
    # class variable shared by all instances
    tax_rate = 0.10  # 10% default tax

    def __init__(self, name, price):
        # instance attributes
        self.name = name
        self.price = float(price)
        # print to show initialization
        print(f"[__init__] Product created: {self.name} at {self.price}")

    def price_with_tax(self):
        # Instance method: uses instance state (self.price) and class state (Product.tax_rate)
        # What: compute price including current tax_rate
        # Why: instance-level behavior can use shared class-level configuration
        net = self.price * (1 + Product.tax_rate)
        return net

    @classmethod
    def set_tax_rate(cls, new_rate):
        # Class method: operates on the class and can modify shared configuration
        # What: sets the class variable tax_rate for all instances
        # Why: allows centralized control for a setting affecting all objects
        if not (0 <= new_rate <= 1):
            raise ValueError("Tax rate must be between 0 and 1")
        cls.tax_rate = float(new_rate)
        print(f"[set_tax_rate] New tax_rate set to {cls.tax_rate}")

# Dry-run:
p = Product("Widget", 100)
print("Price with default tax:", p.price_with_tax())  # 100 * 1.10 = 110

# Change tax for all products via classmethod
Product.set_tax_rate(0.2)  # set to 20%
print("Price after tax change:", p.price_with_tax())  # 100 * 1.20 = 120

"""
📖 Paragraph Explanation:
1. price_with_tax is an instance method — it uses self.price and the class-level tax_rate.
2. set_tax_rate is a @classmethod, receives cls and updates class variable tax_rate; affects all instances.
3. Dry-run:
   - Initially tax_rate=0.10 → price_with_tax returns 110 for a 100 price.
   - After set_tax_rate(0.2) → tax_rate=0.2 → price_with_tax returns 120.
4. Key learning: use instance methods for behavior tied to the instance; use classmethods to change class-level configuration shared by all instances.
"""

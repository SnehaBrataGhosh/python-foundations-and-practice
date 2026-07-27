# Create a class with @classmethod that modifies a class variable.

# Step 1: Define a class with a class variable
class BankAccount:
    # Step 1a: Class variable shared by all instances
    bank_name = "Global Bank"
    
    def __init__(self, owner, balance):
        # Step 1b: Instance variables unique to each object
        self.owner = owner
        self.balance = balance
        print(f"[BankAccount.__init__] Account created: {self.owner} with balance {self.balance}")

    @classmethod
    def change_bank_name(cls, new_name):
        # Step 2a: What: class method to modify class variable
        # Step 2b: Why: all instances share the same bank_name
        # Step 2c: How: cls refers to class, not instance
        cls.bank_name = new_name
        print(f"[BankAccount.change_bank_name] Bank name changed to {cls.bank_name}")


# Step 3: Create two accounts
print("Step 3: Creating accounts")
acc1 = BankAccount("Alice", 1000)
acc2 = BankAccount("Bob", 1500)

# Step 4: Show original bank names
print(f"Original bank names: {acc1.bank_name}, {acc2.bank_name}")

# Step 5: Change bank name using class method
BankAccount.change_bank_name("Universal Bank")

# Step 6: Show updated bank names for both objects
print(f"Updated bank names: {acc1.bank_name}, {acc2.bank_name}")

"""
📖 Paragraph Explanation:
1. bank_name is a class variable shared across all objects.
2. Instance variables (owner, balance) are unique per object.
3. @classmethod allows modification of class variable using cls reference.
4. Dry-run:
   - acc1 and acc2 initially have bank_name = "Global Bank"
   - change_bank_name changes cls.bank_name → both acc1.bank_name and acc2.bank_name now "Universal Bank"
5. Key learning:
   - Class methods operate on class-level data, not instance-specific data.
   - Useful for operations affecting all instances.
"""

# Demonstrate data hiding using name mangling (__var).

# Step 1: Define a class BankAccount
class BankAccount:
    def __init__(self, account_number, balance):
        # What: Initialize account number and balance
        # Why: Each account should have a unique number and initial balance
        # How it affects variables: self.account_number = public, self.__balance = private
        self.account_number = account_number  # public attribute
        self.__balance = balance             # private attribute (name mangling)
        print(f"[__init__] Account {self.account_number} created with balance {self.__balance}")

    # Step 2: Define method to show balance safely
    def show_balance(self):
        # What: Provides access to private __balance
        # Why: Encapsulation ensures direct access to balance is restricted
        print(f"[show_balance] Account {self.account_number} balance: {self.__balance}")
        return self.__balance

    # Step 3: Define method to deposit money
    def deposit(self, amount):
        # What: Increase balance by amount
        # Why: Only controlled modification allowed
        if amount > 0:
            self.__balance += amount
            print(f"[deposit] Deposited {amount}. New balance: {self.__balance}")
        else:
            print("[deposit] Invalid deposit amount!")

# Step 4: Create a BankAccount object
print("Step 4: Creating BankAccount object")
acc = BankAccount("AC123", 1000)

# Step 5: Access public attribute
print("\nStep 5: Access public attribute directly")
print("Account Number:", acc.account_number)  # Allowed

# Step 6: Attempt to access private attribute directly
print("\nStep 6: Attempt direct access to private attribute")
try:
    print(acc.__balance)  # Will raise AttributeError
except AttributeError as e:
    print(f"Caught error: {e}")

# Step 7: Access private attribute using name mangling
print("\nStep 7: Access private attribute using name mangling")
print("Balance via name mangling:", acc._BankAccount__balance)  # Works, but not recommended

# Step 8: Use public methods to safely interact
print("\nStep 8: Use methods to safely access and modify balance")
acc.show_balance()
acc.deposit(500)
acc.show_balance()

"""
📖 Paragraph Explanation:
1. Double underscore __balance triggers **name mangling**, making it harder to access outside.
2. Encapsulation principle:
   - Restrict direct access to sensitive data
   - Allow controlled access via public methods
3. Dry-run:
   - Direct acc.__balance → AttributeError
   - acc._BankAccount__balance → 1500 (works but bypasses encapsulation)
   - Using show_balance() and deposit() → safe and recommended
4. Key learning:
   - Python does not enforce strict private attributes
   - Name mangling helps avoid accidental access/modification
   - Ensures integrity of critical data (like bank balance)
"""

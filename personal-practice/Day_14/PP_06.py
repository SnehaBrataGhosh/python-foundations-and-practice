# Create a BankAccount class with deposit() and withdraw() methods.

# BankAccount with deposit() and withdraw() including checks and detailed comments

class BankAccount:
    def __init__(self, owner, opening_balance=0.0):
        # What: initialize account owner and starting balance
        # Why: every account needs identity and a numeric balance
        # How: stores attributes on the instance
        self.owner = owner
        self.balance = float(opening_balance)  # ensure numeric float
        print(f"[__init__] Created account for {self.owner} with balance {self.balance}")

    def deposit(self, amount):
        # What: add money to the account
        # Why: deposit increases the available balance
        # How: mutate self.balance by adding amount after validation
        if amount <= 0:
            raise ValueError("Deposit amount must be positive")
        self.balance += amount
        print(f"[deposit] {amount} deposited. New balance = {self.balance}")
        return self.balance

    def withdraw(self, amount):
        # What: remove money from the account if sufficient funds exist
        # Why: prevent negative balance (or allow with overdraft policy)
        # How: check balance then decrement; raise error if insufficient
        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive")
        if amount > self.balance:
            raise ValueError("Insufficient funds")
        self.balance -= amount
        print(f"[withdraw] {amount} withdrawn. New balance = {self.balance}")
        return self.balance

# Dry-run usage:
acct = BankAccount("Dana", 100.0)  # opening balance 100.0
acct.deposit(50)   # balance becomes 150.0
try:
    acct.withdraw(30)  # balance becomes 120.0
    acct.withdraw(200) # triggers ValueError: Insufficient funds
except ValueError as e:
    print("[ERROR]", e)

"""
📖 Paragraph Explanation:
1. __init__ sets owner and balance, converting opening balance to float for numeric safety.
2. deposit() validates amount > 0 then mutates (increases) self.balance and returns the new balance.
3. withdraw() validates amount and ensures sufficient funds, then decrements balance; raises informative errors otherwise.
4. Dry-run:
   - Start: balance 100.0
   - deposit(50) → balance 150.0
   - withdraw(30) → balance 120.0
   - withdraw(200) → insufficient funds error (caught in try-except)
5. Key learning: methods mutate an object's internal state; always validate inputs and raise clear exceptions for invalid operations.
"""

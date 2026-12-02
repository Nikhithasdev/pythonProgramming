class BankAccount:
    def __init__(self, account_number, name, account_type, balance=0.0):
        
        self.account_number = account_number
        self.name = name
        self.account_type = account_type
        self.balance = balance

    def deposit(self, amount):

        if amount > 0:
            self.balance += amount
            print(f"Deposited ₹{amount:,.2f}. New balance: ₹{self.balance:,.2f}")
        else:
            print("Deposit amount must be positive.")

    def withdraw(self, amount):

        if amount <= 0:
            print("Withdrawal amount must be positive.")
        elif amount > self.balance:
            print("Insufficient balance!")
        else:
            self.balance -= amount
            print(f"Withdrew ₹{amount:,.2f}. Remaining balance: ₹{self.balance:,.2f}")

    def display_details(self):

        print(f"\n--- Account Details ---")
        print(f"Account Number : {self.account_number}")
        print(f"Account Holder : {self.name}")
        print(f"Account Type : {self.account_type}")
        print(f"Current Balance: ₹{self.balance:,.2f}\n")


account = BankAccount("SBIN0012345", "Aarav Sharma", "Savings", 5000.0)

account.display_details()
account.deposit(2500.0)
account.withdraw(1200.0)
account.withdraw(10000.0) 

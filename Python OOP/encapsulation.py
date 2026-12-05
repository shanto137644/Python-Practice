
class BankAccount:
    def __init__(self, account_holder, initial_balance):
        self.account_holder = account_holder
        self.__balance = initial_balance  # Private attribute

    # Deposit money
    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            print(f"Deposited: {amount}")
        else:
            print("Invalid deposit amount!")

    # Withdraw money
    def withdraw(self, amount):
        if 0 < amount <= self.__balance:
            self.__balance -= amount
            print(f"Withdrawn: {amount}")
        else:
            print("Insufficient balance or invalid amount!")

    # Access private balance
    def get_balance(self):
        return self.__balance


# Creating an object
account = BankAccount("Shanto", 5000)

account.deposit(2000)
account.withdraw(1000)

print("Account Holder:", account.account_holder)
print("Current Balance:", account.get_balance())

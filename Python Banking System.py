
from abc import ABC, abstractmethod
from datetime import datetime


# Abstract base class
class BankAccount(ABC):

    account_counter = 1001

    def __init__(self, customer_name, opening_balance):
        if opening_balance < 0:
            raise ValueError("Opening balance cannot be negative")

        self.__account_number = BankAccount.account_counter
        BankAccount.account_counter += 1

        self.__customer_name = customer_name
        self.__balance = float(opening_balance)
        self.__transactions = []

        self._add_transaction("Account created", opening_balance)

    # Encapsulation: controlled access to account data
    @property
    def account_number(self):
        return self.__account_number

    @property
    def customer_name(self):
        return self.__customer_name

    @property
    def balance(self):
        return self.__balance

    def _add_transaction(self, transaction_type, amount):
        self.__transactions.append({
            "type": transaction_type,
            "amount": amount,
            "balance": self.__balance,
            "date": datetime.now().strftime("%d-%m-%Y %H:%M:%S")
        })

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit amount must be positive")

        self.__balance += amount
        self._add_transaction("Deposit", amount)

        print("Deposit successful!")
        print(f"Current balance: Rs. {self.__balance:.2f}")

    @abstractmethod
    def withdraw(self, amount):
        pass

    def show_balance(self):
        print(f"Account Number: {self.__account_number}")
        print(f"Customer Name: {self.__customer_name}")
        print(f"Account Balance: Rs. {self.__balance:.2f}")

    def get_transactions(self):
        return self.__transactions.copy()

    def _complete_withdrawal(self, amount):
        self.__balance -= amount
        self._add_transaction("Withdrawal", amount)
        print("Withdrawal successful!")
        print(f"Remaining balance: Rs. {self.__balance:.2f}")


# Inheritance: Savings Account
class SavingsAccount(BankAccount):

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive")

        if amount > self.balance:
            raise ValueError("Insufficient balance")

        self._complete_withdrawal(amount)


# Inheritance: Current Account
class CurrentAccount(BankAccount):

    OVERDRAFT_LIMIT = 5000

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive")

        if amount > self.balance + self.OVERDRAFT_LIMIT:
            raise ValueError("Overdraft limit exceeded")

        self._complete_withdrawal(amount)


# Banking application
class BankingSystem:

    def __init__(self):
        self.accounts = {}

    def create_account(self):
        try:
            name = input("Enter customer name: ").strip()

            if not name:
                raise ValueError("Customer name cannot be empty")

            balance = float(input("Enter opening balance: Rs. "))

            print("\nSelect Account Type")
            print("1. Savings Account")
            print("2. Current Account")

            choice = input("Enter choice: ").strip()

            if choice == "1":
                account = SavingsAccount(name, balance)
            elif choice == "2":
                account = CurrentAccount(name, balance)
            else:
                print("Invalid account type")
                return

            self.accounts[account.account_number] = account

            print("\nAccount created successfully!")
            print("Your Account Number:", account.account_number)

        except ValueError as error:
            print("Error:", error)

    def find_account(self):
        try:
            number = int(input("Enter account number: "))

            account = self.accounts.get(number)

            if account is None:
                print("Account not found")

            return account

        except ValueError:
            print("Enter a valid account number")
            return None

    def deposit_money(self):
        account = self.find_account()

        if account:
            try:
                amount = float(input("Enter deposit amount: Rs. "))
                account.deposit(amount)
            except ValueError as error:
                print("Error:", error)

    def withdraw_money(self):
        account = self.find_account()

        if account:
            try:
                amount = float(input("Enter withdrawal amount: Rs. "))
                account.withdraw(amount)
            except ValueError as error:
                print("Error:", error)

    def check_balance(self):
        account = self.find_account()

        if account:
            account.show_balance()

    def transaction_history(self):
        account = self.find_account()

        if account:
            transactions = account.get_transactions()

            print("\n----- TRANSACTION HISTORY -----")

            for transaction in transactions:
                print(
                    f"{transaction['date']} | "
                    f"{transaction['type']} | "
                    f"Rs. {transaction['amount']:.2f} | "
                    f"Balance: Rs. {transaction['balance']:.2f}"
                )


# Main menu
def main():
    bank = BankingSystem()

    while True:
        print("\n====== PYTHON BANKING SYSTEM ======")
        print("1. Create Account")
        print("2. Deposit Money")
        print("3. Withdraw Money")
        print("4. Check Balance")
        print("5. Transaction History")
        print("6. Exit")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            bank.create_account()

        elif choice == "2":
            bank.deposit_money()

        elif choice == "3":
            bank.withdraw_money()

        elif choice == "4":
            bank.check_balance()

        elif choice == "5":
            bank.transaction_history()

        elif choice == "6":
            print("Thank you for using Python Banking System!")
            break

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()

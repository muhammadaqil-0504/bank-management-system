# Bank Management System
# Python Fundamentals + OOP + Exception Handling


class Bank:

    def __init__(self, name, branch):
        self.name = name
        self.branch = branch

    def get_bank_info(self):
        print(f"\nYou are currently in {self.name} - {self.branch} Branch")


class User(Bank):

    def __init__(self, name, branch, account_no, balance):
        super().__init__(name, branch)

        self.name = name
        self.account_no = account_no
        self.__balance = balance
        self.transactions = []

    def your_info(self):
        print("\n----- Account Information -----")
        print(f"Name: {self.name}")
        print(f"Account Number: {self.account_no}")
        print(f"Branch: {self.branch}")
        print(f"Balance: {self.__balance}")

    def deposit(self, amount):
        try:
            amount = float(amount)

            if amount <= 0:
                raise ValueError("Amount must be greater than 0.")

            self.__balance += amount
            self.transactions.append(f"Deposit: +{amount:.2f}")

            print(f"\nRs. {amount:.2f} deposited successfully.")

        except ValueError as error:
            print(f"Error: {error}")

    def withdraw(self, amount):
        try:
            amount = float(amount)

            if amount <= 0:
                raise ValueError("Amount must be greater than 0.")

            if amount > self.__balance:
                raise ValueError("Insufficient balance.")

            self.__balance -= amount
            self.transactions.append(f"Withdraw: -{amount:.2f}")

            print(f"\nRs. {amount:.2f} withdrawn successfully.")

        except ValueError as error:
            print(f"Error: {error}")

    def check_balance(self):
        print(f"\nCurrent Balance: Rs. {self.__balance:.2f}")

    def transaction_history(self):
        print("\n----- Transaction History -----")

        if not self.transactions:
            print("No transactions found.")
            return

        for transaction in self.transactions:
            print(transaction)


def get_amount(message):
    while True:
        try:
            amount = float(input(message))

            if amount <= 0:
                print("Amount must be greater than 0.")
                continue

            return amount

        except ValueError:
            print("Invalid input! Please enter a valid number.")


def display_menu():
    print("\n================================")
    print("     BANK MANAGEMENT SYSTEM")
    print("================================")
    print("1. Bank Information")
    print("2. Account Information")
    print("3. Deposit")
    print("4. Withdraw")
    print("5. Check Balance")
    print("6. Transaction History")
    print("7. Exit")
    print("================================")


def main():

    print("Welcome to Bank Management System")

    name = input("Enter your name: ")
    branch = input("Enter branch name: ")
    account_no = input("Enter account number: ")
    initial_balance = get_amount("Enter initial balance: ")

    customer = User(
        name,
        branch,
        account_no,
        initial_balance
    )

    while True:

        display_menu()

        choice = input("Enter your choice (1-7): ").strip()

        if choice == "1":
            customer.get_bank_info()

        elif choice == "2":
            customer.your_info()

        elif choice == "3":
            amount = get_amount("Enter deposit amount: ")
            customer.deposit(amount)

        elif choice == "4":
            amount = get_amount("Enter withdrawal amount: ")
            customer.withdraw(amount)

        elif choice == "5":
            customer.check_balance()

        elif choice == "6":
            customer.transaction_history()

        elif choice == "7":
            print("\nThank you for using Bank Management System!")
            break

        else:
            print("\nInvalid choice! Please select a number from 1 to 7.")


if __name__ == "__main__":
    main()
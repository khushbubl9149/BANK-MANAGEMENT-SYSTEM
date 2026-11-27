
class BankAccount:
    def __init__(self, account_holder, account_number, balance=0):
        self.account_holder = account_holder
        self.account_number = account_number
        self.__balance = balance

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit amount must be positive.")

        self.__balance += amount
        print(f"₹{amount} deposited successfully!")

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive.")

        if amount > self.__balance:
            raise ValueError("Insufficient balance!")

        self.__balance -= amount
        print(f"₹{amount} withdrawn successfully!")

    def check_balance(self):
        return self.__balance

    def display_details(self):
        print("\n----- Account Details -----")
        print("Account Holder:", self.account_holder)
        print("Account Number:", self.account_number)
        print("Balance: ₹", self.__balance)


# Inheritance
class SavingsAccount(BankAccount):
    def __init__(self, account_holder, account_number, balance=0):
        super().__init__(account_holder, account_number, balance)

    def display_details(self):
        print("\n----- Savings Account -----")
        super().display_details()


# Bank Management System
class Bank:
    def __init__(self):
        self.accounts = {}

    def create_account(self):
        name = input("Enter account holder name: ")
        account_number = input("Enter account number: ")

        if account_number in self.accounts:
            raise ValueError("Account already exists!")

        self.accounts[account_number] = SavingsAccount(
            name, account_number
        )

        print("Account created successfully!")

    def get_account(self, account_number):
        if account_number not in self.accounts:
            raise ValueError("Account not found!")

        return self.accounts[account_number]

    def run(self):
        while True:
            print("\n===== BANK MANAGEMENT SYSTEM =====")
            print("1. Create Account")
            print("2. Deposit Money")
            print("3. Withdraw Money")
            print("4. Check Balance")
            print("5. Display Account Details")
            print("6. Exit")

            try:
                choice = int(input("Enter your choice: "))

                if choice == 1:
                    self.create_account()

                elif choice == 2:
                    acc_no = input("Enter account number: ")
                    account = self.get_account(acc_no)
                    amount = float(input("Enter deposit amount: "))
                    account.deposit(amount)

                elif choice == 3:
                    acc_no = input("Enter account number: ")
                    account = self.get_account(acc_no)
                    amount = float(input("Enter withdrawal amount: "))
                    account.withdraw(amount)

                elif choice == 4:
                    acc_no = input("Enter account number: ")
                    account = self.get_account(acc_no)
                    print("Available Balance: ₹", account.check_balance())

                elif choice == 5:
                    acc_no = input("Enter account number: ")
                    account = self.get_account(acc_no)
                    account.display_details()

                elif choice == 6:
                    print("Thank you for using our banking system!")
                    break

                else:
                    print("Invalid choice! Please try again.")

            except ValueError as e:
                print("Error:", e)


# Run the application
bank = Bank()
bank.run()

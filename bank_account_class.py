class BankAccount:
    def __init__(self, account_number: int, account_holder_name: str, balance: float) -> None:
        self.account_number = account_number
        self.account_holder_name = account_holder_name
        self.balance = balance
        self.transactions = []
    def deposit(self, amount: float) -> str:
        if amount <= 0:
            return "Deposit amount must be positive."
        else:
            self.balance += amount
            self.transactions.append(("deposit", amount))
            return (f"Deposited {amount}. New balance is {self.balance}.")

    def withdraw(self, amount: float) -> str:
        if amount <= 0:
            return "Withdrawal amount must be positive."
        else:
            if amount > self.balance:
                return "Insufficient funds."
            else:
                self.balance -=  amount
                self.transactions.append(("withdrawal", amount))
                return (f"Withdrew {amount}. New balance is {self.balance}.")

    def get_balance(self) -> str:
        return f"Current balance: {self.balance:.2f}"

    def transaction_history(self) -> str:
        history = "Transaction History:\n"
        for transaction in self.transactions:
            history += f"{transaction[0].capitalize()}: {transaction[1]}\n"
        return history

def main():
    try:
        account_number = int(input("Enter account number: "))
    except ValueError:
        print("Account number must be an integer.")
        return
    try:
        account_holder_name = input("Enter account holder name: ")
    except ValueError:
        print("Account holder name must be a string.")
        return
    try:
        balance = float(input("Enter initial balance: "))
    except ValueError:
        print("Initial balance must be a float.")
        return
    account = BankAccount(account_number, account_holder_name, balance)   
    while True:
        menu = '''Do you want to :
    1. deposit
    2. withdraw
    3. check balance
    4. transaction history
    5. exit
    ''' 
        print(menu)
        choice = int(input("Enter your choice: "))
        if choice == 1:
            deposit_amount = float(input("Enter amount to deposit: "))
            print(account.deposit(deposit_amount))
        elif choice == 2:
            withdrawal_amount = float(input("Enter amount to withdraw: "))
            print(account.withdraw(withdrawal_amount))
        elif choice == 3:
            print(account.get_balance())
        elif choice == 4:
            print(account.transaction_history())
        elif choice == 5:
            break
        if choice not in [1, 2, 3, 4, 5]:
            print("Invalid choice. Please try again.")

    print("Thank you for using the bank account system.")

main()
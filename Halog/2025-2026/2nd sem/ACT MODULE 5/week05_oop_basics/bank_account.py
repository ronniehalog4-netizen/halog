class BankAccount_rbh:
    def __init__(self, account_name, balance):
        self.account_name = account_name
        self.balance = balance
    
    def deposit_rbh(self, amount):
        self.balance += amount
        print("Deposit successful")
    
    def withdraw_rbh(self, amount):
        if amount <= self.balance:
            self.balance -= amount
            print("Withdrawal successful")
        else:
            print("Insufficient balance")
    
    def display_balance_rbh(self):
        print("Balance:", self.balance)

account_rbh = BankAccount_rbh("Juan", 5000)
account_rbh.deposit_rbh(1000)
account_rbh.withdraw_rbh(2000)
account_rbh.display_balance_rbh()

class Bank:
    # constructor
    def __init__(self, name):
        self.name = "Chhorvorn"
        self.__secret = "2007"
        self.__balance = 10000

    def display_balance(self, name, secret):
        if name == self.name and secret == self.__secret:
            print(". Your remaining balance is:", self.__balance)
        else:
            print("Invalid")

# deposit
    def deposit(self, name, secret, amount):
        if name == self.name and secret == self.__secret:
            self.__balance += amount
            print("  Deposit successful!")
            print(". Remaining balance:", self.__balance)
        else:
            print("Invalid credential")

#withdraw
    def withdraw(self, name, secret, amount):
        if name == self.name and secret == self.__secret:
            if amount <= self.__balance:
                self.__balance -= amount
                print("  Withdraw successful!")
                print(". Remaining balance:", self.__balance)
            else:
                print("Insufficient balance")
        else:
            print("Invalid credential")

# transfer
    def transfer(self, name, secret, amount, to_user):
        if name == self.name and secret == self.__secret:
            if amount <= self.__balance:
                self.__balance -= amount
                print(f"  Transferred {amount} to {to_user}")
                print(". Remaining balance:", self.__balance)
            else:
                print("Insufficient balance")
        else:
            print("Invalid credential")

# payment
    def payment(self, name, secret, amount, service):
        if name == self.name and secret == self.__secret:
            if amount <= self.__balance:
                self.__balance -= amount
                print(f"  Payment to {service} successful!")
                print(". Remaining balance:", self.__balance)
            else:
                print("Insufficient balance")
        else:
            print("Invalid credential")

    # destructor
    def __del(self):
        print("Bank Exiting")



# object creation
my_bank = Bank("Chhorvorn")

# test methods
my_bank.display_balance("Chhorvorn", "2007")
my_bank.deposit("Chhorvorn", "2007", 1000)
my_bank.withdraw("Chhorvorn", "2007", 500)
my_bank.transfer("Chhorvorn","2007", 500, "YunWook")
my_bank.payment("Chhorvorn", "2007", 300, "Payment")
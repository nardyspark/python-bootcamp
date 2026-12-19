# Track: Personal Banking System
# Build every part in this one file.

# BankAccount
# TODO: BankAccount(account_number, owner, balance=0) stores all three values
# TODO: deposit(amount) adds to balance
# TODO: withdraw(amount) takes from balance
# TODO: rename(new_owner) raises ValueError for a blank owner, then saves the stripped owner
# TODO: __str__ returns "A001 Ana Reyes (PHP 5,000)"
from abc import ABC, abstractmethod
class InsufficientFundsError(Exception):
    ...
class NegativeDepositeAmount(Exception):
    ...
class BankAccount(ABC):
    def __init__(self, account_number, owner, balance:int=0):
        self.account_number = account_number
        self.owner = owner
        self._balance= balance

    def deposit(self, amount):
       # self.balance=amount
        if amount<=0:
            raise NegativeDepositeAmount()
        else:
            self._balance+=amount

    def withdraw(self, amount):
        final_amount = amount+self.calculate_fee()
        if final_amount <= 0:
            print("invalid input")

        elif final_amount > self._balance:
            raise InsufficientFundsError()
        else:
            self._balance-=final_amount
    def rename (self, new_name):
        if new_name=="":
            print("invalid input")
        else:
            self.owner = new_name
    def __str__(self) -> str:
        return f"Account Number: {self.account_number} Account Name: {self.owner} Balance: {self._balance}"

    @abstractmethod
    def calculate_fee(self):
        raise  NotImplementedError()
class SavingsAccount(BankAccount):

    def calculate_fee(self):
        return 0

class CurrentAccount(BankAccount):

    def calculate_fee(self):
        return 15

class Debit(BankAccount):
    def calculate_fee(self):
        return 20

ana = Debit(account_number="A001",owner="Ana Reyes", balance=500)  # TODO: BankAccount("A001", "Ana Reyes", 5000)
ben = SavingsAccount(account_number="A002",owner="Ben Cruz", balance=1200)  # TODO: BankAccount("A002", "Ben Cruz", 1200)

ana.withdraw(100)
ana.deposit(500)
ana.rename("Minard Saladino")

print(ana)
print(ben)

"""
Encapsulation is the process of combining data and methods into a single unit(class) and controlling access to an object's internal data.

Python uses naming conventions for attributes access: 
1. Public: name
2. Protected: _name
3. Private: __name
"""
class BankAccount:

    def __init__(self, balance):
        self.__balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount

    def get_balance(self):
        return self.__balance


account = BankAccount(1000)

account.deposit(500)

print(account.get_balance())
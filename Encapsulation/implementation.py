'''
How is Data hiding implemented using name mangling to make attributes less accesible from 

Data hiding is implemented using name mangling to make attributes less accessible from outside the class . Atrributes prefixed with double underscores
are internally renamed to include the class name, which discourages direct access.

'''

class BankAccount:
    def __init__(self, balance):
        self.__balance = balance

    def deposit(self, amount):
        self.__balance +=amount
        print(f"{amount} is deposited")

    def get_balance(self):
        return self.__balance

acc = BankAccount(1000)

print(acc.get_balance())

acc.deposit(200)

print(acc.get_balance())
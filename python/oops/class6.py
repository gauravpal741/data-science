"""
Encapsulation : the binding/wrapping of data member and member function into a single unit(class) 

Encapsulation means binding data (variables) and methods (functions) together inside a class and controlling how that data can be accessed or modified.

=> Data Validation 
"""

class Bank:
    def __init__(self, name, account_number, balance):
        self.name = name
        self.account_number = account_number
        self.__balance = balance

    def check_balance(self):
        print(self.__balance)

b1 = Bank("Admin", 12345, 10000)
# b1.__balance = 20000 # attributes
# b1.check_balance()
# Name Mangling 
b1._Bank__balance = 2000
print(b1._Bank__balance)

# def __main__():
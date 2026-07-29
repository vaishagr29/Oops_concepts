'''
__init__ method in python is a special constructor method that automatically runs when a new object a a class is created 
it is used to initialize he objects attributes with default or user provided values. It is similar to constructors in other 
OOP Languages like java or C++

'''

class Person:
    def __init__(self, name):
        self.name=name
p=Person("Vaishnavi")
print(p.name)
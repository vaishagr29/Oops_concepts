'''

Class is a user-defined datatype which defines its properties and its functions. 
Class is the only Logical representation of the data. For example, Human beign is a class.
The body parts of a human beign are its properties, and the actions performed by the body parts of a human being are its functions. 
The class does not occupy any memory space till the time an object is instantiated

Class is a blue print for creating objects, defining their properties and methods 
Object is an instance of a class 

Object is a Run-Time entity. It is an instance of the class. An object can represent a person, place or any other item. 
An object can operate on both data members and member functions.

'''

class Dog:
    print("This ia a Dog class")
    def __init__(self, name, color, sound):
        self.name=name
        self.color=color
        self.sound=sound
        print("object is created for Dog class")
    def display(self):
        print("Dog name :",self.name)
        print("Dog color :",self.color)
        print("Dog sound :",self.sound)


obj=Dog("brownie","black","Woof Woof..")
obj.display()


'''what are class methods in Python?

Class methods are methods that are bound to the class rather than its instances. They take the class itself as the first parameter, conventionally named cls, instead of self.
clas. methods are defined using the @classmethod
decorator and can access or modify class-level attributes.


'''

class Demo :
    @classmethod
    def info(cls):
        print("Class Method")


'''
17. What is the difference between staticmethod and classmethod?
In Python, both @staticmethod and @classmethod @staticmethod and @classmethod are used to define methods 
that are not bound to the instance of the class (i.e., they can be called on the class itself).


Aspect

staticmethod
classmethod
Binding

Not bound to either the instance or the class.

Bound to the class, not the instance.

First Argument

Does not take self or cls as the first argument.

Takes cls as the first argument (refers to the class).

Access to Class/Instance Variables

Cannot access or modify instance or class variables.

Can access and modify class variables (but not instance variables).

'''



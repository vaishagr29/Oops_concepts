'''
What is the super() function in Python ?
super() allows access to methods of the parent class and its often used to call the parent class's constructor.

'''

class A:
    def method(self):
        print("Method in class A")
class B(A):
    def method(self):
        super().method() #call method from class A
        print("Method in class B")

class C(A):
    def method(self):
        super().method() #call method From class A
        print("Method in class C")

c=C()
c.method()
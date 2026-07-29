'''
How do you achieve operator overloading in Python?

Operator overloading lets you redefine how operators 
(like +,-,*) behave for user-defined classes. This is done by defining 
special methods (also called as Magic/dunder Methods) inside your class.

'''

class Point:
    def __init__(self,x,y):
        self.x = x
        self.y = y
    def __add__(self, other):
        return Point(self.x + other.x, self.y+other.y)
    def __str__(self):
        return f"({self.x},{self.y})"

p1 = Point(2, 3)
p2 = Point(4, 5)
print(p1 + p2)

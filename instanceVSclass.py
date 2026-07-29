'''
What is the differnce between instance variables and class variables

Instance variables belong to a specific object of a class and are defined inside methods using self (e.g., self.name) each objects gets its own copy,
so modifying one instance's variable does not affect others.

Class variable on the other hand , are defined directly inside the class but outside the methods . They are shared across all objects of that class ,
 so changing a class variable affects every instance (unless it is overridden at the instance level).

'''

class Demo:
    class_var = "shared" #class variable
    def __init__(self, val):
        self.instance_var=val #instance var


d=Demo(5)
print(d.instance_var)
print(d.class_var)
d.class_var=10
print(d.class_var)
d.instance_var=10
print(d.instance_var)

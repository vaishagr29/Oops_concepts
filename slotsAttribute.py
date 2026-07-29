'''
__slots__ attribute is used to explicitly declare the allowed instance in a class,
preventing the creation of a default __dict__ for each instance. This has two main benefits:
Memory optimization : Instances consume less memory because no per-object __dict__ is created.
Attribute restriction : Only the attributes listed in __slots__ can be assigned to instances, heloing prevent accidental creation of new attributes.


'''
class Person:
    __slots__ = ['name','age']#only these attributes are allowed

    def __init__(self, name, age):
        self.name = name
        self.age = age

p = Person("Alice",25)
p.name="Bob"  # Allowed
# p.address = "Street"  # AttributeError: 
# 'Person' object has no attribute 'address'

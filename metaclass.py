#What is metaclass in python?

'''
A metaclass is a class of a class that defines how classes behave. 
classes are instances of metaclasses
Essentially, metaclasses define the "rules" for building classes, 
much like a class defines the rules for creating objects.

'''
class Meta(type):
    # This is an empty metaclass that inherits from 'type'
    pass

class Demo(metaclass=Meta):
    # The 'metaclass=Meta' instructs Python to use the 'Meta' metaclass
    pass
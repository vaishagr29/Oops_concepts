#what are abstract classes in python
'''
Abstract class is a class that serves as a blueprint for other classes. It defines a structure that derived classes must follow but does not provide full implementation,
abstract classes cannot be instantiated directly which means they are meant to be subclassed.

'''

from abc import ABC, abstractmethod
class Animal(ABC):
    @abstractmethod
    def sound(self):
        pass
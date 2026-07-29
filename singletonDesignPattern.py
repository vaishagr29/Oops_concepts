'''
A singleton ensures that only one instance of a class exits throughout the program. Pyhton doesn't have a built-in Singleton keyword, but it can be implemented in the following ways:

'''

class Singleton:
    _instance = None
    def __new__(cls, *args,**kwargs):
        if cls._instance is None:
            cls._instance=super().__new__(cls)
            return cls.__instancecheck__

s1 = Singleton()
s2 = Singleton()
print(s1 is s2) #True

#Here, __new__ ensures only one object is ever created.


class Person:
    def __init__(self,name,accno):
        self.name = name
        self.__accno = accno #private attribute,not accessible outside class
    def getacc(self):
        return self.__accno #now accessible,indirectly
s1 = Person('sumit',90)
del s1.name
print(s1.getacc())
print(s1)
#Inheritance
class Car:
    @staticmethod
    def start(): print('car started')
    @staticmethod
    def stop(): print('car stopped.')
class ToyotaCar(Car):
    def __init__(self,brand):
        super().__init__() #to access methods of parent class
        self.brand = brand
car1 = ToyotaCar('fortuner')
car1.start()
class Fortuner(ToyotaCar):
    def __init__(self,model):
        self.model = model
car2 = Fortuner('x6')
car2.stop()
class Jarvis(ToyotaCar):
    def __init__(self, brand, model):
        super().__init__(brand)
        self.model = model
#@staticmethod: where no attribute of class is used in method
#@classmethod: where class attribute is used in method,can access or modify class state
class Person:
    name = "Anonymous"

    def change_name(cls,name):
        cls.name = name

p1 = Person()
p1.change_name('rahul')
print(p1.name)#rahul
print(Person.name)#Anonymous

class Person:
    name = "Anonymous"
    @classmethod
    def change_name(self,name):
        self.name = name

p1 = Person()
p1.change_name('rahul')
print(p1.name)#rahul
print(Person.name)#rahul

class Person:
    name = "Anonymous"

    def change_name(self,name):
        self.__name__ = name

p1 = Person()
p1.change_name('rahul')
print(p1.name)#Anonymous
print(Person.name)#Anonymous

class Person:
    name = "Anonymous"

    def change_name(self,name):
        self.__class__.name = name

p1 = Person()
p1.change_name('rahul')
print(p1.name)#rahul
print(Person.name)#rahul
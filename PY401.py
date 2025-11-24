#Procedural -> Functional --> Object-Oriented Progamming
#To map with the real world scenarios, we started using objects in code
#While functional reduced redundancy, objects improved reusability
#Before making an object, we make a blueprint of it k/a class.
#Class is a blueprint for cerating objects
#Lists and strings were objects already
#objects are aka instances of class
class Student:
    name = 'Karan'
s1 = Student()
print(s1)
print(s1.name)
class Car:
    #default constructor
    def __init__(self):#passing self arg is compulsory
        print(self)
        print("Creating a new car..")
    color = 'Blue'
car1 = Car()#parentheses to call the constructor
print(car1.color)
#All classes have a function called __init__(), which is always executed when the class is being initiated. Whenever a new object is created, constructor is invoked
#The self parameter is a reference to the current object of the class, and is used to access variables that belong to the class
class Teacher:
    college='nit' #class attribute

    def __init__(self):#if no arg is given at object creation
        pass

    #parameterised constructor
    def __init__(self,subject):
        self.sub = subject #object attribute
        print("New teacher coming..")

t1 = Teacher("IT")#data stored inside the class/obj is k/a atttribute
#the attributes at self.(attr) are 'instance attributes as they are different for every object and defined at the instance of object creation.
#but,let's say that we are creating our teacher object for same college, so we do not need to define different attributes for that at every time of object creation,we just store them in memory once,inside the constructor
print(Teacher.college,t1.sub)
#Methods are functions that belong to objects, attributes are properties of class
class Student:
    name =  "Anonymous" #if no name given, this is it!--> obj attr>class attr
    def __init__(self,name):
        self.name = name
    def welcome(self):
        print('welcome',self.name)
s1 = Student('Arjun')
s1.welcome()
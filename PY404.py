# @property lets you define computed or dependent attributes while keeping them accessible like normal attributes.
#You don’t store cgpa directly; instead, you compute it dynamically whenever accessed.
class Student:
    def __init__(self, math, physics):
        self.math = math
        self.physics = physics
        self.cgpa = (math + physics) / 2  # Fixed at initialization

s = Student(80, 90)
print(s.cgpa)  # 85

s.math = 100
print(s.cgpa)  # Still 85, WRONG! CGPA didn’t update automatically

#Now,using @property
class Student:
    def __init__(self, math, physics):
        self.math = math
        self.physics = physics

    @property
    def cgpa(self):
        return (self.math + self.physics) / 2  # Always computed when accessed

s = Student(80, 90)
print(s.cgpa)  # 85

s.math = 100
print(s.cgpa)  # 95 (Automatically updated!)

class Complex:
    def __init__(self, real, imag):
        self.real = real
        self.imag = imag

    def showNum(self):
        print(f"{self.real} + {self.imag}i")

    def __add__(self, other): #dunder functions
        return Complex(self.real + other.real, self.imag + other.imag)
num1 = Complex(2, 3)
num1.showNum()
num2 = Complex(4, 5)
num2.showNum()
num3 = num1 + num2
num3.showNum()
#Define a circle class to create a circle with radius r using constructor. Create a method to compute area & circumference.
class Circle:
    def __init__(self,r):
        self.r = r
    @property
    def area(self):
        return 3.14*self.r*self.r
    @property
    def circumference(self):
        return f"{2*3.14*self.r:.2f}"  
        #return 2*3.14*self.r
c1 = Circle(5)
print(c1.area)  # 78.5
print(c1.circumference)  # 31.4

class Employee:
    def __init__(self,name,salary):
        self.name = name
        self.salary = salary
    def getacc(self):
        return f"{self.name} has a salary of {self.salary}"
class Person(Employee):
    def __init__(self,name,salary,age):
        self.age = age
        super().__init__(name,salary)

s1 = Person('sumit',90,21)
print(s1.getacc())
print("HEllo World!")
a=5
print(type(a))
b=None
print(type(b))
#Type conversion: Interperter does it to us atuomatically
x=3
y=8.23
print(x+y)
#Type Casting is Manual
z='9'
m=7
n=int(z)
print(m+n)
p=89
print(str(p))
#result of input is always a string
#k=input("Enter anyhting: ")
#We use type casting to input int/float
string = "hi!you're doomed!!"
print(string[10:])
print(string[:3])
print(string[-16:-2])
print(string.endswith('ED'))#True/False
string = string.capitalize()#First letter
print(string[:3])
str = string.replace(' ','not')
print(str)
print(str.find('o'))#first occurence of character
#.find returns -1 if the character DNE, -ve indexing is valid for slicing only
print(str.count("oo"))#counts the occurence of substring
name = "sumit"
print(name.capitalize())
print(len(name))
age=220#nesting+indentation
if age>=18:
    if age>=90:
        print("N")
    else: print("Y")
else: print("Y")
a,b,c=1,2,3
if a>=b and a>=c: print(a) 
elif b>=c: print(b)
else: print(c)
print("Sumit",end=' ')#for same line printing
print("Sharma")
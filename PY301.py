f=open('file.txt')
print(f)
print(f.read())
f.close()
f=open('file2.txt')
#f.readline()#line by line
print(f.readline((15)))#no. of characters
f.close()

#reading,writing occurs through pointers
f = open('file3.txt','r+')
f.write('djfc sdl aksjnd')#.write overwrites from start, fileptr at start of file
print(f.read())
f.close()

f = open('file1.txt','a')#adds to the end of file, fileptr at end of file
f.write('\nabcdefghijklmnopqrstuvwxyz is a new line')
f.close()

with open('file1.txt') as f:
    data = f.read()
    print(data)
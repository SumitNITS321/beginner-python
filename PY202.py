list = ['A','Z','X','C','S','E','C','S','E','C','S','E','L','T','U','O',]
for i in list:
    if i=='S':
        print(':)')
        break#try commenting me
    print(i)
else: print('H')#works only when loop is fully traversed from start to end
#pass is a nulll statement that does nothing. It is used as a placeholder for future code.
for i in range(100): pass
fact = 1
for i in range(1,8):
    fact*=i
print(fact)
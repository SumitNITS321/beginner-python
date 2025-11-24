num = [1,2,3,4,]
x=3
i=0
while i< len(num):
    if num[i]==x:
        print("At idx",i)
        break
    else: print("...")
    i+=1
char = ['A','Z','X','C','S','E','L','T','U','O',]
i=0
while i<len(char):
    if char[i]=='A' or char[i]=='I':
        i+=1
        continue
    print(char[i])
    i+=1
i=0
sum=0
while i<10:
    sum+=i
    i+=1
print(sum)
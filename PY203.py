#default arguments are given from last
def add(a,b=0,c=1):
    print(a+b+c)
add(9)

def show(n):
    if n==0: return
    print(n,end=' ')
    show(n-1)
show(9)

def fact(n=6):
    if n==1: return 1
    else: return n*fact(n-1)
print(fact())#callstack fashion


#print all elements in a list

def getList(list,idx=0):
    if(idx==len(list)): return
    print(list[idx])
    getList(list,idx+1)
list = ['Z','X','C','V','B','N','M']
getList(list)
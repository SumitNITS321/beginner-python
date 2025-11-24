list = [1,2,3,4,5,6,7,8,9,10,9,8,7,6,5,4,3,2,1]
list.append(0); print(list)
list.sort(); print(list)
list.sort(reverse=True); print(list)
list.reverse(); print(list)
list.insert(0,0); print(list)
lst=['Abhijeet','Sumit','Chiranjeet']
lst.sort(); print(lst)
lst.pop(2); print(lst)

tup = (1,2,3,4,'Sumit','Shanu','Sumit')
print(tup.index('Sumit'));#returns index of forst occurence
print(tup.count('Sumit'))
list = [1,4,7,10]
copy = list.copy()#returns a shallow copy
rev = copy.reverse()
if copy==rev: print('Palindrome')
list = [1,2,3,4,5,6]
for i in list: print(i,end=' ')#pattern questions
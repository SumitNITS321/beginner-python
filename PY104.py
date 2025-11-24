#Set is the collection of unordered items. Sets are mutable, their elements are unique and immutable.
set1 = {1,2,3,4}
set2 = {1,1,1,1}#will resolve to {1}
print(len(set2)); print(set2)
set3 = {}; print(type(set3)); set4 = set()#empty set
#can add/remove elements but not change
set1.add(6); print(set1)
set1.remove(2); print(set1)
print(set1.pop()); print(set1)#removes a random value
#set1.remove(8)->key error and set1.add([1,9])->Type error:unhashable type 'list'
set2.clear(); print(set2)
set2 = {2,3,5,6,7,8}
print(set1.union(set2))
print(set1.intersection(set2))

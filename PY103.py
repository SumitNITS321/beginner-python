#Lists cannot act as dictionary keys, strings and tuples can
#Dictionaries are unordered, mutable but do not allow duplicate keys
info = { 'name':'ok','sub':'ok',8722:'ok'}
print(info['sub'])#Keyerror if the key DNE
info['roll']='ok'#inserting a new key-value pair
student = { 'name':'Sumit','marks':{'phy':96,'chem':91,'mat':98}}#nesting
print(student['marks'])
print(student['marks']['mat'])
print(info.keys())
print(list(info.keys()))
print(len(info))
print(info.values())
print(list[student.values()])
print(info.items())#returns key-value pairs as tuple
pairs = list(info.items())
print(pairs[0])
print(info.get('name'))#returns the value of the key
info.update({'born':'ok'});print(info)
dict = {'table':['a piece of furniture','list of figures']}
print(dict.items())
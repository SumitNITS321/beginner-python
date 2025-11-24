import os
f = open('sample.txt','x')#x creates a file and opens it for writing
f.close()
#close the file brfore deleting
#PermissionError: [WinError 32] The process cannot access the file because it is being used by another process: 'sample.txt'
os.remove('sample.txt')


with open('file5.txt','r+') as f:
    f.write('Python Java Python Java Python Java Python Java Python')
f.close()

with open('file5.txt','r') as f:
    data = f.read()
new_data =  data.replace('Java','Python')
print(new_data)
f.close()

with open('file5.txt','w') as f:
    f.write(new_data)
f.close()

#search if a word exists in a file or not
with open('file5.txt','r') as f:
    data = f.read()
    if data.find('Java')!= -1: print('found')
    else: print('Java not found')
f.close()

rec = 'C++ Java Python\n C++ Java Python\n C++ Java Python\n C++ Javascript Python'

def check_ifExist():
    word = 'Javascript'
    data = True
    line = 1
    with open('file6.txt','r+') as f:
        f.write(rec)
        while data:
            data = f.readline()
            if word in data: 
                print(line)
                return
            line+=1
    return -1
check_ifExist()
f.close()
# #remove all commas in a csv file
# with open('char.csv','r+') as f:
#     data = f.read()
#     char =''
#     for i in range(len(data)):
#         if data[i]==',':
#             f.write(char)
#             char = ''
#         else:
#             char += data[i]
# f.close()
#find the list of numbers
with open('num1.csv','r+') as f: pass
    # data = f.read()
    # num =''
    # for i in range(len(data)):
    #     if data[i]==',':
    #         f.write(char)
    #         num = ''
    #     else:
    #         char += data[i]

f.close()
# #find even numbers
# count=0
# with open('num2.csv','r+') as f:
#     data = f.read()
#     nums = data.split(',')
#     for val in nums:
#         if(int(val)%2==0): count+=1
# print(count)
# f.close()



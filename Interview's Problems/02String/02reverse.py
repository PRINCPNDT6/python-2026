str = 'Prince Sharma'
 
# for char in str.split(' '):
#     revStr += char
strList = list(str.split(' '))
 

# print(strList)

revList = []
index = len(strList)
while index >= 1:
    revList.append(strList[index])
    index -= 1

revStr = str(revList)
print(revStr)

 

# listOne = [1, 2, 3]

# num = len(listOne)
# while num >= 1:
#     print(num)
#     num -= 1



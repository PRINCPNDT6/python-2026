str = 'Prince Sharma'
revStr = ''
 
# for char in str.split(' '):
#     revStr = char + revStr
# strList = list(str.split(' '))
 

# print(strList)

index = len(str)-1
while index >= 0:
    # print(index)
    revStr = revStr + str[index] 
    print(str[index])     
    index -= 1

 
print(revStr)

 

# listOne = [1, 2, 3]

# num = len(listOne)
# while num >= 1:
#     print(num)
#     num -= 1



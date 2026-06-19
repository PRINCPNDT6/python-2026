# lambda Function

# add = lambda a, b : (a +2) * (b+2)
# print(add(10, 0))


list1 = [1, 2, 3, 4]
list2 = [2, 5, 7, 3, 2]

#Find comman element in list1 & list2
commanList = []

def commanListFunc(list1, list2):
    for element in list1:
        if element in list2 and element not in commanList:
        # if element in list1 and element in list2:
        # if element in list1 or element in list2:
            commanList.append(element)
    print(commanList)

# commanListFunc(list1, list2)

#List Comprehension
 
commanListComp = [item for item in list1  if item in list2]
# print(commanListComp)



#List Union

def Union(list1, list2):
    unionList = []
    # for item in list1+list2:
    for element in list1:
        if element not in unionList:
            unionList.append(element)
    
    for element in list2:
        if element not in unionList:
            unionList.append(element)

    print(unionList)

# Union(list1, list2)

#List comprehension
# unionListCom = [ item for item in list1 and for item in list2  ]
# print(unionListCom)

#Find Dublicate

OneList = [1, 3, 2, 6, 2, 45, 7, 1, 78, 1, 9, 3, 45]

empList = []

#Method One 
for item in OneList:
    if item not in empList:
        empList.append(item)
        pass

# print(empList)

#Method Two
#Frequency

empDict = {}

for item in OneList:
    if item in empDict:
        empDict[item] += 1
    else:
        empDict[item] = 1

# print(empDict)

#Duplicate 
dubList = []
uniqList = []
correctList = []

for keys, values in empDict.items():
    if values > 1:
        dubList.append(keys)
    else:
        uniqList.append(keys)

    if keys not in correctList:
        correctList.append(keys)
     
# print(f"Dublicate List: {dubList}")

# print(f"Unique List: {uniqList}")

# print(f"correctList List: {sorted(correctList)}")



#find the most frequent elements in List

numbers = [1,2, 3, 3, 2, 3, 4, 3,  5, 5, 3, 5, 2, 7, 2, 6,]

listDict = {}

for item in numbers:
    if item in listDict:
        listDict[item] += 1
    else:
        listDict[item] = 1

# print(listDict)

valuesList = []
max_count = 0
most_freq = None

for keys, values in listDict.items():
    # print(keys, values)
    if values > max_count: # first time kelie max_count ko m 0 lelunga or fir ise update kr denge 
        max_count = values # yaha se max_count ko update krna hai kyuki sari values max_count se compare kregi or values ki value max_count me chali jaygi 
        most_freq = keys # or vo key most_freq me rahegi jiski value max_count se badi rahegi 

# print(most_freq)
 
 
sumList = []
total = 0
for item in numbers:
    total += item

sumList.append(total)

print(sumList)















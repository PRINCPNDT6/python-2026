listOne = [1, 2, 3, 42, 3, 6, 2, 1, 2, 9]
freqList = {}

for num in listOne:
    if num in freqList:
        freqList[num] += 1
    else:
        freqList[num] = 1

print(freqList)

dupList = []
uniqList = []
correctList = []
for key, values in freqList.items():
    # print(key, values)
    correctList.append(key)
    if values >= 2:
        dupList.append(key)
    else:
        uniqList.append(key)

print(correctList)
print(uniqList)
print(dupList)

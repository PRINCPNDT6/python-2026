#set opertions 

#adding elements
numbers = {1, 2, 3,4 }
# numbers.add(100)
# numbers.append(100) #'set' object has no attribute 'append'
# print(numbers)
# print(numbers)

#removing elements
fruits = {'apple', 'mango', 'banana'}
fruits.remove('banana')
# fruits.remove("orange")
fruits.discard("orange")
# print(fruits)

list1 = [1, 2, 3]
# list1.add("prince") #  'list' object has no attribute 'add'
list1.append("prince")
# print(list1)


#Union Method , sabhi elements but ek bar
setOne = {1, 2, 3}
setTwo = {2, 3, 4}
unionSet = setOne.union(setTwo)
unionSet = setOne | setTwo
# print(unionSet)

#Intersection Method , only unique elements
setThree = {1, 2, 6, 3}
setFour = {2, 3,6 , 7, 4}
InterSet = setThree.intersection(setFour)
InterSet = setThree & setFour
# print(InterSet)

#Diference 
s1 = {1, 2, 4, 100, 3}
s2 = {2, 4, 7, 3, 6, 3, }
# setDiff = s1.difference(s2)
setDiff = s1 - s2 # diff alternative
print(setDiff)

#Symmertic Diff - element in either set but not in both
st1 = {1, 2, 4, 3}
st2 = {2, 4, 7, 3, 6, 3, }
setSymDiff = st1.symmetric_difference(st2)
 
print(setSymDiff)

set1 = {1, 2, "rgg"}

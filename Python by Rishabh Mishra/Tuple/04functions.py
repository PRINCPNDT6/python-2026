#Tuple method

#1 count()
colors = ('blue', 'red', 'yellow', 'green')
# print(colors.count('red'))

#index
# print(colors.index('red'))

#Tuple Function
numbers = [2, 7, 1, 5]

#len()
# print(len(numbers))

#sum
# print(sum(numbers))

#max
# print(max(numbers))

#min
# print(min(numbers))

#sorted
sordetList = sorted(numbers) # tuple is now list
sortedNumbers = tuple(sordetList)
# print(sortedNumbers)

#Packed Tuple

age = 20
name = 'Prince'
course = 'BCA'

# print(name, age, course)

stuOne = name, age, course
# print(stuOne)

stuOnename, stuOneage, stuOnecourse = stuOne
# print(stuOnename)
# print(stuOneage)

#paked List
a = 'prince sharma'
b = 317
listt = [a, b]

name, age, = listt
# print(name)

list2 = ['abhishek', 333]

name2, roll2 = list2
# print(name2)

#Modifing Tuple

tuple_Numbers = (1, 2, 3)
print(tuple_Numbers[0])
# tupls[0] = 100 #'tuple' object does not support item assignment

#How to mutate/modify a tuple
tup_List = list(tuple_Numbers)
tup_List[0] = 100
tuple_Numbers_Modify = tuple(tup_List)
print(tuple_Numbers)
print(tuple_Numbers_Modify)






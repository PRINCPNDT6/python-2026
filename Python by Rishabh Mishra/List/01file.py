my_list = [1, 2, 3]
# print(my_list)
# print(type(my_list))

my_list2 = [1, 2, "Prince", 2.3, True, None]
# print(my_list2)
# print(type(my_lis2))

my_list3 = [1, 2, ["ppro", 2, 4, ["oowe", 23, 5], 3, 6], "Prinfe", 3]

# print(my_list3[2][3][0]) #Output = oowe
# print(my_list3[2][3][-1]) #Output = 5 # list ke 2 index wali list me, 3 index wali list me last element 

# List Slicing

# list_name[start : stop : step]

# print(list_name[::-1]) # reverse list
# list[1] = "kj"

# 1. append()
list = ["apple", "banana", "apple"]
list.append("cherry") # insert element at the end of list
# print(list)

#2. extend()
# list.extend(my_list3) # list me my_list ko insert krna
# print(list)

#3. insert()
list.insert(0, "Mango") # insert element at 0 index 

#4.remove()
list.remove("Mango")  #remove element from list

#5. clear()
# list.clear() # remove all element

#6. finding index
# print(list.index("cherry"))

#6. finding index within a range 
# print(list.index("cherry", 1)) # find index after 1 position

#count

# print(list.count("apple"))
print(list)

#sorting
number = [1, 0, 46, 23]
# number.sort()

number = [1, 0, 46, 23]
# number.sort(reverse=True)
# print(number)

# number.pop(1)

# number.pop()

#copy

# does not affect the original
# copyNumber = number.copy()
# print(number)
# print(copyNumber)

#Join List

list1 = [1, 2, 3]
list2 = ["a", "b", "e"]

#1. concatenate method
list3 = list2 + list1
print("concatenate method", list3)

#2. using append method
for num in list1:
    list2.append(num)
print("append method", list2)


#3. using extend method
list2.extend(list1)
print("extend method", list2)


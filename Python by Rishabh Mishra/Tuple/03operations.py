#concate
tup1 = ("prince", 1)
tup2 = ("Sharma", 2)
tup3 = tup1+tup2
# print(tup3) # ["prince", 1, "Sharma", 2]

#Repetition
tuple = ("Hello", "Prince" ) * 3
tuple = (1, 2, 3 ) * 3
# print(tuple)  

#checking for an item
# print("prince" in tup1) #True

a = "sharma" in tup2
# print(a) #  False

fruits = ('mango', 'apple', 'banana', 'cherry')

fruit = 1

# while fruit <= len(fruits)-1:
while fruit < len(fruits):
    print(fruits[fruit])
    fruit += 1

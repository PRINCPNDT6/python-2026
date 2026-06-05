# --------------
# Normal 
squares = []

for i in range(1, 6):
    squares.append(i * i)

# print(squares)

# ---------------

# List Comprehansion
squares = [i * i for i in range(1, 6)]
# print(squares)

# ---------------
# Normal
even = []

for i in range(1, 11):
    if i % 2 == 0:
        even.append(i)
# print(even)

# List Comprehansion
# list =  [expression for item in iterable if condition]
even = [i for i in range(1, 11) if i % 2 == 0] # i as it is print hoga but condition check krenge 
# print(even)

# ----------------
# Normal list
names = ["prince", "madhav", "rohan"]

Normal_list = []
for name in names:
    Normal_list.append(name.upper())
# print(Normal_list)


# List Comprehansion

Comprehansion_list = [name.upper() for name in names]
# print(Comprehansion_list)


my_list = ['apple', 'mango', 'cherry']

upper_Name = [name.upper() for name in my_list]

print(upper_Name)

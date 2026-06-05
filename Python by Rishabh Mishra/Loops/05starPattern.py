# 1. Print in the same line
# print("Hello", "Prince", sep= " * ", end=" ")
# print("Sharma")

# i = 1
# while i< 4:
#     # print(f"hello madhav {i}")
#     print(f"hello madhav {i}", end= " ")
#     i += 1

#2. Print star patterns 
# Method .1
i = 5
while i > 0:
    for j in range(1, i+1):
        print("*", end=" ")
    i -= 1
    print()
#OutPut

# * * * * * 
# * * * * 
# * * * 
# * * 
# * 
 

# Method .2
for i in range(5):
    for j in range(1, i+1):
        print("*", end=" ")
    print()
#OutPut
# * 
# * * 
# * * * 
# * * * * 

# Method .3
for i in range(5, 0, -1):
    for j in range(1, i+1):
        print("*", end=" ")
    print()
    #Output
    
# * * * * 
# * * * 
# * * 
# * 
 
#Pyramid star pattern
rows = 5

for i in range(1, rows + 1):

    # print spaces
    for j in range(rows - i):
        print(" ", end="")

    # print stars
    for k in range(i):
        print("* ", end="")

    print()
    #Output
#     * 
#    * * 
#   * * * 
#  * * * * 
# * * * * * 

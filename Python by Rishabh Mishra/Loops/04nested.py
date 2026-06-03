# Outer_loop:
#     inner_loop: # ye kitni baar loop hoga ye outer loop pr depends krta hai
#         block of code for inner_loop
#     block of code for outer_loop



# for num in range(1, 4):
#     print(num)

# print number from 1 to 3 for 3 times
# for i in range(3):
#     print("outer loop iteration no:", i)
#     for num in range(1, 4): # ye kitni bar run hoga vo outer loop pr depend krta hai 
#         print(num)
#     print('---')
 
#While loop

# i = 0
# while i < 4:
#     for j in range(1, 4):
#         print(j)
#     i += 1


# i = 0
# while i < 4:
#     j = 0
#     while j < 4:
#         print(j)
#         j += 1
#     print("---")
#     i += 1

# -------------------
# Print prime numbers between range of 2 to 10 using nested loop:
 
for num in range(2, 10):
     for i in range(2, num):
        if num % i == 0:
            break
     else:
        print("Prime number", num)


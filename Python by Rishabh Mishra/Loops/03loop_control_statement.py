#1. pass statement

# count = 5
# while count > 0:
#     # ---------------
#     if count == 3:
#         pass #jb ye true me aa gya to else me nahi jayga, ye jayga line 12 me 
#     else:
#         print(count)
#         # pass
#     #------------------ 
#     count -= 1 

# count = 5
# while count > 0:
#     # ---------------
#     if count == 3:
#         continue #stop and continue again from condition ye ab line 15 me jayga count = 3 ke sath and ye kabhi line 23 me nahi jayga to ye count = 3 hi rahega and again and again count == 3 me hi loop hota rahega
#     else:
#         print(count)
#          
#     #------------------ 
#     count -= 1 # continue ke baad ye kabhi yahaa aaya hi nahi to ye count = 3 ke lie infinity ho jata hai


# count = 5

# while count > 0:
#     if count == 3:
#         pass # stop only for count = 3; it's not go for else statement, it's jump on the line no 34
#     else:
#         # print(count)
#          
#     count -= 1

# #2. Break statemant

# for i in range(5):
#     if i == 3:
#         break # stop  and return 
#     print(i)

# # 3. Continue statement

# for i in range(5):
#     if i == 3:
#         continue # stop only for 3 and start again from condition , jaha  i = 4 ho jayga and ab ye i == 3 me nahi jayga 
#     print(i)

for i in range(5):
    if i == 3:
        pass 
    print(i)

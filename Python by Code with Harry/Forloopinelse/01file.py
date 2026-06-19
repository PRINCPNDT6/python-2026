for i in range(1, 11):
    print(i)
     

else:
    print("Sorry here is no i",i)


for i in range(0, 11):
    print(i)
    if i == 4:
        break

else:
    print("Sorry here is no i",i)



# for i in []:
#     print(i)

# else:
#     print("Sorry here is no i",i)

i = 0
while i<7:
    print('print i while program does not break', i)
    # if i == 4:
    #     break
    i += 1
    if i == 4:
        break

else:
    print("Print i after break the loop ", i)
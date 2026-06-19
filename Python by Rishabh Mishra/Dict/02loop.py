
dictOne = {'name':'prince', 'roll':317}

for key in dictOne:
    # print(key) # only key 
    # print(dictOne[key]) # only value
    pass


for value in dictOne.values():
    # print(value) #only valuse
    # print(dictOne[value]) error
    pass

for x, values in dictOne.items():
    # print(value, x)
    pass

# print(dictOne.name)
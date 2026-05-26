
def total(*numbers): #Store arguments in the form of Tuple, so we can loop it 
    sum = 0
    for i in numbers:
        sum = sum + i
    return sum
studentOne = total(89, 82, 73,84)
studentTwo = total(89, 72, 93,64)
print(studentOne)
print(studentTwo)


def total(numbers):
    sum = 0
    for i in numbers:
        sum = sum + i
    return sum;
# studentThree = total(23, 34, 26, 67) # can't acess 

studentThreeMarks = (23, 34, 26, 67)
studentThree = total(studentThreeMarks)
print(studentThree)

studenFoureMarks = (23, 34, 26, 67)
studentFour = total(studenFoureMarks)
print(studentFour)

# studentThreeMarks = "Prince" 

# /////////////////////////////
# (*args) => can only concatenate tuple (not "int") to tuple
# def num(*nums):
    # sum = nums + 1 #can only concatenate tuple (not "int") to tuple
# print(sum)

# num(2, 0)
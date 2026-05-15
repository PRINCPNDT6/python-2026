x = 99

def funcThree():
    # global x
    x = 1
    print("x from funcThree():", x)
    # x = 88
funcThree()

print("x from Global", x)


def funcFour():
    global x
    x = x + 2
    print("x from funcFour()", x)
print("x from Global", x)
funcFour()
print("x from Global after using Global keyword: ", x)
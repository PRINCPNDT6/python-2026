def square(number, num):
    print('number from def',number ** num)
    return number ** 2


result = square(2, 2)
print('result from return', result)

print(square(3, 2))
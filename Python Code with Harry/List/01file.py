marks = [23, True, "Prince", " ", 3, 5]

print(marks)

print(marks[0])
print(marks[1])
print(marks[2])

marks[2] = 'prince'

print(marks)

print(marks[0])
print(marks[1])
print(marks[2])

print(marks[-2]) # len(marks)-2 => 3 - 2 => 1 => marks[1]
# print(type(marks))
# print(type(marks[1]))
# print(type(marks[2]))

if 'Prince' in marks:
    print('yes')
else:
    print("no")


#Same thing applies for strings as well!!
if "rin" in 'Prince':
    print("Yes")
else:
    print("No")

print(marks[0:2])
print(marks[1:4])
print(marks[1:4:2])
print(marks[:4])
print(marks[1:])

#List Comprehension

lst = [i+2 for i in range(4)]
print(lst)

lst = [i+2 for i in range(4) if i%2 == 0]
print(lst)
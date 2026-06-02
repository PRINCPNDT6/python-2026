# def average(a, b, c = 2):
#     print("The average is:",(a+b+c)/2 )

# average(a = 2, b = 8) #!important


def average(*numbers):
    print(type(numbers))
    sum = 0;
    for i in numbers:
        sum = sum + i
    print("Average is: ", sum/len(numbers))
average(1, 3, 4, 4)


def name(**Name):
    print(type(Name))
    print("Hello ", Name['fname'], Name['mname'], Name['lname'])

name(fname = 'Prince', mname = 'Kaushik', lname = 'Sharma')


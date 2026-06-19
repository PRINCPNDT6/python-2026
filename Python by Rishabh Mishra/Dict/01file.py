#Syntax: 

my_dict = {'name':'prince',
           'roll':317
           }
print(my_dict)
print(type(my_dict))
# print(my_dict['name'])


#Method 2. Using dict() constructor

person = dict(name = 'prince', age= 20, grade = ' A')
print(person)
print(type(person))


#Method -3 using list of tuples

person2 = dict([
    ('name', 'prince'),
    ('city', 'meerut'),
    ('age', 20),
])               

print(person2)
print(type(person2))
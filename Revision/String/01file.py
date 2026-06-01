# string is a sequesce of Character and it is a collection of character.
# It used to store in single, double and triple Qoutes

name = 'prince'
print(name)
print(type(name))

print("It's, Hello World") #double string 
print('Hello World')
print(''' "Hello World", 'This is triple Qoutes' ''') # triple string
print(" \"Hii ")

# Formatted Strings
# 1. Old Style formatting -%Operator

name = 'prince'
age = 20

print("My name is %s and I am %d year old" % (name, age))
# %s and %d are placeholder for string as name and age  

# 2. str.format()
# you can reference variable by index or keyword
print("My name is {0} and My age is {1} ".format(name, age))
print("My name is {1} and My age is {0} ".format(name, age))
print("My name is {name} and My age is {age} ".format(name = 'sharma', age = '20'))

# 3. F -String
# Syntax: f" string {vriable}"

print(f" my name is {name} and i am {age} year old")
print(f" my name is {name} and i will be  {age + 5} year old after 5 year ")

# Escape Chracters

print('Hello\nWorld') #\n for new line
print('Hello\tWorld') #\t for tab

print(" \"Quotes\" and 'single qoutes' can be tricky.") #print single and double qoutes

a = 'Hello'
# it checks 'ell' is  in a And -its true
if 'ell' in a: 
    print('yes')
else:
    print('no')

# it checks k is not in a And -its true
if 'k' not in a: 
    print('yes')
else:
    print('no') 

#row string
print(r'Hello\nworld') # Output - Hello\nworld
print(r'Hello\tworld') # Output - Hello\tworld
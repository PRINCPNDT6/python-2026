# child function acess value from parent functions

name = 'prince'
def test():
    name = 'riya'
    if True:
        name = 'Dubey'
        print(name)
    print(name)


test()
print(name)

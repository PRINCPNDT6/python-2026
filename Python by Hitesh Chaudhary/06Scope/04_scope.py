x = 99

def f1():
    x = 88
    def f2():
        # child function acess value from parent functions
        print(x)
    # return f2()
    return f2
f2result = f1()
f2result()

# f2result = f1()()
# print(f2result) #wrong method


def chaiCoder(num):
    # num  yaha ek variable ki trah kam krta hai 
    #  num = chaiCoder(num)
    def actual(x):
        return x ** num
    return actual
    # print(actual(3))

f = chaiCoder(2)
g = chaiCoder(3)
 
print(f(3))
print(g(3))


def f1(a):
    def f2(b):
        def f3(c):
            return a * b * c
        return f3
    return f2
# resultf2 = f1(2)
# resultf3 = resultf2(3)
# print(resultf3(4))

result = f1(2)(2)(3)
print(result)


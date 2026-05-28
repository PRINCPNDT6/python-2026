l = [1, 2, 3, 2, 4 ,5, 6]
print(l)
# l.append(7)
# l.insert(1, 31)
# l.sort()
# l.sort(reverse=True)
# l.reverse()
# print(l.index(1)) # kyunki 1, [0]index pr hai 
# print(l.count(2))
m = l # m = l.copy()
m[0] = 0
print(l)

l.extend(m)
print(l)
                  



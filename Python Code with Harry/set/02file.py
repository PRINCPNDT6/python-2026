s1 = {1, 2, 34, 32, 54}
s2 = {32, 2, 54, 23, 5}
# print(s1.union(s2)) # all
# print(s1.intersection(s2)) # common
# print(s1, s2)

# s1.update(s2) # s2 into s1
# print(s1, s2)
print(s1.difference(s2))
print(s1.symmetric_difference(s2)) # common value ko bahar nikal dega 
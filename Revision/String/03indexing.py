name = 'prince '
# index 0 = p 
# index 1 = r 
# index 2 = i 
# index 3 = n 
# index 4 = c 
# index 5 = e 
# index 6 =' '
print(name[0]) 
print(name[1])
print(name[2])
print(name[3])
print(name[4])
print(name[5])
print(name[6])

# -ve index
# len(name) - negative index
# 7-6 =>1 = r

# len(name) - negative index
# 7-1 =>6 = ' '

# index -7= p
# index -6= r
# index -5= i
# index -4= n 
# index -3= c #third last
# index -2= e #second last
# index -1=' '

# name[0]  and name[-6] = r
print(name[0], name[-7])
print(name[1], name[-6])
print(name[2], name[-5])
print(name[3], name[-4])
print(name[4], name[-3])
print(name[5], name[-2])
print(name[6], name[-1]) #Blank space is also a char
# print(name[0], name[-3])
 
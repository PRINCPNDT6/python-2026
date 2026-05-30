countries = ('spin', 'Italy', 'India', 'England')

temp = list(countries)
temp[0] = 'Japan'
temp.append("US")
temp.pop()
print(temp.index('India'))
countries = list(temp)
print(countries)

print(countries.count('India'))

if 'India' in countries:
    print("yes")
else:
    print("NO")
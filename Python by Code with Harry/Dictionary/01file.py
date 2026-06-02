dict = {
    'name': 'prince',
    'empId': '317',
    12: 'iowei'
}

# print(dict['name'])
# print(dict.get('name'))
# print(dict['lastname'])
# print(dict.get('lastname'))
# print(dict[12])

# print(dict.keys())
# print(dict.values())

for key in dict.keys():
    # print(key)
    # print(dict[key])
    print(f"{key} : {dict[key]}")

print(dict.items())
for key, value in dict.items():
    print(key, value)
# str = 'lleetcode'
# str = 'leetcode'
# str = 'aabb'
# freq = {}
# for char in str:
#     if char in freq:
#         freq[char] += 1
#     else:
#         freq[char] = 1

# # print(freq)
found = False
# for key, values in freq.items():
#     if values == 1:
#         print('FIRST unique char in String: ', key)
#         found = True
#         break;

# if not found:
#     print('None')
    # found = False
 
strTwo = 'aabbc'
freq = {}
found = False
for char in strTwo:
    freq[char] = freq.get(char, 0) + 1

for char in strTwo:
    if freq[char] == 1:
        print('First Uniq Char: ', char)
        found = True
        break
if not found:
    print('None')

# print(freq)
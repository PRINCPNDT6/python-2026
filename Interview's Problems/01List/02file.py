list = [1, 2, 3, 4, 5, 3, 4, 2]
freq = {}

for num in list:
    if num in freq:
        freq[num] +=  1
    else:
        freq[num] = 1

# print(freq)
uniq = []
dup = []
for key, values in freq.items():
    # print(key, values)
    if values == 1:
        # print(key)
        uniq.append(key)
    else:
        dup.append(key)


print(uniq)
print(dup)

        
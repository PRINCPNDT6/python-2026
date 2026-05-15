items = ["apple", "banana", "orange", "apple", "mango", 'banana']

unique_item = set()
duplicate_item = set()
for item in items:
    if item in unique_item:
        # print("Duplicate:", item)
        duplicate_item.add(item)
        # break
    else:
        unique_item.add(item)

print('duplicate_item', duplicate_item)
print('unique_item', unique_item)
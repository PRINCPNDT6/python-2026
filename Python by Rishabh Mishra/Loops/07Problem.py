# 1. Factorial


# num * factorial of (num-1)
# num = 5
# Like - 5 * factorial of (5 - 1)
# Like - 5 * factorial of (4)
# now
# Like - 4 * factorial of (4-1)
# Like - 4 * factorial of (3)
# Like - 3 * factorial of (2)
# Like - 2 * factorial of (1)

# def factorial(num):
#     if num == 1 or num == 0:
#         return 1
#     return (num * factorial(num-1))

# result = factorial(5)
# print(result)

# 2. Count vowels in a string

my_string = 'prince sharma'
vowels = 'aeiou'
count = 0

# for char in my_string:
#     if char.lower() in vowels:
#         count += 1
         
# print("Number of Vowels:", count)


# 3.
# for char in my_string:
#     if char == 'a':
#         count += 1
# print(" a appears:", count)



#String Problem

# frequency 
# name = 'prince sharma'
# frequency = {}

# for char in name:
#     if char in frequency:
#         frequency[char] += 1
#     else:
#         frequency[char] = 1
# print(frequency)


# # Duplicate
# for key, value in frequency.items():
#     if value > 1 and key != " ":
#         print(key, value)


# #Unique
# for key, value in frequency.items():
#     if value == 1 and key != " ":
#     # if value < 2 and key != " ":
#         print(key, value)


# List Problem----------------------------
list = [3, 54, 75, 3, 54, 4, 6, 75, 3, 4, 5, 3, 4]

frequency = {}
duplicateList =[]
uniqueList = []

#frequency
# for num in list:
#     if num in frequency:
#         frequency[num] += 1
#     else:
#         frequency[num] = 1

# print(frequency)



#Duplicate
# for key, value in frequency.items():
#     if value > 1:
#         # print(key)
#         duplicateList.append(key)

# print(duplicateVal)



# #Unique
# for key, value in frequency.items():
#     if value == 1 and key != " ":
#         uniqueList.append(key)

# print(uniqueList)
 

#Find the longest word in a sentence using a for loop

sentence = "my name is prince sharmaaaa"

# for word in sentence:
#     print(word)
words = sentence.split()
# print(words) # ['my', 'name', 'is', 'prince', 'sharmaaa']
    # print(len(word))
longest_word = ''
for word in words:
    if len(word) > len(longest_word):
        longest_word = word  #Ye reassignment hai, modification nahi.

print(longest_word)












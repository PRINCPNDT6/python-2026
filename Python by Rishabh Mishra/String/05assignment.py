# -----------------------------
# pi = 3.14159265359

# # print(round(pi, 2))

# # formatting string
# print("pi value is {}".format(pi))

# print("pi value is {:.2f}".format(pi))

# # f -string 
# print(f"Pi value is {pi:.2f} using f-string")

# -----------------------------
# my_string = 'Python Course'

# print(my_string[2:10:2])

# -----------------------------

# my_string = 'prince' # 6 chars - even
# my_string2 = 'prrince' # 7 chars - odd

# def mid_str(word):
#     middle = int(len(word)/2)         # middle = 3
#     if len(word) % 2 == 0:
#         return word[middle-1:middle+1] #word[2:4] => in
#     else:
#         return word[middle:middle]  # word[3] => i
#         return word[middle:middle+1]  # word[3: 4] => i

# print(mid_str(my_string))
# print(mid_str(my_string2))

# -----------------------------
# remove the first three an dlast three characters
# my_string = 'Regression Analysis'
# # print(my_string.strip())
# print(my_string[3:-3])

# -----------------------------
# starts 4 characters from the end to the end
# my_string = 'Classification'
# print(my_string[-4:])

# -----------------------------
# reverse a string using python string
word = 'Python'

def revStr(word):
    reversedStr = ''
    for char in word:
        reversedStr = char+reversedStr
    return reversedStr

print(revStr(word))

# -----------------------------
# Palindrome write a function to check if a string is a palindrome using string method
# madam = madam✅
# apple = elppa ❌

def is_palindrome(word):
    reversedWord = ''

    for char in word:
        reversedWord = char + reversedWord
    

    if word == reversedWord:
        print("string is a palindrome")
    else:
        print("Not")

is_palindrome(str(input("Enter a String: ")))

 

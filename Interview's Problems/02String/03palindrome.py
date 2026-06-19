str = 'amadam'

def palindrome(str):
    revStr = ''
    for char in str:
        revStr = char+revStr

    if revStr == str:
        print('String is Palindrome: ', str)
    else:
        print("String in not Palindrome: ", str)

palindrome(str)
palindrome(str = 'madam')


 


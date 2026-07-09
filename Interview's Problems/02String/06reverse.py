str = 'Prince sharma'

def revString(str):
    revStr = ''

    for char in str:
        revStr = char+revStr
    return revStr
    

string = revString(str)
print(string)


words = str.split()
print()
def revStrWord(strr):
    revWord = []
    for word in len(strr):
        revWord.append(word)
    return revWord

wordd = revStrWord(words)
print(wordd)
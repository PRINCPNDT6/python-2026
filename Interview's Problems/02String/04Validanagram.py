s = 'anagram'
t = 'nagaram'
freqS = {}
for char in s:
    freqS[char] = freqS.get(char, 0) + 1
print(freqS)

freqT = {}
for char in t:
    freqT[char] = freqT.get(char, 0) + 1
print(freqT)

if freqT == freqS:
    print('Valid anagram')
else:
    print('Not')

    
StringOne = 'Prince is a is software developer'
removeDup = ''
freqStr = {}
for char in StringOne.split(' '):
    if char in freqStr:
        freqStr[char] += 1
    else:
        freqStr[char] = 1

print(freqStr)

dupStr = ''
for char, values in freqStr.items():
    removeDup += char + ' '
    if values >= 2:
        dupStr += char + ' '

print(removeDup)
print(dupStr)
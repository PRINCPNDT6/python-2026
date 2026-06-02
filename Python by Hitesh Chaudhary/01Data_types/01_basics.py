PS D:\Python> py .\01_basics.py
Traceback (most recent call last):
  File "D:\Python\01_basics.py", line 1, in <module>
    print("chai"-3)
           
TypeError: unsupported operand type(s) for -: 'str' and 'int'
PS D:\Python> py .\01_basics.py
Traceback (most recent call last):
  File "D:\Python\01_basics.py", line 1, in <module>
    print("chai"-str(3))
           
TypeError: unsupported operand type(s) for -: 'str' and 'str'
PS D:\Python> py .\01_basics.py
chai
PS D:\Python> py .\01_basics.py
Traceback (most recent call last):
  File "D:\Python\01_basics.py", line 1, in <module>
    print("chai"-"3")
           
TypeError: unsupported operand type(s) for -: 'str' and 'str'
PS D:\Python> python .\01_basics.py
Traceback (most recent call last):
  File "D:\Python\01_basics.py", line 1, in <module>
    print("chai"-"3")
           
TypeError: unsupported operand type(s) for -: 'str' and 'str'
PS D:\Python> ky .\01_basics.py
ky : The term 'ky' is not recognized as the name of a cmdlet, function, 
script file, or operable program. Check the spelling of the name, or if a   
path was included, verify that the path is correct and try again.
At line:1 char:1
+ ky .\01_basics.py
 
    + CategoryInfo          : ObjectNotFound: (ky:String) [], CommandNotFo  
   undException
    + FullyQualifiedErrorId : CommandNotFoundException

PS D:\Python> py .\01_basics.py
Traceback (most recent call last):
  File "D:\Python\01_basics.py", line 1, in <module>
    print("chai"-"3")
          
TypeError: unsupported operand type(s) for -: 'str' and 'str'
PS D:\Python> 
 *  History restored 

PS D:\Python> python
Python 3.13.7 (tags/v3.13.7:bcee1c3, Aug 14 2025, 14:15:11) [MSC v.1944 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license" for more information.
>>> chai
Traceback (most recent call last):
  File "<python-input-0>", line 1, in <module>
    chai
NameError: name 'chai' is not defined
>>> name = "prince"
>>> name
'prince'
>>> 'chai'
'chai'
>>> 12+12
24
>>> x = 12+12
>>> x
24
>>> x = y
Traceback (most recent call last):
  File "<python-input-7>", line 1, in <module>
    x = y
        
NameError: name 'y' is not defined
>>> y
Traceback (most recent call last):
  File "<python-input-8>", line 1, in <module>
    y
NameError: name 'y' is not defined
>>> 2.3*2
4.6
>>> 2**3
8
>>> x = 10
>>> y = x
>>> x = 12
>>> y
10
>>> x
12
>>> y = x
>>> y
12
>>> import math
>>> math.pi
3.141592653589793
>>> import random
>>> random.random()
0.9637327241300668
>>> x = random()
Traceback (most recent call last):
  File "<python-input-22>", line 1, in <module>
    x = random()
TypeError: 'module' object is not callable. Did you mean: 'random.random(...)'?
>>> x = random.random()
>>> y = x
>>> y
0.4374358055531712
>>> y
0.4374358055531712
>>> y
0.4374358055531712
>>> x
0.4374358055531712
>>> x
0.4374358055531712
>>> x
0.4374358055531712
>>> random.choice([1, 2, 3, 4])
2
>>> 
>>> x = random.choice([1, 2, 3, 4])
>>> x
2
>>> x
2
>>> x
2
>>> random.choice([1, 2, 3, 4])
2
>>> username = 'prince sharma'
>>> len(username)
13
>>> username[0]
'p'
>>> username[3]
'n'
>>> username[0] = 'a'
Traceback (most recent call last):
  File "<python-input-42>", line 1, in <module>
    username[0] = 'a'
    
TypeError: 'str' object does not support item assignment
>>> username[-1]
'a'
>>> username[0:7]
'prince '
>>> >>> username[0:6]
  File "<python-input-45>", line 1
    >>> username[0:6]
  
SyntaxError: invalid syntax
>>> username[0:6]
'prince'
>>> dir(username)
['__add__', '__class__', '__contains__', '__delattr__', '__dir__', '__doc__', '__eq__', '__format__', '__ge__', '__getattribute__', '__getitem__', '__getnewargs__', '__getstate__', '__gt__', '__hash__', '__init__', '__init_subclass__', '__iter__', '__le__', '__len__', '__lt__', '__mod__', '__mul__', '__ne__', '__new__', '__reduce__', '__reduce_ex__', '__repr__', '__rmod__', '__rmul__', '__setattr__', '__sizeof__', '__str__', '__subclasshook__', 'capitalize', 'casefold', 'center', 'count', 'encode', 'endswith', 'expandtabs', 'find', 'format', 'format_map', 'index', 'isalnum', 'isalpha', 'isascii', 'isdecimal', 'isdigit', 'isidentifier', 'islower', 'isnumeric', 'isprintable', 'isspace', 'istitle', 'isupper', 'join', 'ljust', 'lower', 'lstrip', 'maketrans', 'partition', 'removeprefix', 'removesuffix', 'replace', 'rfind', 'rindex', 'rjust', 'rpartition', 'rsplit', 'rstrip', 'split', 'splitlines', 'startswith', 'strip', 'swapcase', 'title', 'translate', 'upper', 'zfill']        
>>> mylist = [1, 2, 3, 4, "prince", 3.14]
>>> mylist
[1, 2, 3, 4, 'prince', 3.14]
>>> mylist[0]
1
>>> mylist[4]
'prince'
>>> mylist[0:3]
[1, 2, 3]
>>> mylist[-2]
'prince'
>>> myD = {'name':"prince", 'lastname':'sharma', 'rollno': 32}
>>> myD
{'name': 'prince', 'lastname': 'sharma', 'rollno': 32}
>>> myD[0]
Traceback (most recent call last):
  File "<python-input-56>", line 1, in <module>
    myD[0]
     
KeyError: 0
>>> myD['name']
'prince'
>>> myD['lastname']
'sharma'
>>> myD[username']
  File "<python-input-59>", line 1
    myD[username']
              
SyntaxError: unterminated string literal (detected at line 1)
>>> myD["username"]
Traceback (most recent call last):
  File "<python-input-60>", line 1, in <module>
    myD["username"]
     
KeyError: 'username'
>>> myTup = (1, 2, 3,4)
>>> myTup
(1, 2, 3, 4)
>>> myTup(0)
Traceback (most recent call last):
  File "<python-input-63>", line 1, in <module>
    myTup(0)
   
TypeError: 'tuple' object is not callable
>>> my[0]
Traceback (most recent call last):
  File "<python-input-64>", line 1, in <module>
    my[0]
    
NameError: name 'my' is not defined. Did you mean: 'y'?
>>> myTup[0]
1
>>> myTup[0:3]
(1, 2, 3)
>>> myTup[0] = 2
Traceback (most recent call last):
  File "<python-input-67>", line 1, in <module>
    myTup[0] = 2
   
TypeError: 'tuple' object does not support item assignment
>>> len(myTup)
4
>>> 

PS D:\Python> python 
Python 3.13.7 (tags/v3.13.7:bcee1c3, Aug 14 2025, 14:15:11) [MSC v.1944 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license" for more information.
>>> listOne = [1, 2, 3]
>>> listTwo = listOne
>>> listOne
[1, 2, 3]
>>> listTwo
[1, 2, 3]
>>> listOne[0] = 33
>>> listOne
[33, 2, 3]
>>> listTwo
[33, 2, 3]
>>> listOne = [1, 2, 3]
>>> listOne[0] = 33
>>> listOne
[33, 2, 3]
>>> listTwo
[33, 2, 3]
>>> listOne[0] = 1
>>> listOne
[1, 2, 3]
>>> listTwo
[33, 2, 3]
>>> 
Python 3.13.7 (tags/v3.13.7:bcee1c3, Aug 14 2025, 14:15:11) [MSC v.1944 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license" for more information.
>>> listOne = [1, 2,3]
>>> listTwo = listOne
>>> listTwo[0] = 0
>>> listOne
[0, 2, 3]
#  A tuple is a collection of items in python that is ordered, unchangeable and allow duplicate values.
# Tuples are used to store multiple items in a single variable

fruits = ("mango", "Orange", "apple", "Banana")
print(fruits[0])
print(fruits[-1])

# fruits[1] = "KIWI"  #'tuple' object does not support item assignment

# without parantheses
number = 1, 2, 3

#using tuple() constructor
new_tuple = tuple(("apple", "banana", "mango", "apple"))

#Single-item tuple

tuplesingle = ("mango", )
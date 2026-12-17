"""TUPLES
(1) What is tuple:type vs list
(2) Unpacking arguments
(3) zip
"""

print(" What is tuple:type vs list")
# Java/PHP/NodeJs array => Python list

# literal
numbs = [3, 5, 1, 2]
# car_dic = {"brand": "Fearrari", "year": 1995}
print(numbs)
# constructor
letters = list("Hello World!")
# person_dict = dict(name="Martin", age=35)
print(letters)

fruits = ["apple", "lemon", "banana", "kiwi"]
print("before fruits:", fruits)

fruits[2] = "melon"
print("after fruits:", fruits)

# tuple
animals = ("dog", "cat", "fish", "lion")
tuple_obj = ("MIT", 100, True, None)
print(animals[0])
animals[0] = "bird"

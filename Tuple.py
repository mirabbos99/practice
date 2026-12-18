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

# tuple - we can't mutate tuple
animals = ("dog", "cat", "fish", "lion")
tuple_obj = ("MIT", 100, True, None)
print(animals[0])
# animals[0] = "bird"
# try avoid this
people = "Andrew", "John"
animals = "dog"
print(" (2) Unpacking arguments ")
groups = ["MIT", "FLEXY", "DEVEX", "MG"]
(
    x,
    y,
    *z,
) = groups
print(f" the x: {x} and y: {y}")
print("z:", z)  # list


# *args > tuple
def calculate(*args):
    total = 1
    for x in args:
        total *= x
    print(f"the total value: {total}")
    return total


print("-----")
# call
calculate(1, 7, 2, 3)
calculate(0, 2, 300)


# **kwargs > dictionary
def introduce(**kwargs):
    print(f"the type (**kwargs) value: {type(kwargs)}")
    print(f"Hi i am {kwargs["name"]} and i am {kwargs["age"]} years old")
    pass


# call
introduce(name="Justin", age=25)
introduce(name="Shown", age=30, single=True)

print("------")


def greeting(*args, **kwargs):
    print("*args > ", args)
    print("*kwargs", *kwargs)


greeting("hi", True, 10, name="John", age=22)


print("===== ZIP =====")

tuple1 = (1, 2, 3, 4)
tuple2 = ("a", "b", "c")

zipped = zip(tuple1, tuple2)
print("zipped", zipped)
result = list(zipped)
print(f"the result: {result}")

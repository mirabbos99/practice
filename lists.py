""".   LISTS
(1) Working with lists
(2) Lists methods
(3) Lambda functions
(4) enumarate, map ,filter
"""

print(". (1) Working with lists  ")
# java/php/ nodejs array => python list

# literal

person = {"name": "Justin", "age": 25}  # dictionary
people = ["Andrew", "John", "Michael"]  # tuple
groups = ["MIT", "FLEXY", "DEVEX", "MG"]
for team in groups:
    print(f"the team: {team}")


# constructor
letters = list("Hello World")
print(f"the letters: {letters}, and size: {len(letters)}")

print(" -----")
fruits = ["apple", "orange", "lemon", "kiwi"]
a = fruits[0]
b = fruits[0:2]  # [0, 2]
c = fruits[::3]
d = fruits[::-1]
print("a:", a)
print("b:", b)
print("c:", c)
print("d:", d)

print("  (2) Lists methods  ")
# methods > append() insert() pop() remove() sort() clear() index()

letters = ["a", "d", "b"]
letters.append("c")  # add behind
print(f"the append result: {letters}")

letters.insert(0, "z")  # add front
print(f"the insert result: {letters}")

size = len(letters) - 1
result = letters.pop(size)  # pop behind
print(f"the pop result1: {result} and letter {letters}")

result = letters.pop(0)  # pop front
print(f"the pop result2: {result} and letter {letters}")

print("=====")

animals = ["dog", "cat", "copybara", "fish", "lion"]
print("animals:", animals)

animals.remove("lion")
print("remove:", animals)

del animals[2:4]
print("delete:", animals)

exist = animals.index("cat")
print("cat exist:", exist)

# animals.clear()
# print("clear:", animals)

if "cat" in animals:
    print("index of cat:", animals.index("cat"))
else:
    print("cat does not exist")
# exist2 = animals.index("cat")
# print("cat exist2:", exist2)

print("-----")
numbers = [2, 20, 12, 8, 57]
numbers.sort()
print("numbers", numbers)

numbers.sort(reverse=True)
print("sort.reverse", numbers)
# immutable sorted function & index() method
num = [2, 20, 12, 100]
new_num = sorted(num)
print(f"the sorted num: {num} and new_num{new_num} ")


print("   (3) Lambda functions.  ")
# lambda is small anonymous function


def calculate(x, y):
    return x * y


result = calculate(3, 5)
print("result:", result)
people1 = [("Robert", 40), ("Steve", 30), ("Joseph", 25), ("Michael", 23), ("Ali", 10)]
people.sort()
print("people(1)", people1)
# sort by age via lambda
people1.sort(key=lambda person: person[1])
print("person2", people1)

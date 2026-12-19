""".   LISTS
(1) Working with lists
(2) Lists methods
(3) Lambda functions
(4) enumarete, map ,filter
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

print("  (4) enumerate, map ,filter  ")
# enumerate for index & value

animals = ["dog", "cat", "fish"]
for element in enumerate(animals):
    print("element", element)

for index, value in enumerate(animals):
    print(f"the index {index} and value:{value}")

# similiar in dictionaries
car_obj = dict(brand="Ferrari", year=2025)
result = car_obj.items()
for key, value in result:
    print(f"the key: {key} and value: {value}")

print("---- map ----")

cars = [("Ferrair", 78), ("Toyota", 87), ("Audi", 116), ("BMW", 109), ("Pagani", 34)]

new_cars = []
for car in cars:
    new_cars.append(car[0])
    print("new_car", new_cars)
result_map = map(lambda car: car[0], cars)
print(f"resul1: {result_map}, type: {type(result_map)}")
new_cars = list(result_map)
print("new_cars1:", new_cars)

print("=== filter ====")
# filter
result_filter = filter(lambda car: car[1] > 80, cars)
print(f"resul1: {result_filter}, type: {type(result_filter)}")
print(list(result_filter))

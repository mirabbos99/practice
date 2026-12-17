"""LOOPS
(1)for
(2)break/else
(3)While
"""

print("==== for operator ===")
# Iterable objectis > string dict tuple list range map filter
text = "MIT"
numbs = [10, 7, 3, 4]
car_obj = dict(brand="Ferrari", year=2025)
range_obj = range(5)

for letter in text:
    print(f"the letter: {letter}")

print("numbs")
for number in numbs:
    print(f"the number: {number}")

print("range_obj")
for x in range_obj:
    print(f"the ele: {x}")
print("car_obj")
for key in car_obj:
    print(f"the ele: {key} => value: {car_obj.get(key)}")

print("-----")

# for x in range(1, 20, 5):
#     print(f"the x: {x}")

print(" (2)break/else ")

for x in range(1, 20, 5):
    print(f"the x: {x}")
    if x > 10:
        print("Reached BREAK")
        break
else:
    print("Looped successfully")


print(".  (3)While Operator ")
numb = 40
while numb > 0:
    numb -= 10
    print(f"the numb equals {numb}")

print("------")
count = 0
while True:
    count += 1
    x = int(input("Find number"))
    if x == 41:
        print(f"You found number in {count} steps")
        break
    else:
        print("Think about it")

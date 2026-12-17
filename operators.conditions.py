"""OPERATORS & CONDITIONS
(1) Operators
(2) Conditions
(3) Logical Operators
"""

print(" ======= Operators ======= ")

# + - > >= < <= * is /    // % += **

a = 19
b = 5

print("a > b", a > b)
print("a * b", a * b)
print("a / b", a / b)

result = a // b
left = a % b
print(f"the result: {result} and left: {left}")

# a = a + 100
a += 100
print("a:", a)

print("a ** b", b**2)
print("b**3", b**3)

print("a > b", a > b)
c = dict(name="Martin", age=35)
d = dict(name="Martin", age=35)
e = c
print("c==d", c == d)  # only value
print(id(c), id(d))


print("c is d", c is d)
print("c is e", c is e)


print("==== (2) Conditions ======")

x = 5

if x > 50:
    print("Case A")
elif x > 10:
    print("Case B")
else:
    print("Case C")


# Ternary
print("----- (3) Logical Operators ------")


# age = 18
# person = None
# if age > 16:
#     person = "adult"
# else:
#     person = "child"
# print("person:", person)

age = 20
person = "adult" if age > 18 else "minor"
print("person:", person)

is_student = True
is_admin = False
is_guest = True
is_parent = False
print("----")
if not is_student:
    print("Welcome to our academy, do you wanna be student?")
elif is_admin:
    print("There is not your place,please, go to office")
elif is_guest or is_parent:
    # elif is_guest or is_parent: false qaytaradi
    print("You gotta go to waiting room")
else:
    print("Other cases")

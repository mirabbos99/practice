print("===== number ====")
#  in JAVA , variable is a name of storage location!
# in PYTHON , variable is  named reference!

count = 100
count_type = type(count)
print("count:", count, count_type)
print(f"the count: {count} and type{count_type}")
result1 = count.bit_count()  # method
result2 = count.numerator  # state
print(result1, result2)
print("===== string =====")
# METHODS : upper(), lower(), tittle(), find(), replace()

course = "AI PYTHON fullstack PYTHON"
result = type(course)
print(f"the type of course:{result}")

result = course.title()
print(f"the result 1 :{result}")

result = course.upper()
print(f"the result 2 :{result}")

result = course.lower()
print(f"the result 3 :{result}")

result = course.title()
print(f"the result 4 :{result}")

result = course.find("PYTHON")
print(f"the result 5 :{result}")

result = course.replace("PYTHON", "NodeJS", 2)
print(f"the result 6 :{result}")

print("==== boolean ====")
# function > type() , input(),   bool(), int(), str()
y = input("Give your value for y:")
print("y:", y)

result = y.isnumeric()
print(f"the input value is numeric: {result}")

# THRUTHY AND FALSY value
# THRUTHY: true 100, -100, "MIT"
# FALSY: FALSE, 0, NONE, ""

test_falsy = "" or False or None or 0
print("test_falsy:", bool(test_falsy))

test_thruthy = "MIT"
print("test_thruthy:", bool(test_thruthy))
name = "anyway"
age = 25

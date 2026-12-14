"""
FUNCTIONS
(1) DEFINE vs CAll
(2) Parametr vs Argument
(3) Keyword vs default arguments
(4) Scoope
"""

print("===== DEFINE VS CALL =====")

# build in function > print(), type()
# Function - reusable blcok of code!
# Instead if block {} in JAVA, PYTHON uses indentation!


# DEFINE - Parametr
def greet(a):
    # pass
    print(f"How you doing?,{a}")


def greeting(b):
    print("greeting is executed")
    return f"Hi {b}"


# CALL - argument

result1 = greet("JACOB")
print("result1", result1)
result2 = greeting("Justin")
print("result2", result2)

print("===== Keyword & Default arguments =====")


# Define
def give_greet(name, age=22):
    print("give_greet is executed")
    return f"Hi {name} you are {age} years old!"


# CALL
result3 = give_greet(name="JACOB", age=27)
print("result3", result3)

result4 = give_greet(name="BOS")
print("result4", result4)

print("===== SCOOPE =====")

b = 100


def calculate(a, b):
    c = a * b
    print(f"the value c: {c}")


calculate(5, 50)

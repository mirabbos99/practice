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


# DEFINE - build
def greet(a):
    # pass
    print(f"How you doing?,{a}")


def greeting(b):
    print("greeting is executed")
    return f"Hi {b}"


# CALL

result1 = greet("JACOB")
print("result1", result1)
result2 = greeting("Justin")
print("result2", result2)

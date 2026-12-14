"""
OBJECTS
(1) What is object
(2) Iterable object & RANGE
(3) DICTIONARY
(4) ERROR handling system
"""

import array
import math
from math import ceil, asin

print("=====What is object ====== ")
# An object has state and method properties.
# Everything is object in Python!

print(type("Hello World!"))
print(type(100))
print(type(True))
print(type(array))
print(type(math))

# Paradigm > Functional programming & OOP
# OOP 4 concepts > Abtraction | Encapsulation | Polymorphism | Inharitance

result1 = math.ceil(97.7)  # CALL
print("result1:", result1)

result2 = ceil(98.7)  # CALL
print("result2:", result2)

print("===== ERROR handling system ====== ")

car_dict = dict(name="TOYOTA", year=2026, electric=True)

try:
    print("passed here")
    a = car_dict.speed
    result = car_dict["year"]
    print("result", result)
except KeyError as err:
    print("No origin state property found:", err)
except AttributeError as err:
    print("No speed found:", err)

else:
    print("Executed succesfully without errors")
finally:
    print("Final closing logic")

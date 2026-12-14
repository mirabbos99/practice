# a = 100;
# message = "Today I start to learn python"
# print("PYTHOON: Everything is object")
message = "PYTHOON: Everything is object"
print(message)
result = type(message)
print("result:", result)

# Dunder (double under) __builtins__,__init__
''' In Python , there are builtin tools:
(1) TYPES > int float str lis dict
(2) FUNCTIONS > print() len() input() type() str() int()
(3) CONSTANS > True False None 

'''
print(dir(__builtins__))
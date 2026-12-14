"""CLASS
(1) What is class
(2) ordinary vs static properties
(3) special methods
"""

print("====== What is class ========")
# class - blueprint for object creation
# structure > state constructor method


class Person:
    # state
    message = "class state property"

    # constructor
    def __init__(self, name, age):
        self.name = name
        self.age = age

    # method
    def introduce(self):
        print(f"the {self.name} says: How you doing?")

    def say_age(self):
        print(f"{self.name} says i am {self.age}")

    @classmethod
    def explain(cls):
        print("Class: static method propery executed")


person1 = Person("Jacob", 27)
person2 = Person("Jayce", 26)

# ordinary state
name = person1.name
print("person1.name:", person1.name)
# ordinary method
person1.introduce()
person1.say_age()

print("====== (2) ordinary vs static properties ========")

new_message = Person.message
# static state
print("new_message:", new_message)

# static method
Person.explain()

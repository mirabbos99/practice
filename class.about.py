"""CLASS
(1) What is class
(2) ordinary vs static properties
(3) special/magic methods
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


print("====== (3) special/magic methods ========")
# Python most common special methods are below
# __init__ , __new__ , __str__, __call__ , __getitem__, __eq__, __len__


class Car:
    # state
    description = "This class makes cars"

    # constructor
    def __new__(cls, *args):
        print("__new__")
        return super().__new__(cls)

    def __init__(self, name, year):
        self.name = name
        self.year = year

    # method
    def start_engine(self):
        print(f"the {self.name} started engine")

    def stop_engine(self):
        print(f"the {self.name} stop engine")

    def __str__(self):
        return f"the car name: {self.name} was produced in {self.year} year"

    def __call__(self):
        print("object called as function")
        return True


my_car = Car("ferari", 2025)
my_car.start_engine()
my_car.stop_engine()

your_car = Car("TOYOTA", 2026)
print(your_car)
response = your_car()  # look like function
print("response:", response)

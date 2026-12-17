"""CLASS deep dive
(1) ENCAPSULATION
(2) INHERITENCE
(3) POLIMORPHISM

"""

print(" (2) INHERITENCE ")

# PARENT > CHILD


class Animal:
    # state

    description = "The class parent for animals"
    # constructor

    def make_voice(self):
        print(f"the animal can make voice: {self.voice}")

    def __init__(self, voice):
        self.voice = voice

    # method

    def make_voice(self):
        print(f"the animal can make voice: {self.voice}")


class Dog(Animal):  # Child
    # state
    # constructor

    def __init__(self, name, sound, voice):
        self.name = name
        self.sound = sound
        super().__init__(voice)

    # method
    def make_voice(self):
        print(f"the {self.name} say {self.sound}")

    def introduce(self):
        print(f"{self.name} says {self.sound} {self.sound}")

    def protect(self):
        print("Yes, i can protect you!")


class Cat(Animal):  # Child
    # state
    # constructor

    def __init__(self, name, sound, voice):
        self.name = name
        self.sound = sound
        super().__init__(voice)

    # method
    def introduce(self):
        print(f"{self.name} says {self.sound} {self.sound}")

    def play(self):
        pass


class Fish(Animal):  # Child
    # state
    # constructor

    def __init__(self, name, sound, voice):
        self.name = name
        self.sound = sound
        super().__init__(voice)

    # method
    def introduce(self):
        print(f"{self.name} says {self.sound} {self.sound}")

    def swim(self):
        print("Yes, i can swim")


dog = Dog("Rex", "wow", True)
cat = Cat("Tom", "myeow", True)
fish = Fish("Nemo", "zZz", False)

dog.introduce()
cat.introduce()
fish.introduce()

print("---------")
dog.make_voice()
fish.make_voice()
print("=========")
print(Animal.description)
print(Dog.description)

print(dog.voice)
print(fish.voice)

print("-----(3) POLIMORPHISM ----")
dog.make_voice()
fish.make_voice()

print("---------")

# fish >Fish >Animal >object
a = isinstance(fish, Fish)
b = isinstance(fish, Animal)
c = isinstance(fish, object)
result = a and b and c
print(f"the result {result}")

# Fish > Animal > object
data1 = issubclass(Fish, Animal)
data2 = issubclass(Animal, object)
print("data:", data1, data2)

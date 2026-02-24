class Animal:
    def __init__(self, name) -> None:
        self.name = name
        self.is_alive = True

    def eat(self):
        print(f"{self.name} is eating.")
    
    def slumber(self):
        print(f"{self.name} is slumbering.")

animal = Animal("Billy")
animal.eat()
animal.slumber()

# Inheritance - what grandma gave us (she's an animal)

class Dog(Animal): # Notice the () with the parent class passed in - parent class being what we inherit from

    def speak(self):
        print(f"{self.name} says \"WoOf\"")

    def fetch(self):
        print(f"{self.name} got the ball.")

class Cat(Animal):
    
    def speak(self):
        print(f"{self.name} says \"MeoW\"")

class Mouse(Animal):

    def speak(self):
        print(f"{self.name} says \"OH boy\"")

class Fish(Animal):
    def swim(self):
        print(f"{self.name} is swimming.")

dog = Dog("Scooby Doo")
cat = Cat("Garfield")
mouse = Mouse("Mickey")
fish = Fish("Danny")

dog.slumber()
cat.eat()
mouse.slumber()

dog.speak()
cat.speak()
mouse.speak()

# Why use inheritance:
# Inheritance allows a class to reuse code from another class.
# The parent class provides common attributes and methods.
# Child classes inherit them and can also have unique behaviors.
# This helps make your code shorter, easier to maintain, and more flexible.
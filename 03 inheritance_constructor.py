class Animal:
    def __init__(self, name) -> None:
        self.name = name
        self.is_alive = True

    def eat(self):
        print(f"{self.name} is eating.")
    
    def slumber(self):
        print(f"{self.name} is slumbering.")

# Parent classes:
class Prey(Animal):
    def flee(self):
        print(f"This animal is fleeing.")

class Predator(Animal):
    def hunt(self):
        print("This animal is hunting.")


# child classes:
class Rabbit(Prey):
    pass

class Hawk(Predator):
    def __init__(self, wingspan):
        super().__init__("Fred the Hawk") # call parent constructor
        self.wingspan = wingspan

class Fish(Predator, Prey):
    def __init__(self, species, named):
        # Animal constructor is automatically called
        self.species = species
        self.name = named

rabbit = Rabbit("Bugs Bunny") # need to pass in name for Animal Class
hawk = Hawk(6)
fish = Fish("Goldfish","Goldie")

hawk.hunt()
rabbit.flee()
fish.hunt()
fish.flee()

#access method from two levels back
hawk.eat()
hawk.slumber()
rabbit.eat()
rabbit.slumber()
fish.eat()
fish.slumber()
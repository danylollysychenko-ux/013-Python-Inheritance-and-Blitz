class Animal:
    def __init__(self) -> None:
        self.is_alive = True

    def eat(self):
        print(f"This animal is eating.")
    
    def slumber(self):
        print(f"This animal is slumbering.")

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
    pass

class Fish(Predator, Prey):
    pass

rabbit = Rabbit()
hawk = Hawk()
fish = Fish()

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
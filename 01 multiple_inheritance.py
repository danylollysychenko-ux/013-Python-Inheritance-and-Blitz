# Parent classes:
class Prey:
    def flee(self):
        print(f"This animal is fleeing.")

class Predator:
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
# An abstract Class is a class that CANNOT be instantiated on its own.
# You cannot create an object directly from it.
from abc import ABC, abstractmethod
# ABC lets us define an abstract base class
# @abstract - will be a decorator we use to mark specific methods that must be implemented.

# Create an abstract base class by inheriting from ABC

class Vehicle(ABC):
    @abstractmethod
    def go(self):
        # We don't write code for abstract methods
        pass

    @abstractmethod
    def stop(self):
        # We don't write code for abstract methods
        pass

# Can't do this:
# vehicle = Vehicle() # cannot instantiate abstract class vehicle

# We must create child class that implements those methods:
class Car(Vehicle):
    def go(self):
        print("The car is going.")

    def stop(self):
        print("This car stopped.")

class Boat(Vehicle):
    def go(self):
        print("The boat is going.")

    def stop(self):
        print("This boat stopped.")

    def sink(self):
        print("This boat is going down.")

car = Car()
car.go()
car.stop()

boat = Boat()
boat.go()
boat.stop()
boat.sink()

# Abstract base classes are useful when you want consistency across multiple related classes
# Even if behaviors are different, there will be common functionality across the classes
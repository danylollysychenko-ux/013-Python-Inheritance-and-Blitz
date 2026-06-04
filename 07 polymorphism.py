# polymorphism allows an object to take more than one form.
# poly - in greek, means "many"
from typing import cast
# inheritance is one way to achieve polymorphism in python
from abc import ABC, abstractmethod


class Shape(ABC):

    @property
    @abstractmethod
    def color(self):
        pass

    @abstractmethod
    def draw(self):
        pass

    @abstractmethod
    def get_area(self):
        pass


class Two_dimensional_shape(Shape, ABC):

    def draw(self):
        print("Hi I am a 2d shape")

    @abstractmethod
    def get_area(self):
        pass


class Circle(Two_dimensional_shape):
    def __init__(self, radius):
        self.radius = radius

    @property
    def color(self):
        return self._color
    @color.setter
    def color(self, c):
        self._color = c

    def draw(self):
        print("Hi I am a circle")

    def get_area(self):
        return 3.14 * self.radius ** 2


class Square(Two_dimensional_shape):
    def __init__(self, side):
        self.side = side

    def draw(self):
        print("Hi I am a square")

    def get_area(self):
        return self.side ** 2


class Triangle(Two_dimensional_shape):
    def __init__(self, base, height):
        self.base = base
        self.height = height

    def draw(self):
        print("Hi I am a triangle")

    def get_area(self):
        return 0.5 * self.base * self.height


class Pizza(Circle):
    def __init__(self, topping, radius):
        self.topping = topping
        self.radius = radius

    def draw(self):
        print("Hi I'm a Pizza")


shapes = [Circle(4), Square(5), Triangle(6, 8)]
shapes.append(Pizza("cheese", 4))
# see the polymorphism
for shape in shapes:
    print(f"Area: {shape.get_area()}")
    shape.draw()

# This works because each shape defines its own version of get_area, but they all share the method name
# That's polymorphism

# Polymorphism: The ability of an object to take many forms.
# Inheritance: When a child class gets the attributes and methodes from a parent class
# Encapsulation: The bundling of data and methods in a single unit


def some_func(shape: Shape):
    shape.draw()


some_func(Circle(4))
 
from abc import ABC, abstractmethod
import math


class Person:
    def __init__(self) -> None:
        self.__age: int = 0

    def set_age(self, age: int) -> None:
        if age < 0:
            raise ValueError("Возраст не может быть отрицательным.")
        self.__age = age

    def get_age(self) -> int:
        return self.__age


class Animal:
    def __init__(self, name: str) -> None:
        self.name = name

    def speak(self) -> str:
        return "I am an animal"


class Dog(Animal):
    def speak(self) -> str:
        return "Woof"


class Cat(Animal):
    def speak(self) -> str:
        return "Meow"


class Vehicle:
    def move(self) -> str:
        return "Vehicle is moving"


class Car(Vehicle):
    def move(self) -> str:
        return "Car is driving"


class Bicycle(Vehicle):
    def move(self) -> str:
        return "Bicycle is pedaling"


def move(vehicle: Vehicle) -> str:
    return vehicle.move()


class Shape(ABC):
    @abstractmethod
    def area(self) -> float:
        pass


class Rectangle(Shape):
    def __init__(self, width: float, height: float) -> None:
        if width <= 0 or height <= 0:
            raise ValueError("Ширина и высота должны быть положительными.")
        self.width = width
        self.height = height

    def area(self) -> float:
        return self.width * self.height


class Circle(Shape):
    def __init__(self, radius: float) -> None:
        if radius <= 0:
            raise ValueError("Радиус должен быть положительным.")
        self.radius = radius

    def area(self) -> float:
        return math.pi * (self.radius ** 2)


if __name__ == "__main__":
    p = Person()
    p.set_age(25)
    print(p.get_age())

    try:
        p.set_age(-5)
    except ValueError as e:
        print(e)

    dog = Dog("Buddy")
    cat = Cat("Kitty")
    print(dog.name, dog.speak())
    print(cat.name, cat.speak())

    car = Car()
    bike = Bicycle()
    print(move(car))
    print(move(bike))

    rect = Rectangle(10, 5)
    circle = Circle(7)
    print(rect.area())
    print(circle.area())
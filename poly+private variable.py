# Polymorphism + Private variables (Circle & Rectangle).

import math


class Circle:
    def __init__(self, radius):
        self.__radius = radius

    def area(self):
        return math.pi * self.__radius ** 2


class Rectangle:
    def __init__(self, length, width):
        self.__length = length
        self.__width = width

    def area(self):
        return self.__length * self.__width


def main():
    shapes = [Circle(5), Rectangle(6, 4)]
    for s in shapes:
        print(f"Area = {s.area():.4f}")


if __name__ == "__main__":
    main()
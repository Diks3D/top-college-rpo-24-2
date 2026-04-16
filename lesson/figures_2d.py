import abc
class Figure2D(abc.ABC):
    def get_type(self):
        return self.__class__.__name__

    @abc.abstractmethod
    def get_area(self): # площадь фигуры
        pass

    @abc.abstractmethod
    def get_perimeter(self):
        pass

class Rectangle(Figure2D):
    def __init__(self, weight, height):
        self.__weight = weight
        self.__height = height

    def get_area(self):
        return self.__weight * self.__height

    def get_perimeter(self):
        return 2 * self.__weight + 2 * self.__height

class Cube(Rectangle):
    def __init__(self, side):
        super().__init__(side, side)

class Circle(Figure2D):
    PI = 3.1415

    def __init__(self, radius):
        self.__radius = radius

    def get_area (self):
        return self.PI * self.__radius ** 2

    def get_perimeter(self):
        return 2 * self.PI * self.__radius

    def get_circumference(self):
        return self.get_perimeter()

def print_area(figure):
    print(f"Area of {figure.get_type()}: {figure.get_area():.2f}")

def print_perimeter(figure):
    print(f"Perimeter of {figure.get_type()}:", figure.get_perimeter())

def show_figures():
    rectangle = Rectangle(20, 40)
    cube = Cube(30)
    circle = Circle(25)
    #figure2d = Figure2D() - Вызовет ошибку, абстрактный класс

    for item in [rectangle, cube, circle]:
        print(f"Figure: {item.get_type()}")
        print_area(item)
        print_perimeter(item)
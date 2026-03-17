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
        self.weight = weight
        self.height = height

    def get_area(self):
        return self.weight * self.height

    def get_perimeter(self):
        return 2 * self.weight + 2 * self.height

class Cube(Rectangle):
    def __init__(self, side):
        super().__init__(side, side)

class Circle(Figure2D):
    def __init__(self, radius):
        self.pi = 3.1415
        self.radius = radius

    def get_area (self):
        return self.pi * (self.radius ** 2)

    def get_perimeter(self):
        return 2 * self.pi * self.radius

    def get_circumference(self):
        return self.get_perimeter()

rectangle = Rectangle(20, 40)
cube = Cube(30)
circle = Circle(25)

def print_area(figure):
    print(f"Area of {figure.get_type()}: {figure.get_area():.2f}")

def print_perimeter(figure):
    print(f"Perimeter of {figure.get_type()}:", figure.get_perimeter())

for item in [rectangle, cube, circle]:
    print(f"Figure: {item.get_type()}")
    print_area(item)
    print_perimeter(item)

fig = Figure2D()
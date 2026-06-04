import abc

class Figure2D(abc.ABC):
    def get_type(self):
        return self.__class__.__name__

    @abc.abstractmethod
    def get_area(self) -> float: # площадь фигуры
        """Get the area of the 2D figure."""
        pass

    @abc.abstractmethod
    def get_perimeter(self) -> float:
        """Get the perimeter of the 2D figure."""
        pass

# Класс треугольника, показывающий обьем и периметр фигуры
class Rectangle(Figure2D):
    def __init__(self, weight :float, height :float):
        self.__weight = weight
        self.__height = height

    def get_area(self) -> float:
        """Get the area of the rectangle.

        Args:
            weight (float): The weight of the rectangle.
            height (float): The height of the rectangle.

        Returns:
            float: The area of the rectangle.
        """
        return self.__weight * self.__height

    def get_perimeter(self) -> float:
        """Get the perimeter of the rectangle.

        Args:
            weight (float): The weight of the rectangle.
            height (float): The height of the rectangle.

        Returns:
            float: The perimeter of the rectangle.
        """
        return 2 * self.__weight + 2 * self.__height

class Cube(Rectangle):
    def __init__(self, side :float):
        super().__init__(side, side)

class Circle(Figure2D):
    PI = 3.1415

    def __init__(self, radius :float):
        self.__radius = radius

    def get_area (self) -> float:
        return self.PI * self.__radius ** 2

    def get_perimeter(self) -> float:
        return 2 * self.PI * self.__radius

    def get_circumference(self) -> float:
        return self.get_perimeter()

def print_area(figure: Figure2D) -> None:
    print(f"Area of {figure.get_type()}: {figure.get_area():.2f}")

def print_perimeter(figure: Figure2D) -> None:
    print(f"Perimeter of {figure.get_type()}:", figure.get_perimeter())

def __show_figures():
    rectangle = Rectangle(20, 40)
    cube = Cube(30)
    circle = Circle(25)
    #figure2d = Figure2D() - Вызовет ошибку, абстрактный класс

    for item in [rectangle, cube, circle]:
        print(f"Figure: {item.get_type()}")
        print_area(item)
        print_perimeter(item)
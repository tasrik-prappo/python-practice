class Shape:
    def __init__(self, color: str, is_filled: bool) -> None:
        self.color = color
        self.is_filled = is_filled

    def describe(self) -> str:
        return f"Color is {self.color} and {'filled' if self.is_filled else 'not filled'}"


class Circle(Shape):
    def __init__(self, color: str, is_filled: bool, radius: float) -> None:
        super().__init__(color, is_filled)
        self.radius = radius

    def describe(self) -> str:
        return f"{super().describe()} and Area of the circle is {3.1416 * self.radius * self.radius}"


class Square(Shape):
    def __init__(self, color: str, is_filled: bool, side: float) -> None:
        super().__init__(color, is_filled)
        self.side = side

    def describe(self) -> str:
        return f"{super().describe()} and Area of the square is {self.side * self.side}"


class Triangle(Shape):
    def __init__(self, color: str, is_filled: bool, height: float, base: float) -> None:
        super().__init__(color, is_filled)
        self.height = height
        self.base = base

    def describe(self) -> str:
        return f"{super().describe()} and Area of the triangle is {0.5 * self.height * self.base}"


def main() -> None:
    circle = Circle("red", True, 5.0)
    square = Square("blue", False, 4.0)
    triangle = Triangle("green", True, 3.0, 6.0)
    print(circle.describe())
    print(square.describe())
    print(triangle.describe())


if __name__ == '__main__':
    main()
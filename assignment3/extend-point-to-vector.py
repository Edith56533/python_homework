import math


class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __eq__(self, other):
        if not isinstance(other, Point):
            return NotImplemented
        return self.x == other.x and self.y == other.y

    def __str__(self):
        return f"Point({self.x}, {self.y})"

    def distance_to(self, other):
        if not isinstance(other, Point):
            raise TypeError("other must be a Point")
        return math.sqrt((other.x - self.x) ** 2 + (other.y - self.y) ** 2)


class Vector(Point):
    def __str__(self):
        return f"Vector({self.x}, {self.y})"

    def __add__(self, other):
        if not isinstance(other, Vector):
            return NotImplemented
        return Vector(self.x + other.x, self.y + other.y)


p1 = Point(1, 2)
p2 = Point(4, 6)
print(p1)
print(p1 == Point(1, 2))
print(p1.distance_to(p2))

v1 = Vector(2, 3)
v2 = Vector(4, 5)
print(v1)
print(v1 + v2)


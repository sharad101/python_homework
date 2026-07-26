
# Task 5: Extending a Class
import math

class Point:

    def __init__(self, x, y):
        self.x = float(x)
        self.y = float(y)

    def distance(self, other):
        return math.sqrt((self.x - other.x) ** 2 + (self.y - other.y) ** 2)

    def __eq__(self, other):
        if isinstance(other, Point):
            return self.x == other.x and self.y == other.y
        return False

    def __str__(self):
        return f"Point({self.x}, {self.y})"

class Vector(Point):

    def __str__(self):
        return f"Vector({self.x}, {self.y})"

    def __add__(self, other):
        if isinstance(other, Vector):
            return Vector(self.x + other.x, self.y + other.y)
        raise TypeError("Can only add Vector to Vector")

if __name__ == "__main__":
    print("Executing Task 5: Point & Vector Demonstrations")

    p1 = Point(3, 4)
    p2 = Point(0, 0)
    p3 = Point(3, 4)

    print(f"p1: {p1}")
    print(f"p2: {p2}")
    print(f"Distance between p1 and p2: {p1.distance(p2)}")
    print(f"p1 == p3: {p1 == p3}")

    v1 = Vector(2, 5)
    v2 = Vector(3, -1)
    v3 = v1 + v2

    print(f"v1: {v1}")
    print(f"v2: {v2}")
    print(f"v1 + v2: {v3}")
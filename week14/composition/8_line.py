class Coordinate:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def distance(self, other):
        return ((self.x - other.x)**2 + (self.y - other.y)**2)**0.5

    def __str__(self):
        return "<" + str(self.x) + "," + str(self.y) + ">"


class Line:
    def __init__(self, start, end):
        if not isinstance(start, Coordinate) or not isinstance(end, Coordinate):
            raise ValueError("start and end must be Coordinate objects")
        self.start = start
        self.end = end

    def length(self):
        return self.start.distance(self.end)

    def midpoint(self):
        x = (self.start.x + self.end.x) / 2
        y = (self.start.y + self.end.y) / 2
        return Coordinate(x, y)

    def __str__(self):
        return str(self.start) + " -> " + str(self.end)


k = Line(Coordinate(0, 0), Coordinate(6, 8))
print(k.length(), k.midpoint())
print(k)

try:
    Line(3, 4)
except ValueError as error:
    print(f"ValueError: {error}")

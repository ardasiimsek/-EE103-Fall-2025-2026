class ShortFraction:
    def __init__(self, n, d):
        self.num = n
        self.denom = d

    def __str__(self):
        return str(self.num) + "/" + str(self.denom)


print(ShortFraction(1, 2) == ShortFraction(2, 4))


class Fraction:
    def __init__(self, n, d):
        self.num = n
        self.denom = d

    def __str__(self):
        return str(self.num) + "/" + str(self.denom)

    def __add__(self, other):
        num = self.num * other.denom + other.num * self.denom
        return Fraction(num, self.denom * other.denom)

    def __sub__(self, other):
        num = self.num * other.denom - other.num * self.denom
        return Fraction(num, self.denom * other.denom)

    def __truediv__(self, other):
        return Fraction(self.num * other.denom, self.denom * other.num)

    def __float__(self):
        return self.num / self.denom

    def __eq__(self, other):
        return self.num * other.denom == self.denom * other.num


f = Fraction(1, 2)
g = Fraction(1, 3)
print(f + g, f - g, f / g)
print(float(f / g))
print(f == Fraction(2, 4), f == g)

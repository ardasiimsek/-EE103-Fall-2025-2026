class BrokenThermometer:
    def __init__(self, celsius):
        self.celsius = celsius

    def to_fahrenheit():
        return celsius * 9 / 5 + 32

    def warm_up(self, degrees):
        celsius = self.celsius + degrees


t = BrokenThermometer(20)
try:
    t.to_fahrenheit()
except TypeError as error:
    print(f"TypeError: {error}")
t.warm_up(5)
print(t.celsius)


class Thermometer:
    def __init__(self, celsius):
        self.celsius = celsius

    def to_fahrenheit(self):
        return self.celsius * 9 / 5 + 32

    def warm_up(self, degrees):
        self.celsius = self.celsius + degrees


t = Thermometer(20)
t.warm_up(5)
print(t.celsius, t.to_fahrenheit())

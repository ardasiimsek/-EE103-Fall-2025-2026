class PlainDuration:
    def __init__(self, hours, minutes):
        self.hours = hours
        self.minutes = minutes


print(PlainDuration(2, 5))


class Duration:
    def __init__(self, hours, minutes):
        self.hours = hours
        self.minutes = minutes

    def __str__(self):
        if self.minutes < 10:
            return str(self.hours) + ":0" + str(self.minutes)
        return str(self.hours) + ":" + str(self.minutes)

    def __add__(self, other):
        minutes = self.minutes + other.minutes
        hours = self.hours + other.hours + minutes // 60
        return Duration(hours, minutes % 60)

    def __eq__(self, other):
        return self.hours == other.hours and self.minutes == other.minutes

    def __lt__(self, other):
        if self.hours == other.hours:
            return self.minutes < other.minutes
        return self.hours < other.hours


lecture = Duration(1, 45)
lab = Duration(2, 20)
print(Duration(2, 5), lecture + lab)
print(lecture.__add__(lab))
print(lecture < lab, lecture == Duration(1, 45))
print(min([lab, lecture, Duration(3, 0)]))

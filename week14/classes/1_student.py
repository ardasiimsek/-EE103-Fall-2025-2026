class Student:
    def __init__(self, name):
        self.name = name
        self.grades = []

    def add_grade(self, grade):
        self.grades.append(grade)

    def average(self):
        if len(self.grades) == 0:
            return 0
        return sum(self.grades) / len(self.grades)

    def has_passed(self, limit):
        return self.average() >= limit


s = Student("Ece")
print(s.name, s.average())
s.add_grade(70)
s.add_grade(45)
print(s.average())
print(s.has_passed(50), s.has_passed(60))

class Dog:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def birthday(self):
        self.age = self.age + 1


class Puppy(Dog):
    def play(self):
        return self.name + " is playing"


p = Puppy("Boncuk", 1)
p.birthday()
print(p.name, p.age)
print(p.play())

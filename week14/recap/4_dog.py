class Dog:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def birthday(self):
        self.age = self.age + 1


karabas = Dog("Karabas", 3)
pamuk = Dog("Pamuk", 5)
karabas.birthday()
print(karabas.age, pamuk.age)

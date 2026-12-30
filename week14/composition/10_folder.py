class Folder:
    def __init__(self, name, size):
        self.name = name
        self.size = size
        self.subfolders = []

    def add(self, folder):
        self.subfolders.append(folder)

    def total_size(self):
        total = self.size
        for folder in self.subfolders:
            total += folder.total_size()
        return total

    def count(self):
        total = 1
        for folder in self.subfolders:
            total += folder.count()
        return total


ee103 = Folder("EE103", 10)
week13 = Folder("Week13", 5)
week14 = Folder("Week14", 7)
data = Folder("data", 100)
ee103.add(week13)
ee103.add(week14)
week14.add(data)
print(data.total_size(), week14.total_size())
print(ee103.total_size(), ee103.count())

class Counter:
    def __init__(self):
        self.value = 0

    def click(self):
        self.value += 1


counter = Counter()
counter.click()
counter.click()
counter.click()
print(counter.value)

class Signal:
    def __init__(self, samples):
        self.samples = samples

    def __len__(self):
        return len(self.samples)

    def peak(self):
        return max([abs(sample) for sample in self.samples])

    def __add__(self, other):
        if len(self) != len(other):
            raise ValueError("Signals must have the same length")
        total = []
        for i in range(len(self)):
            total.append(self.samples[i] + other.samples[i])
        return Signal(total)


x = Signal([1, -4, 2])
noise = Signal([0.5, 0.5, -1])
print(len(x), x.peak())
print((x + noise).samples)

try:
    x + Signal([1, 2])
except ValueError as error:
    print(f"ValueError: {error}")

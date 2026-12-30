class Elevator:
    def __init__(self, top_floor):
        self.top_floor = top_floor
        self.floor = 0

    def go_to(self, floor):
        if floor < 0 or floor > self.top_floor:
            return 0
        travelled = abs(floor - self.floor)
        self.floor = floor
        return travelled


e = Elevator(6)
print(e.go_to(5), e.floor)
print(e.go_to(2), e.floor)
print(e.go_to(9), e.floor)

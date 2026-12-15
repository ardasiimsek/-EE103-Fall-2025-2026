grades = [45, 78, 92, 33, 60, 85, 51, 99]


def make_adder(n):
    def add(x):
        return x + n
    return add


def apply_to_all(L, f):
    return [f(e) for e in L]


add5 = make_adder(5)
add10 = make_adder(10)
print(add5(3), add10(3))

print(apply_to_all([1, 2, 3], add5))
print(apply_to_all([-1, 2, -3], abs))

print(apply_to_all(grades, make_adder(7)))

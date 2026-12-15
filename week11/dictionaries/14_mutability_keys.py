a = {"x": 1}
b = a
c = a.copy()
a["x"] = 99
print(a, b, c)

d1 = {(1, 2): "tuple key"}
print(d1)

try:
    d2 = {[1, 2]: "list key"}
except TypeError as error:
    print(f"TypeError: {error}")

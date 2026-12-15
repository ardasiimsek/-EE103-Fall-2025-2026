def to_current(V, R=220):
    return [round(v / R * 1000, 2) for v in V]


print(to_current([5.0, 3.3]))
print(to_current([5.0, 3.3], R=1000))

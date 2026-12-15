L1 = [4, 5, 6, 2, 3, 1]
del(L1[2])
print(f"del(L1[2])   -> {L1}")

L1 = [4, 5, 6, 2, 3, 1]
popped = L1.pop()
print(f"L1.pop()     -> {L1}, returned {popped}")

L1 = [4, 5, 6, 2, 3, 1]
L1.remove(6)
print(f"L1.remove(6) -> {L1}")

print("a)")
L = [1, 2, 3, 4]
for i in range(len(L)):
    L.append(i)
    print(L)

print("b)")
L = [1, 2, 3, 4]
i = 0
for e in L:
    L.append(i)
    print(L)
    i += 1
    if i == 6:
        break

print("c)")
L1 = [2, 1, 3]
L2 = [4, 5, 6]
L3 = L1 + L2
print(f"L3 = {L3}")
L1.extend([0, 6])
print(f"L1 = {L1}")
L1.append([0, 6])
print(f"L1 = {L1}")
L2.extend([[1, 2], [3, 4]])
print(f"L2 = {L2}")

print("d)")
L = [1, 2, 3, 4]
for e in L:
    L = L + L
    print(f"e = {e}, len(L) = {len(L)}")

print("e)")
L1 = [4, 5, 6]
print(id(L1))
L1.append(8)
print(id(L1))
L1.clear()
print(id(L1), L1)

L2 = [4, 5, 6]
print(id(L2))
L2.append(8)
L2 = []
print(id(L2), L2)

L1 = [1, 2, 3]
L2 = L1
L3 = L1[:]
L2[0] = 100
L3[1] = 200

breakpoint()

print(f"L1 = {L1}")
print(f"L2 = {L2}")
print(f"L3 = {L3}")

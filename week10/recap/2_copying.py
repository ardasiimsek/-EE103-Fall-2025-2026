import copy

L1 = ['Anna', 'Bell', ('age', 40), ['gender', 'female']]
L2 = L1
L3 = L1[:]
L4 = copy.deepcopy(L1)

L1[0] = 'Ana'
L1[3][1] = 'F'

print(f"L1 = {L1}")
print(f"L2 = {L2}")
print(f"L3 = {L3}")
print(f"L4 = {L4}")

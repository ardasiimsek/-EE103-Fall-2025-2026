L = []
L.append(2)
L.append('a')
L.append(4)
L.append([1, 2])
print(L)

print(f"len(L) = {len(L)}", len(L) == 4)
print(f"L[0] = {L[0]}", L[0] == 2)
print(f"L[1:3] = {L[1:3]}", L[1:3] == ['a', 4])
print(f"L[3] = {L[3]}", L[3] == [1, 2])

L_2 = [2, 'a'] + [5, 6]
print(f"L_2 = {L_2}", L_2 == [2, 'a', 5, 6])

print(f"max([3, 5, 0]) = {max([3, 5, 0])}")

L[3] = 'I am mutable'
print(L)

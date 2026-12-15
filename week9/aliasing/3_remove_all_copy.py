def remove_all(L, e):
    L_copy = L[:]
    for elem in L_copy:
        if elem == e:
            L.remove(e)
            print(L)


L = [1, 2, 2, 2]
remove_all(L, 2)
print(f"L = {L}")

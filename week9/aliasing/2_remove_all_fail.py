def remove_all(L, e):
    for elem in L:
        if elem == e:
            L.remove(e)
            print(L)


L = [1, 2, 2, 2]
remove_all(L, 2)
print(f"L = {L}")

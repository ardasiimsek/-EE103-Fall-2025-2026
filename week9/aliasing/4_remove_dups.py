def remove_dups_alias(L1, L2):
    L1_copy = L1
    for e in L1_copy:
        if e in L2:
            L1.remove(e)


def remove_dups_clone(L1, L2):
    L1_copy = L1[:]
    for e in L1_copy:
        if e in L2:
            L1.remove(e)


L1 = [1, 2, 3, 4]
L2 = [1, 2, 5, 6]
remove_dups_alias(L1, L2)
print(f"alias version: L1 = {L1}")

L1 = [1, 2, 3, 4]
remove_dups_clone(L1, L2)
print(f"clone version: L1 = {L1}")

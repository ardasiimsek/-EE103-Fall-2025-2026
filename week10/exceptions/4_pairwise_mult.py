def pairwise_mult(L1, L2):
    result = []
    for i in range(len(L1)):
        if type(L1[i]) == str or type(L2[i]) == str:
            raise ValueError("Lists must not contain strings")
        result.append(L1[i] * L2[i])
    return result


L1 = [4, 5, 6]
L2 = [1, 2, 3]
print(pairwise_mult(L1, L2))

L1 = [4, 5, 6]
L2 = [1, "2", 3]
try:
    print(pairwise_mult(L1, L2))
except ValueError as error:
    print(f"ValueError: {error}")

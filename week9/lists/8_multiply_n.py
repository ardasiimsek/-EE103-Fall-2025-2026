def multiply_n(L, n):
    for i in range(len(L)):
        L[i] = L[i] * n


Lin = [2, 3, 4]
multiply_n(Lin, 3)
print(f"Lin = {Lin}")

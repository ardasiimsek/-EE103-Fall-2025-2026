def pairwise_mult(L1, L2):
    for e in L1 + L2:
        assert type(e) == int, f"{e!r} is not an integer"
    return [L1[i] * L2[i] for i in range(len(L1))]


print(pairwise_mult([4, 5, 6], [1, 2, 3]))

try:
    print(pairwise_mult([4, 5, 6], [1, "2", 3]))
except AssertionError as error:
    print(f"AssertionError: {error}")

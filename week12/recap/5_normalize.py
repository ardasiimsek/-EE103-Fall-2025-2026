def normalize(L):
    assert len(L) > 0, "Empty list"
    biggest = max(L)
    return [round(x / biggest, 2) for x in L]


print(normalize([2, 4, 5]))

try:
    normalize([])
except AssertionError as error:
    print(f"Error: {error}")

def print_half(L):
    for e in L:
        try:
            print(e / 2)
        except Exception as error:
            print(f"Cannot halve {e!r}: {error}")


print_half([4, 8, 10])
print_half([4, "8", 10])

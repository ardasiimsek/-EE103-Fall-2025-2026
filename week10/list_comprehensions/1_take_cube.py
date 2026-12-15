def take_cube(L):
    result = []
    for e in L:
        if e % 2 == 0:
            result.append(e ** 3)
    return result


def take_cube_oneliner(L):
    return [e ** 3 for e in L if e % 2 == 0]


print(take_cube([2, 3, 1]))
print(take_cube_oneliner([2, 3, 1]))

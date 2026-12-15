def eliminate_integers(L):
    result = []
    for e in L:
        if type(e) != int:
            result.append(e)
    return result


def eliminate_integers_oneliner(L):
    return [e for e in L if type(e) != int]


L = [1, 'a', 2.5, 3, [4], 'b', 7]
print(eliminate_integers(L))
print(eliminate_integers_oneliner(L))

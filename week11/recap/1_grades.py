grades = [45, 78, 92, 33, 60, 85, 51, 99]


def passed(L):
    result = []
    for g in L:
        if g >= 50:
            result.append(g)
    return result


def passed_oneliner(L):
    return [g for g in L if g >= 50]


def curve(L, bonus=5):
    return [min(g + bonus, 100) for g in L]


print(passed(grades))
print(passed_oneliner(grades))
print(curve(grades))
print(curve(grades, 10))
print(curve(grades, bonus=20))

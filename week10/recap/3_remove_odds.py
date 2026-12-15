def remove_odds(L):
    return [x for x in L if x % 2 == 0]


print(remove_odds([1, 2, 3, 4, 5, 6, 7]))
print(remove_odds(list(range(1, 100))))

def scale_list(L, coefficient):
    return [x * coefficient for x in L]


print(scale_list([1, 2, 3], 2))
print(scale_list(list(range(5, 26)), 3))

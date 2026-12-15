def series(R):
    if R == []:
        return 0
    return R[0] + series(R[1:])


print(series([100, 220, 330]), series([]))

def power_recur(n, p):
    if p == 0:
        return 1
    return n * power_recur(n, p - 1)


print(power_recur(2, 10), power_recur(5, 0))

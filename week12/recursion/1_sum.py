def sum_iter(n):
    total = 0
    for i in range(1, n + 1):
        total += i
    return total


def sum_recur(n):
    if n == 1:
        return 1
    return n + sum_recur(n - 1)


for n in range(1, 11):
    assert sum_iter(n) == sum_recur(n)
print("sum_iter and sum_recur agree for n = 1..10")
print(sum_recur(5))

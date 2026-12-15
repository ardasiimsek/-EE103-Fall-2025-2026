def count_digits(n):
    if n < 10:
        return 1
    return 1 + count_digits(n // 10)


def sum_digits(n):
    if n < 10:
        return n
    return n % 10 + sum_digits(n // 10)


print(count_digits(7), count_digits(2026), sum_digits(2026))

def multiply_all(numbers):
    product = 1
    for n in numbers:
        product *= n
    return product


def sum_all(numbers):
    total = 0
    for n in numbers:
        total += n
    return total


def combine_range(n, combiner):
    numbers = list(range(1, n + 1))
    return combiner(numbers)


print(f"5! = {combine_range(5, multiply_all)}")
print(f"1 + ... + 5 = {combine_range(5, sum_all)}")
print(f"0! = {combine_range(0, multiply_all)}")

def multiply_all(numbers):
    product = 1
    for n in numbers:
        product *= n
    return product


def multiply_all_robust(numbers):
    product = 1
    for n in numbers:
        try:
            product *= float(n)
        except (ValueError, TypeError):
            print(f"Skipping invalid value: {n!r}")
    return product


def sum_all_robust(numbers):
    total = 0
    for n in numbers:
        try:
            total += float(n)
        except (ValueError, TypeError):
            print(f"Skipping invalid value: {n!r}")
    return total


try:
    print(multiply_all(["3", "4", "5", "6"]))
except TypeError as error:
    print(f"TypeError: {error}")

print(multiply_all_robust(["3", "4", "5", "6"]))
print(sum_all_robust(["3", "4", "five", "6"]))

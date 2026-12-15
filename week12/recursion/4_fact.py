def fact_broken(n):
    if n == 1:
        return 1
    else:
        return n * fact_broken(n - 1)


try:
    fact_broken(0)
except RecursionError as error:
    print(f"RecursionError: {error}")


def fact(n):
    assert n >= 0, "n must be non-negative"
    if n == 0:
        return 1
    else:
        return n * fact(n - 1)


print(fact(0), fact(5))

try:
    fact(-2)
except AssertionError as error:
    print(f"AssertionError: {error}")

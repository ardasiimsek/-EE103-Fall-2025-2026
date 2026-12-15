def divide_unsafe(a, b):
    return a / b


def divide(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        return float("inf")


try:
    divide_unsafe(10, 0)
except ZeroDivisionError as error:
    print(f"ZeroDivisionError: {error}")

print(divide(10, 2))
print(divide(10, 0))

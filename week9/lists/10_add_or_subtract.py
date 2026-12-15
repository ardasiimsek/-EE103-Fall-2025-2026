def add_or_subtract(odd_even, numbers):
    for i in range(len(odd_even)):
        if odd_even[i] % 2 == 0:
            numbers[i] += odd_even[i]
        else:
            numbers[i] -= odd_even[i]
    return numbers


print(add_or_subtract([1, 2, 3, 4], [10, 10, 10, 10]))

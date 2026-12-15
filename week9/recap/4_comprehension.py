numbers = [3, 6, 9, 12, 15, 18]

evens = [n for n in numbers if n % 2 == 0]
print(f"evens = {evens}")

odd_squares = [n ** 2 for n in numbers if n % 2 == 1]
print(f"odd_squares = {odd_squares}")

for i, n in enumerate(numbers):
    print(i, n)

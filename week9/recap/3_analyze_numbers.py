def analyze_numbers(L):
    squares = [x ** 2 for x in L]
    return (len(L), sum(L), squares)


count, total, squares = analyze_numbers([1, 2, 3, 4])
print(f"count = {count}, total = {total}, squares = {squares}")

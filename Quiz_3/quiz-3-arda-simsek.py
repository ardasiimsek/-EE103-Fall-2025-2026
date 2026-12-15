from list_tools import get_stats

list_odd_nums = [n for n in range(1, 10) if n % 2 == 1]
print(list_odd_nums)

minimum, maximum, average = get_stats(list_odd_nums)
print(f"Min: {minimum}, Max: {maximum}, Average: {average:.2f}")
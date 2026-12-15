def percentage(part, total):
    assert total > 0, "Total must be positive"
    assert 0 <= part <= total, "Part out of range"
    return 100 * part / total


print(percentage(30, 40))

for part, total in [(5, 0), (50, 40)]:
    try:
        percentage(part, total)
    except AssertionError as error:
        print(f"AssertionError: {error}")

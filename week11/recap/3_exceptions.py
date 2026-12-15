def safe_int(text):
    try:
        return int(text)
    except ValueError:
        print("Invalid number: " + text)
        return None


def parse_scores(texts):
    scores = []
    for t in texts:
        value = safe_int(t)
        if value is not None:
            scores.append(value)
    return scores


def average_unsafe(L):
    return sum(L) / len(L)


def average(L):
    try:
        return sum(L) / len(L)
    except ZeroDivisionError:
        return 0.0


print(safe_int("42"), safe_int("4.2"), safe_int("abc"))
print(parse_scores(["90", "eighty", "75", "", "100"]))

try:
    average_unsafe([])
except ZeroDivisionError as error:
    print(f"ZeroDivisionError: {error}")

print(average([90, 75, 100]), average([]))

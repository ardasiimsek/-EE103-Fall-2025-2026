def safe_number(text):
    try:
        return float(text)
    except ValueError:
        print("Bad value: " + text)
        return None


def clean(texts):
    values = [safe_number(t) for t in texts]
    return [v for v in values if v is not None]


print(clean(["1.5", "two", "4", "", "0"]))

def years_to_days(age_text):
    try:
        age = int(age_text)
    except ValueError:
        print("Invalid number!")
        return None
    assert age >= 0, "Age cannot be negative"
    return age * 365


print(years_to_days("20"))
print(years_to_days("hello"))

try:
    print(years_to_days("-5"))
except AssertionError as error:
    print(f"AssertionError: {error}")

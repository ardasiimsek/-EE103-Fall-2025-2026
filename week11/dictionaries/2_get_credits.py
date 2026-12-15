def get_credits(credits, courses):
    result = []
    for c in courses:
        if c in credits:
            result.append(credits[c])
        else:
            result.append(0)
    return result


credits = {"EE103": 4, "MATH145": 5, "PHYS121": 4, "ENG101": 3}
print(get_credits(credits, ["MATH145", "EE999", "EE103"]))

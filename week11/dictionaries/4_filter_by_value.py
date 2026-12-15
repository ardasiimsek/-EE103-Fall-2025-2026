def filter_by_value(d, minimum):
    result = {}
    for key, value in d.items():
        if value >= minimum:
            result[key] = value
    return result


def filter_by_value_oneliner(d, minimum):
    return {key: value for key, value in d.items() if value >= minimum}


credits = {"EE103": 4, "MATH145": 5, "PHYS121": 4, "ENG101": 3}
print(filter_by_value(credits, 4))
print(filter_by_value_oneliner(credits, 4))
print(credits)

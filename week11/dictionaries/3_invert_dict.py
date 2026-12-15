def invert_dict(d):
    inverted = {}
    for key, value in d.items():
        inverted[value] = key
    return inverted


rooms = {"EE103": "Z40", "MATH145": "A101", "PHYS121": "B12"}
print(invert_dict(rooms))

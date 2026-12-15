import copy

List_1 = [[1, 2], [3, 4], [5, 6]]
List_2 = List_1[:]
List_3 = copy.copy(List_1)
List_4 = copy.deepcopy(List_1)
List_1.append([7, 8])
List_1[1][0] = 33

print(f"List_1 = {List_1}")
print(f"List_2 = {List_2}")
print(f"List_3 = {List_3}")
print(f"List_4 = {List_4}")

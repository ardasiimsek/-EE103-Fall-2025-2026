data = (10, 20, (30, 40), 50, 60)

print(f"len(data) = {len(data)}")
print(f"data[2][1] = {data[2][1]}")
print(f"data[-3][-1] = {data[-3][-1]}")

a, b = data[0], data[1]
print(f"a = {a}, b = {b}")

a, b = b, a
print(f"after swap: a = {a}, b = {b}")

data = [5, 10, 15, 20, [9, 7], 25]

print(f"len(data) = {len(data)}")

data.append(30)
print(data)

data.insert(2, 12)
print(data)

data.remove([9, 7])
print(data)

data[0] = 100
print(data)

removed = data.pop()
print(data, "removed =", removed)

ascending = sorted(data)
descending = sorted(data, reverse=True)
print(f"ascending  = {ascending}")
print(f"descending = {descending}")

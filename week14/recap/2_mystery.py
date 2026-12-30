def mystery(n):
    if n < 2:
        return str(n)
    else:
        return mystery(n // 2) + str(n % 2)


print(mystery(6))
print(mystery(9))

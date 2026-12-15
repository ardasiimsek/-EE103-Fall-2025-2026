def to_binary(n):
    if n < 2:
        return str(n)
    return to_binary(n // 2) + str(n % 2)


print(to_binary(13), to_binary(0), to_binary(255))
print(bin(13), bin(0), bin(255))

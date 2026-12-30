def count_char(s, c):
    if s == "":
        return 0
    if s[0] == c:
        return 1 + count_char(s[1:], c)
    return count_char(s[1:], c)


print(count_char("banana", "a"), count_char("", "a"))

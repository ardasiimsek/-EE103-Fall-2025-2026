def organize_words(sen):
    words = sen.split()

    alphabetical = words[:]
    alphabetical.sort()

    reverse_alphabetical = sorted(words, reverse=True)

    reverse_order = words[:]
    reverse_order.reverse()

    return (alphabetical, reverse_alphabetical, reverse_order)


print(organize_words("look at this photograph"))

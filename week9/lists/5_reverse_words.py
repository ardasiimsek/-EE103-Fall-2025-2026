def reverse_words(sen):
    words = sen.split()
    words.reverse()
    return ' '.join(words)


print(reverse_words("Hello it's me"))

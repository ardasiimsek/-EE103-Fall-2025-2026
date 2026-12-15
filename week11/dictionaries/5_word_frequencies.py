text = ("Engineering is about solving problems. Good engineers test their "
        "code, and good code solves problems. Test early, test often, and "
        "solve the problem!")


def word_frequencies(text):
    text = text.lower()
    for mark in ".,!?":
        text = text.replace(mark, "")
    freq = {}
    for word in text.split():
        if word in freq:
            freq[word] += 1
        else:
            freq[word] = 1
    return freq


def most_frequent(freq):
    best = max(freq.values())
    words = [word for word, count in freq.items() if count == best]
    return (words, best)


def words_at_least(freq, n):
    return sorted([word for word, count in freq.items() if count >= n])


freq = word_frequencies(text)
print(freq["test"], freq["good"], freq["about"])
print(most_frequent(freq))
print(words_at_least(freq, 2))

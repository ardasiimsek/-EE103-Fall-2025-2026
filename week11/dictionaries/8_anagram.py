def letter_counts(word):
    counts = {}
    for letter in word.lower():
        if letter == " ":
            continue
        counts[letter] = counts.get(letter, 0) + 1
    return counts


def is_anagram(word1, word2):
    return letter_counts(word1) == letter_counts(word2)


print(letter_counts("circuit"))
print(is_anagram("listen", "silent"))
print(is_anagram("python", "typhoon"))

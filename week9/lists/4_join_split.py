L = ['a', 'b', 'c']
print(''.join(L))
print('_'.join(L))

L = [1, 2, 3]
try:
    print(''.join(L))
except TypeError as error:
    print(f"TypeError: {error}")

greet_anna = 'Hello Anna'
words = greet_anna.split()
print(words)
print(' '.join(words))

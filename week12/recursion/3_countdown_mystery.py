def countdown(n):
    if n == 0:
        print("Liftoff!")
    else:
        print(n)
        countdown(n - 1)


def mystery(n):
    if n == 0:
        print("Liftoff!")
    else:
        mystery(n - 1)
        print(n)


countdown(3)
mystery(3)

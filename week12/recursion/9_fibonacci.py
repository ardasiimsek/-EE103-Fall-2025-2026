import sys
import time


def fib(n):
    if n == 0:
        return 0
    if n == 1:
        return 1
    return fib(n - 1) + fib(n - 2)


def fib_iter(n):
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    return a


print(fib(10))

start = time.time()
print(fib(35), f"recursive: {time.time() - start:.3f} s")
start = time.time()
print(fib_iter(35), f"iterative: {time.time() - start:.6f} s")


def sum_recur(n):
    if n == 1:
        return 1
    return n + sum_recur(n - 1)


def works(n):
    try:
        sum_recur(n)
        return True
    except RecursionError:
        return False


low, high = 900, 5000
while high - low > 1:
    mid = (low + high) // 2
    if works(mid):
        low = mid
    else:
        high = mid

print(f"largest n that works: {low}")
print(f"sys.getrecursionlimit(): {sys.getrecursionlimit()}")

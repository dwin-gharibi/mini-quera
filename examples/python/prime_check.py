# Prime Check - Python Solution
# Problem: Given an integer N, determine if it's prime
# Time Limit: 1 second
# Memory Limit: 128 MB

import math

def is_prime(n):
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    for i in range(3, int(math.sqrt(n)) + 1, 2):
        if n % i == 0:
            return False
    return True

n = int(input())
if is_prime(n):
    print("YES")
else:
    print("NO")

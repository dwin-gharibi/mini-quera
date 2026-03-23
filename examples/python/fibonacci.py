# Fibonacci Number - Python Solution
# Problem: Given an integer N, print the Nth Fibonacci number
# Time Limit: 1 second
# Memory Limit: 128 MB

def fibonacci(n):
    if n <= 1:
        return n
    a, b = 0, 1
    for _ in range(2, n + 1):
        a, b = b, a + b
    return b

n = int(input())
print(fibonacci(n))

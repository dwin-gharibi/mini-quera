# Factorial - Python Solution
# Problem: Given an integer N, print N! (factorial of N)
# Time Limit: 1 second
# Memory Limit: 128 MB

def factorial(n):
    if n == 0 or n == 1:
        return 1
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result

n = int(input())
print(factorial(n))

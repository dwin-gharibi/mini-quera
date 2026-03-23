# Example Solutions for mini-quera

This directory contains example solutions for common programming problems in multiple languages.

## Problems

### 1. A + B

**Description:** Given two integers A and B, print their sum.

**Input:** Two integers A and B separated by a space (1 ≤ A, B ≤ 1000)

**Output:** The sum of A and B

**Example:**
```
Input:  3 5
Output: 8
```

**Solutions:**
- [Python](python/a_plus_b.py)
- [C++](cpp/a_plus_b.cpp)
- [Java](java/APlusB.java)

---

### 2. Factorial

**Description:** Given an integer N, print N! (factorial of N).

**Input:** A single integer N (1 ≤ N ≤ 20)

**Output:** The factorial of N

**Example:**
```
Input:  5
Output: 120
```

**Solutions:**
- [Python](python/factorial.py)
- [C++](cpp/factorial.cpp)
- [Java](java/Factorial.java)

---

### 3. Fibonacci Number

**Description:** Given an integer N, print the Nth Fibonacci number (0-indexed).

**Input:** A single integer N (0 ≤ N ≤ 50)

**Output:** The Nth Fibonacci number

**Example:**
```
Input:  6
Output: 8
```

**Fibonacci Sequence:** 0, 1, 1, 2, 3, 5, 8, 13, 21, ...

**Solutions:**
- [Python](python/fibonacci.py)
- [C++](cpp/fibonacci.cpp)
- [Java](java/Fibonacci.java)

---

### 4. Prime Check

**Description:** Given an integer N, determine if it's a prime number.

**Input:** A single integer N (1 ≤ N ≤ 10^9)

**Output:** "YES" if N is prime, "NO" otherwise

**Example:**
```
Input:  17
Output: YES

Input:  20
Output: NO
```

**Solutions:**
- [Python](python/prime_check.py)
- [C++](cpp/prime_check.cpp)
- [Java](java/PrimeCheck.java)

---

## Submit Your Solution

Use the API to submit your solutions:

```bash
# Python
curl -X POST http://localhost:8000/api/submissions/ \
  -H "Authorization: Bearer YOUR_TOKEN" \
  -F "problem=1" \
  -F "language=python" \
  -F "code_file=@examples/python/a_plus_b.py"

# C++
curl -X POST http://localhost:8000/api/submissions/ \
  -H "Authorization: Bearer YOUR_TOKEN" \
  -F "problem=1" \
  -F "language=cpp" \
  -F "code_file=@examples/cpp/a_plus_b.cpp"

# Java
curl -X POST http://localhost:8000/api/submissions/ \
  -H "Authorization: Bearer YOUR_TOKEN" \
  -F "problem=1" \
  -F "language=java" \
  -F "code_file=@examples/java/APlusB.java"
```

## Language-Specific Notes

### Python
- Use `input()` to read from stdin
- Use `print()` to write to stdout
- Python 3.12 is used for execution

### C++
- Use `cin` and `cout` or `scanf` and `printf`
- Compile with `g++ -std=c++17 -O2`
- Include necessary headers

### Java
- Main class must be named `Solution`
- Use `Scanner` or `BufferedReader` for input
- Java 17 is used for execution

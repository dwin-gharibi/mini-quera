// Factorial - C++ Solution
// Problem: Given an integer N, print N! (factorial of N)
// Time Limit: 1 second
// Memory Limit: 128 MB

#include <iostream>
using namespace std;

int main() {
    int n;
    cin >> n;
    
    long long result = 1;
    for (int i = 2; i <= n; i++) {
        result *= i;
    }
    
    cout << result << endl;
    return 0;
}

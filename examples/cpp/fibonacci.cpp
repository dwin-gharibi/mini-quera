// Fibonacci Number - C++ Solution
// Problem: Given an integer N, print the Nth Fibonacci number
// Time Limit: 1 second
// Memory Limit: 128 MB

#include <iostream>
using namespace std;

int main() {
    int n;
    cin >> n;
    
    if (n <= 1) {
        cout << n << endl;
        return 0;
    }
    
    int a = 0, b = 1;
    for (int i = 2; i <= n; i++) {
        int temp = a + b;
        a = b;
        b = temp;
    }
    
    cout << b << endl;
    return 0;
}

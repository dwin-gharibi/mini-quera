// Fibonacci Number - Java Solution
// Problem: Given an integer N, print the Nth Fibonacci number
// Time Limit: 1 second
// Memory Limit: 128 MB

import java.util.Scanner;

public class Solution {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int n = sc.nextInt();
        
        if (n <= 1) {
            System.out.println(n);
            return;
        }
        
        int a = 0, b = 1;
        for (int i = 2; i <= n; i++) {
            int temp = a + b;
            a = b;
            b = temp;
        }
        
        System.out.println(b);
        sc.close();
    }
}

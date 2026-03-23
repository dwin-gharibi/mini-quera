// Factorial - Java Solution
// Problem: Given an integer N, print N! (factorial of N)
// Time Limit: 1 second
// Memory Limit: 128 MB

import java.util.Scanner;

public class Solution {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int n = sc.nextInt();
        
        long result = 1;
        for (int i = 2; i <= n; i++) {
            result *= i;
        }
        
        System.out.println(result);
        sc.close();
    }
}

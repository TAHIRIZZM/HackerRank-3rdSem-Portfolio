#!/bin/python3
"""
HackerRank: Diagonal Difference
Approach: Traverse row i from 0..n-1, summing primary (arr[i][i]) and secondary (arr[i][n-1-i]) diagonals.
Time Complexity: O(n), where n is the matrix dimension (n x n).
Space Complexity: O(1) auxiliary space.
"""
import os


def diagonalDifference(arr):
    n = len(arr)
    primary = 0
    secondary = 0
    # Accumulate both diagonals in a single O(n) loop.
    for i in range(n):
        primary += arr[i][i]
        secondary += arr[i][n - 1 - i]
    return abs(primary - secondary)


if __name__ == "__main__":
    if "OUTPUT_PATH" in os.environ:
        fptr = open(os.environ["OUTPUT_PATH"], "w")
        n = int(input().strip())
        arr = [list(map(int, input().rstrip().split())) for _ in range(n)]
        result = diagonalDifference(arr)
        fptr.write(str(result) + "\n")
        fptr.close()
    else:
        assert diagonalDifference([[11, 2, 4], [4, 5, 6], [10, 8, -12]]) == 15
        print("04-diagonal-difference: local test passed!")

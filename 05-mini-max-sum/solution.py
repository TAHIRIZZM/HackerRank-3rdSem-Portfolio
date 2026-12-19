#!/bin/python3
"""
HackerRank: Mini-Max Sum
Approach: Compute total sum, minimum element, and maximum element in one pass.
Min sum = total - max_val; Max sum = total - min_val.
Time Complexity: O(n) (here n = 5, so O(1)).
Space Complexity: O(1) auxiliary space.
"""
import os


def miniMaxSum(arr):
    # Single pass avoids O(n log n) sorting.
    total = sum(arr)
    min_sum = total - max(arr)
    max_sum = total - min(arr)
    print(f"{min_sum} {max_sum}")
    return min_sum, max_sum


if __name__ == "__main__":
    if "RUN_STDIN" in os.environ:
        arr = list(map(int, input().rstrip().split()))
        miniMaxSum(arr)
    else:
        assert miniMaxSum([1, 2, 3, 4, 5]) == (10, 14)
        print("05-mini-max-sum: local test passed!")

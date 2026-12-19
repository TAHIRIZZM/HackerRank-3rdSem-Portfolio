#!/bin/python3
"""
HackerRank: A Very Big Sum
Approach: Sum 64-bit integers in a single pass (Python ints have arbitrary precision).
Time Complexity: O(n), where n is the number of elements.
Space Complexity: O(1) auxiliary space.
"""
import os


def aVeryBigSum(ar):
    # Sum all large integers without overflow.
    total = 0
    for num in ar:
        total += num
    return total


if __name__ == "__main__":
    if "OUTPUT_PATH" in os.environ:
        fptr = open(os.environ["OUTPUT_PATH"], "w")
        ar_count = int(input().strip())
        ar = list(map(int, input().rstrip().split()))
        result = aVeryBigSum(ar)
        fptr.write(str(result) + "\n")
        fptr.close()
    else:
        assert aVeryBigSum([1000000001, 1000000002, 1000000003, 1000000004, 1000000005]) == 5000000015
        print("03-a-very-big-sum: local test passed!")

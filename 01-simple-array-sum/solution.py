#!/bin/python3
"""
HackerRank: Simple Array Sum
Approach: Iterate through the array once and accumulate the sum of all elements.
Time Complexity: O(n), where n is the number of elements.
Space Complexity: O(1) auxiliary space (excluding input array).
"""
import os


def simpleArraySum(ar):
    # Accumulate all integers in the array in a single linear pass.
    total = 0
    for num in ar:
        total += num
    return total


if __name__ == "__main__":
    if "OUTPUT_PATH" in os.environ:
        fptr = open(os.environ["OUTPUT_PATH"], "w")
        ar_count = int(input().strip())
        ar = list(map(int, input().rstrip().split()))
        result = simpleArraySum(ar)
        fptr.write(str(result) + "\n")
        fptr.close()
    else:
        assert simpleArraySum([1, 2, 3, 4, 10, 11]) == 31
        print("01-simple-array-sum: local test passed!")

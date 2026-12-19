#!/bin/python3
"""
HackerRank: Compare the Triplets
Approach: Compare corresponding elements a[i] and b[i] for i in 0..2.
Time Complexity: O(1) — fixed 3-element comparison.
Space Complexity: O(1) — constant output pair [alice, bob].
"""
import os


def compareTriplets(a, b):
    alice = 0
    bob = 0
    # Award 1 point to the higher score at each category index.
    for x, y in zip(a, b):
        if x > y:
            alice += 1
        elif y > x:
            bob += 1
    return [alice, bob]


if __name__ == "__main__":
    if "OUTPUT_PATH" in os.environ:
        fptr = open(os.environ["OUTPUT_PATH"], "w")
        a = list(map(int, input().rstrip().split()))
        b = list(map(int, input().rstrip().split()))
        result = compareTriplets(a, b)
        fptr.write(" ".join(map(str, result)) + "\n")
        fptr.close()
    else:
        assert compareTriplets([5, 6, 7], [3, 6, 10]) == [1, 1]
        assert compareTriplets([17, 28, 30], [99, 16, 8]) == [2, 1]
        print("02-compare-the-triplets: local test passed!")

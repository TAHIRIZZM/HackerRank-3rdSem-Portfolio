// HackerRank: Mini-Max Sum
// Approach: Track total sum, min, and max using 64-bit integers.
// Time Complexity: O(n) | Space Complexity: O(1)
#include <algorithm>
#include <iostream>
#include <vector>

void miniMaxSum(const std::vector<int>& arr) {
    long long total = 0;
    int minVal = arr[0], maxVal = arr[0];
    for (int x : arr) {
        total += x;
        minVal = std::min(minVal, x);
        maxVal = std::max(maxVal, x);
    }
    std::cout << (total - maxVal) << " " << (total - minVal) << "\n";
}

int main() {
    std::vector<int> arr(5);
    for (int i = 0; i < 5; ++i) std::cin >> arr[i];
    miniMaxSum(arr);
    return 0;
}

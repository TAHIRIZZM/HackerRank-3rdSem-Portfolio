// HackerRank: Simple Array Sum
// Approach: Single pass accumulation over the input vector.
// Time Complexity: O(n) | Space Complexity: O(1) auxiliary
#include <iostream>
#include <vector>

int simpleArraySum(const std::vector<int>& ar) {
    int total = 0;
    for (int num : ar) {
        total += num; // Add each element to running total
    }
    return total;
}

int main() {
    int n;
    if (!(std::cin >> n)) return 0;
    std::vector<int> ar(n);
    for (int i = 0; i < n; ++i) std::cin >> ar[i];
    std::cout << simpleArraySum(ar) << "\n";
    return 0;
}

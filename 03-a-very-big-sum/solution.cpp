// HackerRank: A Very Big Sum
// Approach: Use 64-bit signed integer (long long) to avoid 32-bit overflow.
// Time Complexity: O(n) | Space Complexity: O(1) auxiliary
#include <iostream>
#include <vector>

long aVeryBigSum(const std::vector<long>& ar) {
    long total = 0;
    for (long num : ar) {
        total += num; // 64-bit accumulation
    }
    return total;
}

int main() {
    int n;
    if (!(std::cin >> n)) return 0;
    std::vector<long> ar(n);
    for (int i = 0; i < n; ++i) std::cin >> ar[i];
    std::cout << aVeryBigSum(ar) << "\n";
    return 0;
}

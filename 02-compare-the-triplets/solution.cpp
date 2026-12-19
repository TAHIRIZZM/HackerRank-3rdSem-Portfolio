// HackerRank: Compare the Triplets
// Approach: Pairwise comparison across 3 fixed indices.
// Time Complexity: O(1) | Space Complexity: O(1)
#include <iostream>
#include <vector>

std::vector<int> compareTriplets(const std::vector<int>& a, const std::vector<int>& b) {
    int alice = 0, bob = 0;
    for (size_t i = 0; i < 3; ++i) {
        if (a[i] > b[i]) ++alice;
        else if (b[i] > a[i]) ++bob;
    }
    return {alice, bob};
}

int main() {
    std::vector<int> a(3), b(3);
    for (int i = 0; i < 3; ++i) std::cin >> a[i];
    for (int i = 0; i < 3; ++i) std::cin >> b[i];
    auto res = compareTriplets(a, b);
    std::cout << res[0] << " " << res[1] << "\n";
    return 0;
}

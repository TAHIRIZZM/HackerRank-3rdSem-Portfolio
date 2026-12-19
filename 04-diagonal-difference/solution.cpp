// HackerRank: Diagonal Difference
// Approach: Single O(n) pass summing primary (i, i) and secondary (i, n-1-i) diagonals.
// Time Complexity: O(n) | Space Complexity: O(1) auxiliary
#include <cstdlib>
#include <iostream>
#include <vector>

int diagonalDifference(const std::vector<std::vector<int>>& arr) {
    int n = static_cast<int>(arr.size());
    int primary = 0, secondary = 0;
    for (int i = 0; i < n; ++i) {
        primary += arr[i][i];
        secondary += arr[i][n - 1 - i];
    }
    return std::abs(primary - secondary);
}

int main() {
    int n;
    if (!(std::cin >> n)) return 0;
    std::vector<std::vector<int>> arr(n, std::vector<int>(n));
    for (int i = 0; i < n; ++i)
        for (int j = 0; j < n; ++j) std::cin >> arr[i][j];
    std::cout << diagonalDifference(arr) << "\n";
    return 0;
}

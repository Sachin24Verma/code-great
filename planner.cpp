#include <iostream>
#include <vector>
#include <algorithm>
using namespace std;

// 0/1 knapsack: maximize total priority points without exceeding the budget.
int main() {
    int budget, n;
    if (!(cin >> budget >> n) || budget < 1 || budget > 20000 || n < 1 || n > 40) return 1;
    vector<int> cost(n), impact(n);
    for (int i = 0; i < n; ++i) {
        if (!(cin >> cost[i] >> impact[i]) || cost[i] < 1 || cost[i] > 20000 || impact[i] < 1 || impact[i] > 100) return 1;
    }
    vector<vector<int>> dp(n + 1, vector<int>(budget + 1));
    for (int i = 1; i <= n; ++i) {
        for (int b = 0; b <= budget; ++b) {
            dp[i][b] = dp[i-1][b];
            if (cost[i-1] <= b)
                dp[i][b] = max(dp[i][b], dp[i-1][b-cost[i-1]] + impact[i-1]);
        }
    }
    // Prefer the lowest spend among all equally optimal plans.
    int b = 0;
    while (dp[n][b] < dp[n][budget]) ++b;
    int spent = b;
    vector<int> selected;
    for (int i = n; i > 0; --i) {
        if (dp[i][b] != dp[i-1][b]) {
            selected.push_back(i-1);
            b -= cost[i-1];
        }
    }
    reverse(selected.begin(), selected.end());
    cout << "{\"impact\":" << dp[n][budget] << ",\"spent\":" << spent << ",\"remaining\":" << budget-spent << ",\"selected\":[";
    for (size_t i=0; i<selected.size(); ++i) { if(i) cout << ','; cout << selected[i]; }
    cout << "]}\n";
}

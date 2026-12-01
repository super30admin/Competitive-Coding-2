"""
We are given weights array, profits array and capacity and we will have to find the maximum profit.
"""

# We are using DP.

# Time Complexity : O(m * n)

# Space complexity : O(m*n)

class Solution:
    def maxProfit(self, weights, profits, capacity):
        m = len(weights)
        n = capacity
        dp = [[0 for i in range(0,n+1)] for i in range(0, m+1)]
        for i in range(1, m+1):
            for j in range(1, n+1):
                if j < weights[i-1]:
                    dp[i][j] = dp[i-1][j]
                else:
                    dp[i][j] = max(dp[i-1][j], dp[i-1][j - weights[i-1]] + profits[i-1])
        return dp[m][n]

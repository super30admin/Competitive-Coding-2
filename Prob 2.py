# Problem 1 - 0/1 Knapsack (each item used at most once)
class Solution:
    def knapsack(self, maxweight: int, values: list[int], weight: list[int]) -> int:

        # Method 1 - Brute force (choose / dont choose each item)
        # TC - O(2^n): 2 choices per item, n levels deep
        # SC - O(n): recursion stack depth
        # def helper(i,capacity,total):
        #     #base
        #     if i>=len(weight):
        #         return total
        #
        #     #logic
        #     case0=helper(i+1,capacity,total) #dont choose
        #     case1=0
        #     if weight[i]<=capacity: #choose
        #         case1=helper(i+1,capacity-weight[i],total+values[i])
        #     return max(case1,case0)
        # return helper(0,maxweight,0)

        # Method 2 - 2D DP (take reads the row above: item can't be reused)
        # TC - O(n * W): (n+1) x (W+1) cells, O(1) each
        # SC - O(n * W): the table 
        dp=[[0 for _ in range(maxweight+1)] for _ in range(len(weight)+1)]

        for i in range(1,len(weight)+1):
            for j in range(maxweight+1):
                case0=dp[i-1][j]
                case1=0
                if weight[i-1]<=j:
                    case1=values[i-1]+dp[i-1][j-weight[i-1]]
                dp[i][j]=max(case0,case1)
        return dp[-1][-1]


# Problem 2 - Unbounded Knapsack (each item can be used unlimited times)
class Solution:
    def knapsack(self, maxweight: int, values: list[int], weight: list[int]) -> int:

        # Method 1 - Brute force (take stays on i, skip moves to i+1)
        # TC - O(2^(n+W): taking can repeat, so the recursion goes deeper than n, so +w everytime you choose a ele as you can keep choosing the same weight, w again
        # SC - O(n+W): recursion stack depth
        # def helper(i,capacity,total):
        #     #base
        #     if i>=len(weight):
        #         return total
        #
        #     #logic
        #     case0=helper(i+1,capacity,total)
        #     case1=0
        #     if weight[i]<=capacity:
        #         case1=helper(i,capacity-weight[i],total+values[i])
        #     return max(case1,case0)
        # return helper(0,maxweight,0)

        # Method 2 - 2D DP (take reads the same row: item can be reused)
        # TC - O(n * W): (n+1) x (W+1) cells, O(1) each
        # SC - O(n * W): the table 
        dp=[[0 for _ in range(maxweight+1)] for _ in range(len(weight)+1)]

        for i in range(1,len(weight)+1):
            for j in range(maxweight+1):
                case0=dp[i-1][j]
                case1=0
                if weight[i-1]<=j:
                    case1=values[i-1]+dp[i][j-weight[i-1]]
                dp[i][j]=max(case0,case1)
        return dp[-1][-1]

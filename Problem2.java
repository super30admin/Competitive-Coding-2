// Time Complexity : O(N*W) N as items and W as capacity
// Space Complexity : O(N*W)
// Did this code successfully run on Leetcode : No
// Any problem you faced while coding this :
// I had a few indexing mistakes and was comparing the item’s weight with the total capacity instead of the current capacity.

class knapsack {
    public int knapsack(int W, int val[], int wt[]) {
        // code here
        int m = wt.length;
        int[][] dp = new int[m+1][W+1];


        for(int i = 1; i <= m; i++){
            for(int j = 1; j <= W; j++){
                if(wt[i-1] > j){
                    dp[i][j] = dp[i-1][j];
                }
                else {
                    dp[i][j] = Math.max(dp[i-1][j], val[i-1] + dp[i-1][j - wt[i-1]]);
                }
            }
        }
        return dp[m][W];
    }
}

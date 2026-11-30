
# Input: W = 4, val[] = [1, 2, 3], wt[] = [4, 5, 1]
# Output : 3
# Explanation: Choose the last item, which weighs 1 unit and has a value of 3.
# TC: O(n*m)
# SC: O(n*m) where m is the capacity we have been given.

class Solution:
    def knapsack(self, W: int, val: list[int], wt: list[int]) -> int:
        cache = [[-1] * (W+1) for _ in range(len(val))]
        
        def helper(W, val, i, wt, cache):
            if i == len(val):
                return 0
                
            if cache[i][W] != -1:
                return cache[i][W]
                
            #Skip
            cache[i][W] = helper(W, val, i+1, wt, cache)
            
            #include    
            newCapacity = W - wt[i]
            if newCapacity >= 0:
                w = val[i] + helper(newCapacity, val, i+1, wt, cache)
                
                cache[i][W] = max(cache[i][W], w)
                
            return cache[i][W]
            
        return helper(W, val, 0, wt, cache)

W = 4
val = [1, 2, 3]
wt = [4, 5, 1]
sol = Solution()
print(sol.knapsack(W, val, wt))
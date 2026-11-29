#120. Triangle
# Time Complexity : O(n) where n is the total number of cells
# Space Complexity : O(len(arr))
# Did this code successfully run on Leetcode : Yes
# Any problem you faced while coding this : No
#Approach: 1. Create a sumArr with last row as the default value.
#          2. Update the index with same col index of the current element with min of its allowed neighbors and the current value.
#          3. By the end of this bottom up approach, index 0 of sumArr will hold the min path sum.
class Solution:
    def minimumTotal(self, triangle: list[list[int]]) -> int:
        ROWS = len(triangle)
        sumArr = triangle[-1][:]

        for i in range(ROWS - 2, -1, -1):
            for j in range(i + 1):
                sumArr[j] = triangle[i][j] + min(sumArr[j], sumArr[j+1])
        return sumArr[0]



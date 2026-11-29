#1. Two-Sum
# Time Complexity : O(n)
# Space Complexity : O(n)
# Did this code successfully run on Leetcode : Yes
# Any problem you faced while coding this : No
#Approach: 1. Initiate a hashmap that stores the value and index of the value.
#          2. Check for target - current_num in the seen hashmap, if its present that means we have found the combination.
#          3. Else, we return the dummy [-1,-1] array of indices.

class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        if not nums:
            return [-1,-1]
        seen = {}

        for i, num in enumerate(nums):
            diff = target - num
            if diff in seen:
                return [seen[diff], i]
            seen[num] = i
        return [-1,-1]
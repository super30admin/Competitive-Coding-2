
# Input : nums = [2,7,11,15], target = 9
# Output : [0,1]
# TC: O(n)
# SC: O(n)

class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        preMap = {}

        for i, n in enumerate(nums):
            diff = target - n
            if diff in preMap:
                return [preMap[diff], i]

            preMap[n] = i

        return

nums = [2, 7, 11, 15]
target = 9
sol = Solution()
print(sol.twoSum(nums, target))
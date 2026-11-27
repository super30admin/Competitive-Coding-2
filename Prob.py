class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        
        #Method 1 - Brute Force - 2 loops
        #TC - O(n^2), SC - O(1)
        # for i in range(len(nums)):
        #     for j in range(i + 1, len(nums)):
        #         if nums[i] + nums[j] == target:
        #             return [i, j]

        #Method 2 - Hashmap to remove nested iterations
        # TC - O(n), SC - O(1)
        # m = {}                         
        # for i, n in enumerate(nums):
        #     complement = target - n
        #     if complement in m:
        #         return [m[complement], i]
        #     m[n] = i
        
        #Method 3 - Sort with 2 pointer
        #TC -  O(n)+o(nlog n), SC - O(n)
        # arr=sorted((v,i) for i,v in enumerate(nums)) #nlogn
        # low=0
        # high=len(arr)-1
        # while low<high: #n
        #     sum=arr[low][0]+arr[high][0]

        #     if sum==target:
        #         return [arr[low][1],arr[high][1]]
        #     elif sum>target:
        #         high-=1
        #     else:
        #         low+=1

        #Method 4 - Sort with bin search
        #TC - nlogn+nlogn=> 2nlogn=> O(nlog n), SC - O(n)
        arr=sorted((v,i) for i,v in enumerate(nums)) #nlogn
        for i in range(len(arr)): #goes over each ele and does bin search => n * logn
            complement=target-arr[i][0]
            low=i+1
            high=len(arr)-1

            while low<=high: #logn
                mid=low+(high-low)//2
                if arr[mid][0]==complement:
                    return [arr[mid][1],arr[i][1]]            
                elif arr[mid][0]>complement:
                    high=mid-1
                else:
                    low=mid+1
                    


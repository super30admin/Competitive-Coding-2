// Time Complexity : O(N)
// Space Complexity : O(N)
// Did this code successfully run on Leetcode : Yes
// Any problem you faced while coding this : No

class twoSum {
    public int[] twoSum(int[] nums, int target) {
        HashMap<Integer, Integer> map = new HashMap<>();

        for(int i = 0; i < nums.length; i++){
            int value = target - nums[i];
            if(map.containsKey(value)){
                return new int[]{map.get(value), i};
            }
            map.put(nums[i], i);
        }
        return new int[]{};
    }
}
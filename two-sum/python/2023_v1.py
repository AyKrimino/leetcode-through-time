class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        for i in range(len(nums) - 1):
            r = target - nums[i]
            if nums[i+1:].count(r) != 0:
                return [i, nums[i+1:].index(r) + i + 1]
            

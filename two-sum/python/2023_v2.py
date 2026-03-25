class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        """
        [2,7,11,15], target = 9
        {2:7, 7:2, 11:-2, 15:-6}
        nums = [3,2,4], target = 6
        {3:(3, 0), 2:(4, 1), 4:(2, 2)}
        """
        
        hashmap = defaultdict(list)
        
        for idx, num in enumerate(nums):
            hashmap[num].append(idx)
        
        for idx, num in enumerate(nums):
            x = target - num
            
            if x == num and x in hashmap:
                if len(hashmap[x]) == 2:
                    return hashmap[x]
            elif x in hashmap:
                return [idx, hashmap[x][0]]
        

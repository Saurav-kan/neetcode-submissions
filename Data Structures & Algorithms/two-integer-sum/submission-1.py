class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hSet= {}

        for i in range(len(nums)):
            search = target-nums[i]
            if search in hSet:
                return [hSet[search], i]
            else:
                hSet[nums[i]] = i
        
        
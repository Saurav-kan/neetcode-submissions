class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hSet = {}
        for i in range (len(nums)):
            sNum = target - nums[i]
            if (sNum) in hSet:
                return [hSet[sNum], i]
            hSet[nums[i]] = i

        
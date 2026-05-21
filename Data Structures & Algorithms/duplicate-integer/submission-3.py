class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        hMap = set()
        for i in nums:
            if i not in hMap:
                hMap.add(i)
            else:
                return True
        return False
        
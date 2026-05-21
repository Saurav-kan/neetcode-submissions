class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        nList = set()

        for i in nums:
            if i in nList:
                return True
            else:
                nList.add(i)

        return False
        
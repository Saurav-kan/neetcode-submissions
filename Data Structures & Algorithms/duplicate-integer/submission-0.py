class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        pDict = {}
        for i in nums:
            if(i in pDict):
                return True
            
            pDict[i] = True
        return False
         
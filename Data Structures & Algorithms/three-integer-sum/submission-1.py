class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        target =0
        rList = []

        for i in range(len(nums)):
            target = -nums[i]
            hashmap = {}
            for j in range (len(nums)):
                if(i == j):
                    continue
                check = target - nums[j]
                if(check in hashmap):
                    list= [nums[i] , nums[j], check]
                    list  = sorted(list)
                    if(list not in rList):
                        rList.append(list)
                else:
                    hashmap[nums[j]] = 1
        
        return rList

        
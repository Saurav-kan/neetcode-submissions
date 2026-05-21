class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        pairs =[1 for i in nums]
        rPairs = [1 for i in nums]
        rList= [1 for i in nums]
        
        result=[]
        for i in range (len(nums)):
                pairs[i] =(pairs[i-1]* nums[i])
                rPairs[-(i+1)] =(rPairs[-(i)]* nums[-(i+1)])
        print(pairs)
        print(rPairs)

        for i in range(len(nums)):
            val1 = pairs[i-1] if i-1 != -1 else 1
            val2 = rPairs[i+1] if i+1< len(nums) else 1
        
            rList[i] = val1 * val2
        return rList

            




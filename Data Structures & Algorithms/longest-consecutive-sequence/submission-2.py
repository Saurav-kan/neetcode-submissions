class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nlist = set(nums)
        longest =0

        for i in nums:
            if(i-1 not in nlist):
                length =1
                while i + length in nlist:
                    length  +=1
                longest = max(longest,length)
        
        return longest

        
        
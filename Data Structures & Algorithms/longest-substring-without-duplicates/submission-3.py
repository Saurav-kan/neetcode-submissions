class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        
        sList = []
        sMax=0

        for right in range(len(s)):
            if s[right] not in sList:
                sList.append(s[right])
                right += 1
                sMax = max(sMax, len(sList))
            else: 
                while(s[right] in sList):
                    sList.pop(0)
                sList.append(s[right])
        return sMax

        
        

        
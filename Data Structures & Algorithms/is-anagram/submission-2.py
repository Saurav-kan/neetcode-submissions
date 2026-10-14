class Solution:
    def isAnagram(self, s: str, t: str) -> bool:

        sAlpha = [0] * 26
        tAlpha = [0] * 26

        for let in s:
            sAlpha[ord(let)-ord("a")] += 1

        for let in t:
            tAlpha[ord(let)-ord("a")] += 1

        return sAlpha == tAlpha
        
        
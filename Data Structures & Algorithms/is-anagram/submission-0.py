class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        hashM1 = {}
        hashM2 = {}
        for c in s:
            if c in hashM1:
                hashM1[c] = hashM1[c]+1
            else:
                hashM1[c] = 0
        for c in t:
            if c in hashM2:
                hashM2[c] = hashM2[c]+1
            else:
                hashM2[c] = 0
        
        return (hashM1 == hashM2)

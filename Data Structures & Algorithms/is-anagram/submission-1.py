class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        aMapS = [0]*26
        aMapT = [0]*26

        for i in s:
            aMapS[ord(i) - ord("a")] += 1

        for j in t:
            aMapT[ord(j) - ord("a")] += 1

        return aMapS == aMapT



        
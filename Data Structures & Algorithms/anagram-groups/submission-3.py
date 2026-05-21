class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

        wList = {}
        for i in strs:
            x= [0]*26
            for let in i:
                x[ord(let)-ord("a")] = x[ord(let)-ord("a")] + 1
            key = tuple(x)
            if( key in wList):
                wList[key].append(i)
            else:
                wList[key]= [i]

        return (list(wList.values()))


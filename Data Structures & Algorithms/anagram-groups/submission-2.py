class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        copy = strs

        hashed = dict()

        for word in copy:
            key = "".join(sorted(word))
            val = hashed.get(key)

            if( val == None):
                hashed[key] = [word]
            else:
                val.append(word)
        

        return list(hashed.values())
        
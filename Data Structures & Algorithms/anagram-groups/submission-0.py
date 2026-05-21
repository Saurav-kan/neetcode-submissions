class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        copy = strs
        retCheck =[]
        ret=[]

        #go through each value in strs
        while(len(copy) > 0):
            for strin in copy:
                curWord = []
                #Convert each str into a list of its letters
                for let in strin:
                    curWord.append(let)
                curWord.sort()

                try:
                    index = retCheck.index(curWord)
                except ValueError:
                    index= -1

                if(index == -1):
                    retCheck.append(curWord)
                    ret.append([strin])
                else:
                    ret[index].append(strin)
                copy.remove(strin)

        return ret
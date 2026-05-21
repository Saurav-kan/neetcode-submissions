class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:

        cSet = list(s1)
        
        for i in range(len(s2)):
            j=i
            curr_idx = i
            while(curr_idx < len(s2) and s2[curr_idx] in cSet):
                cSet.remove(s2[curr_idx])
                if(len(cSet)==0):
                    return True
                curr_idx +=1
                    
                
            if(len(cSet)==0):
                return True
            else:
                cSet =list(s1)
        return False



        
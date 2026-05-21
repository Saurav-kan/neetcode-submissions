class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:

        # assuming there cant be a list with pile of 0 bananans
        imax = max(piles)

        imin =1
        t =0
        while (imax >= imin):
            i = imin + ((imax-imin)//2)
            print(i)
            timeTaken=0
            for b in piles:
                timeTaken += (-(-b//i))
            
            if(timeTaken > h):
                imin = i +1
                # print(i)
            elif(timeTaken <= h):
                imax = i -1
                print(i)
                t =i


        return t
                






        
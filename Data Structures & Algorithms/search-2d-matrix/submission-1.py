class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:

        r=0;

        for r in range (len(matrix)):
            imax = len(matrix[r])-1
            imin= 0
            while(imin <= imax):
                index = imin + (imax-imin)//2

                if(matrix[r][index] > target):
                    imax = index -1
                elif(matrix[r][index] < target):
                    imin = index+1
                else:
                    return True
            
            if(matrix[r][index] > target):
                return False
            
        return False

        
class Solution:
    def maxArea(self, heights: List[int]) -> int:

        left =0
        right = len(heights)-1
        maxVal = 0
        # valList = [i+heights[i] for i in len(heights)]


        while left != right:
            
            cVal = min(heights[left],heights[right])*(right-left)
            maxVal = max(cVal, maxVal)

            if heights[left]>heights[right]:
                right -=1
            else:
                left +=1
        
        return maxVal



        
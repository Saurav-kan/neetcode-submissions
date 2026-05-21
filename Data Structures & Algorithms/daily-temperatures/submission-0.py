class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:

        stack= []
        dist = []
        res = [0 for x in temperatures]

        for index, temp in enumerate(temperatures):
            while len(stack) !=0 and stack[-1] < temp:
                stack.pop()
                ind = dist.pop()
                res[ind] =index - ind 
            
            stack.append(temp)
            dist.append(index)
            
        return res
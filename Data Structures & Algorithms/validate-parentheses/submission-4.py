class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        changeDict = {')' : '(', ']': '[', '}': '{'}

        for i in s:
            if( i in changeDict):
                if(stack and stack[-1] == changeDict[i]):
                    stack.pop()
                else:
                    print(stack)
                    return False
            else:
                stack.append(i)
        return (len(stack)== 0)

        
        
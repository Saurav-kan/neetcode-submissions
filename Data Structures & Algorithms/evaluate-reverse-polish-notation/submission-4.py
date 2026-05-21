class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        symbols = ['+', '-', '*' , '/']

        for s in tokens:
            if s not in symbols:
                stack.append(int(s))
            else:
                if s == '+':

                    res = stack.pop() + stack.pop()
                    stack.append(res)
                if s == '-':

                    v2, v1 = stack.pop(), stack.pop()
                    res = v1 - v2
                    stack.append(res)

                if s == '*':

                    res = stack.pop() * stack.pop()
                    stack.append(res)

                if s == '/':

                    v2, v1 = stack.pop(), stack.pop()
                    res = int(v1/v2)
                    stack.append(res)

        return stack.pop()

                    

                    
        
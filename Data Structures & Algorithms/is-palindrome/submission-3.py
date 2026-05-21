class Solution:
    def isPalindrome(self, s: str) -> bool:
        newStr = ""
        for c in s:
            if c.isalnum():
                newStr += c.lower()

        a = (int)(len(newStr)/2)
        


        for i in range (a):
            # if(a == 0):
            #     return True;
            if(newStr[i] != newStr[-(i+1)]):
                print(newStr[i]+ " "+ newStr[-(i+1)])
                return False;
        
        return True;
        
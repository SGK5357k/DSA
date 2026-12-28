class Solution:
    def isPalindrome(self, n: int) -> bool:
        s=0
        temp = n
        while n>0:
            st = n%10
            s = (s*10)+st
            n = n//10
        return True if temp==s else False

            
        
        
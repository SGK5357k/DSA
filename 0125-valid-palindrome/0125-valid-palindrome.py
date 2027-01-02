class Solution:
    def isPalindrome(self, s: str) -> bool:
        s=s.lower()
        revers = ""
        for i in s:
            if i.isalnum():
                revers+=i
        return revers == revers[::-1]
        
        
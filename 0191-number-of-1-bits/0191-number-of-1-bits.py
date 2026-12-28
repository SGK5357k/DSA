class Solution:
    def hammingWeight(self, n: int) -> int:
        num=bin(n)
        c=0
        for i in num:
            if i=='1':
                c+=1
        return c
        
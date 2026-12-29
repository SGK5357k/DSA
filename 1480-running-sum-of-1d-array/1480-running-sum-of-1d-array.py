class Solution:
    def runningSum(self, l: list[int]) -> list[int]:
        if len(l) == 0:
            return []
        sm = l[0]
        for i in range(1,len(l)):
            sm+=l[i]
            l[i]=sm
        return l
        
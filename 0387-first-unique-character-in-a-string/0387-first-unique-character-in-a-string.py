class Solution:
    def firstUniqChar(self, s: str) -> int:
        d={}
        for i in s:
            d[i]=d.get(i,0)+1
        c=0
        for k,v in d.items():
            if v==1:
                c=k
                break
        return -1 if c== 0 else s.find(c)
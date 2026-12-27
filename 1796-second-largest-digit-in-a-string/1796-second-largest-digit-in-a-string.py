class Solution:
    def secondHighest(self, s: str) -> int:
        l = []
        for i in s:
            if i.isdigit():
                l.append(int(i))
        lar = float("-inf")
        slar = float("-inf")
        for i in l:
            if i> lar and i>slar:
                slar= lar
                lar = i
            elif i>slar and i!= lar:
                slar = i
        if slar==float("-inf"):
            return -1
        else:
            return slar
            
        
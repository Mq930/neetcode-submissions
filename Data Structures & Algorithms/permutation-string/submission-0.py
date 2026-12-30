class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        h={}
        res=[]
        for i in s2:
            h[i]=1+h.get(i,0)

        for j in s1:
            if h[j]!=1:
                return False
        return True


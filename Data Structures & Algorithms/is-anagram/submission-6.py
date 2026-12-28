class Solution:
    def isAnagram(self, s: str, t: str) -> bool:

        if len(s)!=len(t):
            return False
        hs={}
        for i in s:
            hs[i]=1+hs.get(i,0)
        
        ht={}
        for i in t:
            ht[i]=1+ht.get(i,0)

        if hs==ht:
            return True

        else:
            return False      
        
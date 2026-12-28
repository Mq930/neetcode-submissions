class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        h={}
        c=[[] for i in range(len(nums)+1)]
        for i in nums:
            h[i]=1+h.get(i,0)

        
        for q,v in h.items():
            c[v].append(q)

        res=[]

        for i in range(len(c)-1,-1,-1):

            for j in c[i]:
                res.append(j)

                if len(res)==k:
                    return res
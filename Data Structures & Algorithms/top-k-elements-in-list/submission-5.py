class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count={}
        l={i:[] for i in range(len(nums)+1)}
        for i in nums:
            count[i]=1+count.get(i,0)

        for u,v in count.items():
            l[v].append(u)

        res=[]
        for v in range(len(list(l.values()))-1,0,-1):
            for j in l[v]:
                res.append(j)
                if len(res)==k:
                    return(res)

        
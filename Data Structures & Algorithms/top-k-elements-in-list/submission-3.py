class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        h={}
        a={i:[] for i in range(len(nums)+1)}
        for i in range(len(nums)):
            h[nums[i]]=1+h.get(nums[i],0)
        for key,val in h.items():
            a[val].append(key)

        res=[]
        c=0
        for i in range(len(nums),0,-1):
            if c>=k:
                break
            if a[i]!=[]:
                if len(a[i])>1:
                    for q in a[i]:
                        if c>=k:
                            break
                        c+=1
                        res.append(q)
                else:
                    if c>=k:
                        break
                    c+=1
                    res.append(a[i][0])
        return res




            
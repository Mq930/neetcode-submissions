class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        res=[]
        nums.sort()
        for a,i in enumerate(nums):
            if a>0 and i==nums[a-1]:
                continue
            l=a+1
            r=len(nums)-1
            while l<r:
                summ=i+nums[l]+nums[r]
                if summ>0:
                    r-=1
                elif summ<0:
                    l+=1
                else:
                    res.append([i,nums[l],nums[r]])
                    l+=1
                    while nums[l]==nums[l-1] and l<r:
                        l+=1
        return res


        
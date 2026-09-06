class Solution:
    def firstMissingPositive(self, nums: List[int]) -> int:
        mn=min(nums)
        if mn<0 or mn==0:
            if 1 not in nums:
                return 1
            if 1 in nums:
                j=1
                while j in nums:
                    j+=1
                return j

        if mn>0:
            j=1
            while j in nums:
                j+=1
            return j
        
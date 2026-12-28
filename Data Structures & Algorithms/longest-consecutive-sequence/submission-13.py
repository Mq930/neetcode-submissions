class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums=set(nums)
        longest=0
        for i in nums:
            chain=0
            if i-1 not in nums:
                j=i
                chain=0
                while j in nums:
                    chain+=1
                    j+=1
                longest=max(chain,longest)

        return longest
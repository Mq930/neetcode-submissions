class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        longest=0
        for i in nums:
            if i-1 not in nums:
                chain=1
                j=i
                while (j+1) in nums:
                    chain+=1
                    j+=1
                if chain>longest:
                    longest=chain
            else:
                continue
        return longest


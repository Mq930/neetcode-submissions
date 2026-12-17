class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        longest = 0
        numSet = set(nums)

        for n in numSet:
            if n-1 not in numSet:
                count = 1
                j = n

                while j+1 in numSet:
                    count += 1
                    j += 1

                longest = max(count, longest)

        return longest
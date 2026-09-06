class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        has = {}

        for n, i in enumerate(nums):
            j = target - i

            if j in has:
                return [has[j], n]

            has[i] = n
class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        seen={}

        for i in range(len(numbers)):
            j=target-numbers[i]
            if j in seen:
                return [seen[j]+1,i+1]
            else:
                seen[numbers[i]]=i

        
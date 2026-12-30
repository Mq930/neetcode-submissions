class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        h=set()
        longest=0

        l=0

        for r in range(len(s)):

            if s[r] not in h:
                h.add(s[r])

                longest=max(longest,len(h))

            elif s[r] in h:
                while s[r] in h and l<r:
                    h.remove(s[l])
                    l+=1
                h.add(s[r])
        
        return longest



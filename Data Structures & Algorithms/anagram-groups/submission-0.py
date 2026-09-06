class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        l = []
        h = {}

        for i, stg in enumerate(strs):
            key = "".join(sorted(stg))   # sort once

            if key in h:
                h[key].append(i)
            else:
                h[key] = [i]

        for j in h.values():
            b = []
            for x in j:
                b.append(strs[x])
            l.append(b)

        return l

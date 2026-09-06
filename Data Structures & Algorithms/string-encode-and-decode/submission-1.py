class Solution:

    def encode(self, strs: List[str]) -> str:
        s=""
        for i in strs:
            s+="-2"+i[::-1]
        return s
    def decode(self, s: str) -> List[str]:
        st=s.split("-2")
        strs=[]
        for i in st[1:]:
            strs.append(i[::-1])
        return strs



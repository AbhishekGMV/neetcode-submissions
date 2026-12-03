class Solution:

    def encode(self, strs: List[str]) -> str:
        res = ""
        for s in strs:
            res += str(len(s)) + "#" + s
        return res

    def decode(self, s: str) -> List[str]:
        i = 0
        res = []
        while i < len(s):
            l = ""
            while i < len(s) and s[i] != "#":
                l += s[i]
                i += 1
            l = int(l)
            res.append(s[i+1:i+l+1])
            i = i+l+1
        return res

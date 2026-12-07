class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if not t:
            return ""
        
        l = 0
        longest = 0
        tmap = Counter(t)
        res = [-1,-1]
        resLen = float("inf")
        window = Counter()
        need = len(tmap)
        have = 0

        for r in range(len(s)):
            c = s[r]
            window[c] += 1
            if c in tmap and tmap[c] == window[c]:
                have += 1
            while have == need:
                if r-l+1 < resLen:
                    res = [l, r]
                    resLen = r-l+1
                window[s[l]] -= 1
                if s[l] in tmap and window[s[l]] < tmap[s[l]]:
                    have -= 1
                l += 1
        l, r = res
        return s[l: r+1] if resLen != float("inf") else ""
            
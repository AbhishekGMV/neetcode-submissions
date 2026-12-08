class Solution:
    def minWindow(self, s: str, t: str) -> str:
        tmap = Counter(t)
        window = Counter()
        length = float("inf")
        res = [-1, -1]

        # for c in t:
        #     tmap[c] = tmap.get(c, 0) + 1
        
        need = len(tmap)
        have = 0
        l = 0

        for r in range(len(s)):
            c = s[r]
            window[c] += 1
            if c in tmap and window[c] == tmap[c]:
                have += 1
            
            while need == have:
                if (r-l+1) < length:
                    length = r-l+1
                    res = [l, r]
                window[s[l]] -= 1
                if s[l] in tmap and window[s[l]] < tmap[s[l]]:
                    have -= 1
                l += 1

        l, r = res 
        return s[l:r+1] if length != float("inf")  else ""



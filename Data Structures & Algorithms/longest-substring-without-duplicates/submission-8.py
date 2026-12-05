class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        seen = set()
        curr = longest = 0
        l = 0

        for r in range(len(s)):
            while s[r] in seen:
                seen.remove(s[l])
                l += 1
                longest = max(r-l+1, longest)
                continue
            longest = max(r-l+1, longest)
            seen.add(s[r])

        return longest

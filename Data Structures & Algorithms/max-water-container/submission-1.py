class Solution:
    def maxArea(self, heights: List[int]) -> int:
        l = 0
        r = len(heights) - 1
        res = 0

        while l < r:
            if heights[l] < heights[r]:
                w = heights[l] * (r-l)
                l += 1
            else:
                w = heights[r] * (r-l)
                r -= 1
            res = max(w, res)
        return res

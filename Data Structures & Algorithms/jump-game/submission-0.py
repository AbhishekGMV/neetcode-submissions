class Solution:
    def canJump(self, nums: List[int]) -> bool:
        n = len(nums)

        def dfs(i, curr):
            if curr >= n-1:
                return True

            if i > curr:
                return False
            
            return dfs(i+1, max(curr, i + nums[i]))

        return dfs(0, 0)
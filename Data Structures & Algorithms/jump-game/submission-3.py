class Solution:
    def canJump(self, nums: List[int]) -> bool:
        n = len(nums)
        dp = [False]*n

        def dfs(i, curr):
            if curr >= n-1:
                return True

            if i > curr:
                return False
            
            if dp[i]:
                return dp[i]
                
            dp[i] = dfs(i+1, max(curr, i + nums[i]))
            return dp[i]
        return dfs(0, 0)
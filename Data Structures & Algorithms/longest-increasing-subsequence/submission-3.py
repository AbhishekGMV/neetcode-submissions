class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        n = len(nums)
        def dfs(i, j):
            if i == n:
                return 0
            if memo[i][j+1] != -1:
                return memo[i][j+1]
                
            res = dfs(i+1, j)
            
            if j == -1 or nums[i] > nums[j]:
                res = max(res, 1 + dfs(i+1, i))
            memo[i][j+1] = res
            return res
        memo = [[-1 for _ in range(n+1)] for _ in range(n)]
        return dfs(0, -1)
class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        n = len(nums)
        def dfs(i, j):
            if i == n:
                return 0
            if memo[i][j] != "":
                return memo[i][j]
                
            res = dfs(i+1, j)
            
            if j == -1 or nums[i] > nums[j]:
                res = max(res, 1 + dfs(i+1, i))
            memo[i][j] = res
            return res
        memo = [["" for _ in range(n+1)] for _ in range(n+1)]
        return dfs(0, -1)
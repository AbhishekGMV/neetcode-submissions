class Solution:
    def numDecodings(self, s: str) -> int:
        ways = 0
        n = len(s)
        dp = [-1]*n
        def dfs(i):
            if i == len(s):
                return 1
            if dp[i] != -1:
                return dp[i]
            if s[i] == "0":
                return 0
            dp[i] = dfs(i+1)
            if i < n-1:
                if s[i] == "1" or (s[i] == "2" and s[i+1] in "0123456"):
                    dp[i] += dfs(i+2)
            return dp[i]
            
        return dfs(0)
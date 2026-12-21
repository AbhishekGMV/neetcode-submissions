class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        atl = set()
        pac = set()
        res = []
        m = len(heights)
        n = len(heights[0])

        def dfs(r, c, seen, prev):
            if r < 0 or c < 0 or r >= m or c >= n or (r, c) in seen or heights[r][c] < prev:
                return
            
            seen.add((r, c))
            dfs(r-1, c, seen, heights[r][c])
            dfs(r+1, c, seen, heights[r][c])
            dfs(r, c-1, seen, heights[r][c])
            dfs(r, c+1, seen, heights[r][c])

        for c in range(n):
            dfs(0, c, pac, heights[0][c])
            dfs(m-1, c, atl, heights[m-1][c])
        
        for r in range(m):
            dfs(r, 0, pac, heights[r][0])
            dfs(r, n-1, atl, heights[r][n-1])
        
        for r in range(m):
            for c in range(n):
                if (r,c) in pac and (r,c) in atl:
                    res.append([r,c])
        return res
class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        m = len(grid)
        n = len(grid[0])
        visited = set()
        count = 0
        dirs = [(-1,0), (1,0), (0, -1), (0,1)]

        def dfs(r, c):
            if r < 0 or r >= m or c < 0 or c >= n or (r,c) in visited or grid[r][c] == "0":
                return 
            visited.add((r,c))
            dfs(r+1, c)
            dfs(r-1, c)
            dfs(r, c+1)
            dfs(r, c-1)

        def bfs(r,c):
            q = deque()
            q.append((r,c))
            visited.add((r,c))

            while q:
                row, col = q.popleft()
                for dr, dc in dirs:
                    nr, nc = dr + row, dc + col
                    if nr < 0 or nc < 0 or nr >= m or nc >= n or (nr,nc) in visited or grid[nr][nc] == "0":
                        continue
                    q.append((nr, nc))
                    visited.add((nr, nc))

        for i in range(m):
            for j in range(n):
                if grid[i][j] == "1" and (i,j) not in visited:
                    bfs(i,j)
                    count += 1
        return count

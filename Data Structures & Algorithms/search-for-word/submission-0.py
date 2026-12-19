class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        m = len(board)
        n = len(board[0])
        path = set()

        def dfs(r, c, k):
            if r < 0 or c < 0 or r >= m or c >= n or (r,c) in path or board[r][c] != word[k]:
                return False
            if k == len(word) - 1:
                return True
            path.add((r,c))
            res = (dfs(r+1, c, k+1) or 
                    dfs(r-1, c, k+1) or 
                    dfs(r, c-1, k+1) or
                    dfs(r, c+1, k+1))
            path.remove((r,c))
            return res

        for i in range(m):
            for j in range(n):
                if dfs(i, j, 0):
                    return True
        return False
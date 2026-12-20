class TrieNode:
    def __init__(self):
        self.children = {}
        self.isWord = False
    
    def addWord(self, word):
        cur = self
        for c in word:
            if c not in cur.children:
                cur.children[c] = TrieNode()
            cur = cur.children[c]
        cur.isWord = True

class Solution:
    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:

        root = TrieNode()
        for word in words:
            root.addWord(word)

        m = len(board)
        n = len(board[0])
        seen = set()
        res = set()

        def dfs(r, c, node, curr):
            if (r < 0 or c < 0 or r >= m or 
            c >= n or (r,c) in seen or 
            board[r][c] not in node.children):
                return

            seen.add((r,c))
            node = node.children[board[r][c]]
            curr += board[r][c]
            if node.isWord:
                res.add(curr)

            dfs(r-1, c, node, curr)
            dfs(r+1, c, node, curr)
            dfs(r, c-1, node, curr)
            dfs(r, c+1, node, curr)
            seen.remove((r,c))

        for i in range(m):
            for j in range(n):
                dfs(i, j, root, "")
        return list(res)

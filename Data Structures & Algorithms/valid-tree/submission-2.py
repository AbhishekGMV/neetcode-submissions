class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        visited = set()
        adj = {i:[] for i in range(n)}

        for u,v in edges:
            adj[u].append(v)
            adj[v].append(u)
        
        def dfs(node, parent):
            if node in visited:
                return False
            visited.add(node)
            for nb in adj[node]:
                if nb == parent:
                    continue
                if not dfs(nb, node):
                    return False
            return True

        return dfs(0, -1) and len(visited) == n

                

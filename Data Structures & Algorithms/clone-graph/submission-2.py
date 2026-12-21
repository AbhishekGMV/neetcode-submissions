"""
# Definition for a Node.
class Node:
    def __init__(self, val: int = 0, neighbors: Optional[List['Node']] = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        clone = {}

        def dfs(node):
            if node.val in clone:
                return clone[node.val]

            copy = Node(node.val)
            clone[node.val] = copy
            for nb in node.neighbors:
                copy.neighbors.append(dfs(nb))
            return copy
        if not node:
            return  
        return dfs(node)
            

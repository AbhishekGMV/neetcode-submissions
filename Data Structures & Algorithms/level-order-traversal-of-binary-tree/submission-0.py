# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        q = [[root]]
        res = []
        level = []
        row = []

        while q:
            nodes = q.pop()
            for node in nodes:
                if not node:
                    continue
                level.append(node.val)
                if node.left:
                    row.append(node.left)
                if node.right:
                    row.append(node.right)
                
            if level:
                res.append(level)
            if row:
                q.append(row)
            level = []
            row = []
        return res




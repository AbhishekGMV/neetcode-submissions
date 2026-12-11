# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        def dfs(node, curr):
            if not node:
                return curr
            left = 1 + dfs(node.left, curr)
            right = 1 + dfs(node.right, curr)
            return max(left, right)
        return dfs(root, 0)
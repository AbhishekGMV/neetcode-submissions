# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        imap = {}
        for i in range(len(inorder)):
            imap[inorder[i]] = i

        def dfs(l, r):
            if l > r:
                return
            nonlocal preIdx
            root = TreeNode(preorder[preIdx])
            idx = imap[preorder[preIdx]]
            preIdx += 1
            root.left = dfs(l, idx-1)
            root.right = dfs(idx+1, r)
            return root
        preIdx = 0
        return dfs(0, len(inorder)-1)
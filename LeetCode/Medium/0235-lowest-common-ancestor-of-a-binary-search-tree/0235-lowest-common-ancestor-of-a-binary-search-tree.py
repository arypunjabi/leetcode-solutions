# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, x):
#         self.val = x
#         self.left = None
#         self.right = None

class Solution:
    def lowestCommonAncestor(self, root: 'TreeNode', p: 'TreeNode', q: 'TreeNode') -> 'TreeNode':
        less = min(p.val, q.val)
        more = max(p.val, q.val)
        def dfs(node):
            if less <= node.val <= more:
                return node
            elif node.val < less:
                return dfs(node.right)
            else:
                return dfs(node.left)
        
        return dfs(root)

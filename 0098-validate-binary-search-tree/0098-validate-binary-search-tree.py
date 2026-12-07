# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        def dfs(node, ceil, floor):
            if not node:
                return True
            elif node.val >= ceil or node.val <= floor:
                return False
            else:
                return (dfs(node.left, node.val, floor)) and (dfs(node.right, ceil, node.val))
        
        return dfs(root, math.inf, math.inf * -1)
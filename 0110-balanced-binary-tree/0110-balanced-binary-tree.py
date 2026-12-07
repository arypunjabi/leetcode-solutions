# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isBalanced(self, root: TreeNode | None) -> bool:

        def dfs(node):
            if not node:
                return [1, True]
            else:
                leftNode = dfs(node.left)
                rightNode = dfs(node.right)
                ans = (-1 <= (leftNode[0]-rightNode[0]) <= 1) and leftNode[1] and rightNode[1]
                return [1 + max(leftNode[0], rightNode[0]), ans]
            
        return dfs(root)[1]

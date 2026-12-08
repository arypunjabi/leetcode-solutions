# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        self.runningHeight = 0
        def height(node):
            if not node:
                return 0
            leftTree = height(node.left)
            rightTree = height(node.right)

            self.runningHeight = max(self.runningHeight, leftTree + rightTree)

            return 1 + max(leftTree, rightTree)

        height(root)
        return self.runningHeight
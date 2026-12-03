# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isSameTree(self, p: TreeNode | None, q: TreeNode | None) -> bool:
        
        def dfsCompare(node1, node2):
            if not node1 and not node2:
                return True
            elif not node1 and node2:
                return False
            elif node1 and not node2:
                return False
            elif not(node1.val == node2.val):
                return False
            else:
                res = dfsCompare(node1.left, node2.left) and dfsCompare(node1.right, node2.right)
                return res
        
        return dfsCompare(p, q)
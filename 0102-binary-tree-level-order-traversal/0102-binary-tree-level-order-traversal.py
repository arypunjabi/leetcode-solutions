# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        res = []
        if not root:
            return res
        levelQueue = deque()
        levelQueue.append(root)

        while levelQueue:

            size = len(levelQueue)
            if size > 0:
                res.append([])
            for i in range(size):
                temp = levelQueue.popleft()
                res[-1].append(temp.val)
                if temp.left:
                    levelQueue.append(temp.left)
                if temp.right:
                    levelQueue.append(temp.right)
            
        return res

        
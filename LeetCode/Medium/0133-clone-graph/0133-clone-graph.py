"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

from typing import Optional
class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        if not node:
            return None
        visit = set()
        pendingNodes = deque()
        pendingNodes.append(node)
        nodes = {}

        while pendingNodes:
            temp = pendingNodes.popleft()
            if temp in visit:
                continue
            visit.add(temp)

            if temp.val not in nodes:
                nodes[temp.val] = Node()
                nodes[temp.val].val = temp.val

            for neighbor in temp.neighbors:
                pendingNodes.append(neighbor)
                if neighbor.val in nodes:
                    nodes[temp.val].neighbors.append(nodes[neighbor.val])
                else:
                    nodes[neighbor.val] = Node()
                    nodes[neighbor.val].val = neighbor.val

                    nodes[temp.val].neighbors.append(nodes[neighbor.val])
        return nodes[node.val]



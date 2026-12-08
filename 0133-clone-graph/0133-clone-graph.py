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
        map = {}
        queue = deque()
        visit = set()

        if not node:
            return None
        
        queue.append(node)

        while queue:
            temp = queue.popleft()
            if temp not in visit:
                if temp not in map:
                    map[temp] = Node(val = temp.val)
                visit.add(temp)
                
                for neighbor in temp.neighbors:
                    if neighbor in map:
                        map[temp].neighbors.append(map[neighbor])
                    else:
                        map[neighbor] = Node(val = neighbor.val)
                        map[temp].neighbors.append(map[neighbor])
                    
                    if neighbor not in visit:
                        queue.append(neighbor)

        return map[node]
        

        

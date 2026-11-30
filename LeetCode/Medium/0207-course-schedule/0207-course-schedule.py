class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        adj = {}

        for i in range(numCourses):
            adj[i] = []
        for a, b in prerequisites:
            adj[b].append(a)

        def dfs(course):
            if course in visit:
                return False
            visit.add(course)

            for neighbor in adj[course]:
                if neighbor not in mst:
                    if not dfs(neighbor):
                        return False
            visit.remove(course)
            mst.add(course)
            return True
        
        visit = set()
        mst = set()
        for course in adj.keys():
            if not dfs(course):
                return False
        return True
        



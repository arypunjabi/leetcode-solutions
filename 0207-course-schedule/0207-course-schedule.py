class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        adj = {}
        def exploreCourse(course):
            if course in visitSmall:
                return False
            if course in visitBig:
                return True
            visitSmall.add(course)
            visitBig.add(course)
            res = True
            for post in adj.get(course, []):
                res = res and exploreCourse(post)
            visitSmall.remove(course)
            return res


        for relationship in prerequisites:
            pre = relationship[1]
            post = relationship[0]

            if pre in adj:
                adj[pre].append(post)
            else:
                adj[pre] = [post]
        
        visitSmall = set()
        visitBig = set()

        for course in adj.keys():
            if course not in visitBig:
                visitSmall = set()
                if not exploreCourse(course):
                    return False
        
        return True
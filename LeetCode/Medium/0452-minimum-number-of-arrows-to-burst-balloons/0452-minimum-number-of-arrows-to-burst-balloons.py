class Solution:
    def findMinArrowShots(self, points: list[list[int]]) -> int:
        points.sort(key = lambda x: x[0])
        merged = False

        newPoints = []
        newPoints.append(points[0])

        for i in range(1, len(points)):
            if points[i][0] <= newPoints[-1][1]:
                newPoints[-1] = [points[i][0], min(newPoints[-1][1], points[i][1])]
            else:
                newPoints.append(points[i])
        return len(newPoints)
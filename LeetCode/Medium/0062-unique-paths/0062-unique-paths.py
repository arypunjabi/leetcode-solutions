class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        numPaths = [[0 for _ in range(n)] for _ in range(m)]

        for i in range(m):
            numPaths[i][0] = 1
        for i in range(n):
            numPaths[0][i] = 1

        for r in range(1, len(numPaths)):
            for c in range(1, len(numPaths[0])):
                numPaths[r][c] = numPaths[r-1][c] + numPaths[r][c-1]
        
        return numPaths[m-1][n-1]
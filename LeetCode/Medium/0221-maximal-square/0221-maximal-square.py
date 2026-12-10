class Solution:
    def maximalSquare(self, matrix: list[list[str]]) -> int:
        r = len(matrix)
        c = len(matrix[0])
        largestSquare = 0

        dp = [[-1 for _ in range(c)] for _ in range(r)]

        for r in range(len(matrix)):
            for c in range(len(matrix[0])):
                if r == 0 or c == 0:
                    dp[r][c] = int(matrix[r][c])
                elif matrix[r][c] == "0":
                    dp[r][c] = 0
                else:
                    dp[r][c] = min(dp[r - 1][c], dp[r][c - 1], dp[r - 1][c - 1]) + 1
                largestSquare = max(largestSquare, dp[r][c])
        
        return largestSquare ** 2

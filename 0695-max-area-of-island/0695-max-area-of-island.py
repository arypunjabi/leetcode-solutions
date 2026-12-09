class Solution:
    def maxAreaOfIsland(self, grid: list[list[int]]) -> int:
        islandSizes = {}
        self.maxSize = 0

        def exploreIsland(startIndex, r, c):
            grid[r][c] = 0
            islandSizes[startIndex] = islandSizes.get(startIndex, 0) + 1
            self.maxSize = max(self.maxSize, islandSizes[startIndex])

            if r + 1 < len(grid) and grid[r+1][c] == 1:
                exploreIsland(startIndex, r + 1, c)
            if c + 1 < len(grid[0]) and grid[r][c + 1] == 1:
                exploreIsland(startIndex, r, c + 1)
            if r - 1 >= 0 and grid[r - 1][c] == 1:
                exploreIsland(startIndex, r - 1, c)
            if c - 1 >= 0 and grid[r][c - 1] == 1:
                exploreIsland(startIndex, r, c - 1)

        for r in range(len(grid)):
            for c in range(len(grid[0])):
                if grid[r][c] == 1:
                    exploreIsland((r, c), r, c)
        

        return self.maxSize
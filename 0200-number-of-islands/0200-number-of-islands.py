class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        numIslands = 0

        def explore(r, c):
            grid[r][c] = "0"

            if r + 1 < len(grid) and grid[r+1][c] == "1":
                explore(r+1, c)
            if r - 1 >= 0 and grid[r-1][c] == "1":
                explore(r-1, c)
            if c + 1 < len(grid[0]) and grid[r][c+1] == "1":
                explore(r, c+1)
            if c - 1 >= 0 and grid[r][c-1] == "1":
                explore(r, c-1)

        for r in range(len(grid)):
            for c in range(len(grid[0])):
                if grid[r][c] == "1":
                    numIslands += 1
                    explore(r, c)
        
        return numIslands
    
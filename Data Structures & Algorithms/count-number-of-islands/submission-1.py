class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        count = 0
        rows , columns = len(grid), len(grid[0])

        def dfs(r, c):
            if r < 0 or c < 0 or r >= rows or c >= columns:
                return 
            if grid[r][c] != "1":
                return 
            if grid[r][c] == "1":
                grid[r][c] = "#"
            dfs(r - 1, c)
            dfs(r + 1, c)
            dfs(r, c - 1)
            dfs(r, c + 1) 

        for row in range(rows):
            for column in range(columns):
                if grid[row][column] == "1":
                    count += 1
                    dfs(row,column)

        return count 


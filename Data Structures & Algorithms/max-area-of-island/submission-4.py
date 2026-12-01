class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        n, m = len(grid), len(grid[0])
        directions = [(0,1),(0,-1),(1,0),(-1,0)]
        visited = set()

        def dfs(i,j):
            if i<0 or j<0 or i>=n or j>=m or (i,j) in visited or grid[i][j] == 0:
                return 0
            
            visited.add((i, j))
            currArea=1
            for dr, dc in directions:
                currArea += dfs(dr+i, dc+j)
            return currArea
        
        res = 0
        for i in range(n):
            for j in range(m):
                if grid[i][j] == 1 and (i,j) not in visited:
                    res = max(res, dfs(i, j))
        return res

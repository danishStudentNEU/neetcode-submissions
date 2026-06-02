class Solution:
    def uniquePathsWithObstacles(self, obstacleGrid: List[List[int]]) -> int:
        rows,cols = len(obstacleGrid),len(obstacleGrid[0])
        def memiosation(r,c,rows,cols,cache):
            if r == rows or c == cols or obstacleGrid[r][c] == 1:
                return 0
            if r == rows-1 and c == cols-1 and obstacleGrid [r][c] == 0:
                return 1
            if cache [r][c] > -1 :
                return cache[r][c]
            cache[r][c] = memiosation(r+1,c,rows,cols,cache) + memiosation(r,c+1,rows,cols,cache)
            return cache[r][c]
        return memiosation(0,0,rows,cols,[[-1]*cols for i in range(rows)])
  
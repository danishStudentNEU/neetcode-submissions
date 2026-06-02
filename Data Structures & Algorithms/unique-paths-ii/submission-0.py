class Solution:
    def uniquePathsWithObstacles(self, obstacleGrid: List[List[int]]) -> int:
        rows, cols = len(obstacleGrid), len(obstacleGrid[0])
        visit = set()
        visit.add((0,0))
        def memoisation(r,c,rows,cols,cache):
            if r == rows or c== cols or obstacleGrid[r][c] == 1 or min(r,c)<0:
                return 0
            if r == rows-1 and c == cols-1 and obstacleGrid[r][c] == 0:
                return 1
            if cache[r][c] > 0 :
                return cache[r][c]
            visit.add((r,c))
            cache[r][c]= memoisation(r+1,c,rows,cols,cache) + memoisation(r,c+1,rows,cols,cache)
            visit.remove((r,c))
            return cache[r][c]
        return memoisation(0,0,rows,cols,[[0]* cols for i in range(rows+1)])
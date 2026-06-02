class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        ROWS,COLS = len(grid),len(grid[0])
        queue = deque()
        visit = set()
        min,fresh = 0,0

        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == 2:
                    queue.append((r,c))
                if grid[r][c] == 1:
                    fresh+=1
        
        while queue and fresh > 0:
            for i in range(len(queue)):
                r,c = queue.popleft()
                neighbors = [[0,1],[0,-1],[1,0],[-1,0]]
                for dr,dc in neighbors:
                    if r+dr < 0 or c+dc < 0 or r+dr== ROWS or c+dc == COLS or (r,c) in visit or grid[r+dr][c+dc] != 1:
                        continue
                    grid[r+dr][c+dc] = 2
                    queue.append((r+dr,c+dc))
                    fresh-=1
            min+=1
        return min if fresh == 0 else -1

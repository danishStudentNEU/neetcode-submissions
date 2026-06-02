class Solution:
    def floodFill(self, image: List[List[int]], sr: int, sc: int, color: int) -> List[List[int]]:
        org = image[sr][sc]
        if image[sr][sc] == color:
            return image
        
        def dfs(image,r,c,org):
            ROWS,COLS = len(image),len(image[0])
            if r < 0 or c < 0 or  r==ROWS or c==COLS or image[r][c] != org:
                return
            image[r][c] = color

            dfs(image,r+1,c,org)
            dfs(image,r-1,c,org)
            dfs(image,r,c+1,org)
            dfs(image,r,c-1,org)

            return image
        return dfs(image,sr,sc,org)
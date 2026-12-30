class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        atlantic = set()
        pacific = set()

        def dfs(r, c, visiting):
            if r < 0 or r >= len(heights) or c < 0 or c >= len(heights[0]):
                return
            if (r, c) in visiting:
                return
            visiting.add((r,c))
            if r+1 < len(heights) and heights[r+1][c] >= heights[r][c]:
                dfs(r+1, c, visiting)
            if r-1 >= 0 and heights[r-1][c] >= heights[r][c]:
                dfs(r-1, c, visiting)
            if c+1 < len(heights[0]) and heights[r][c+1] >= heights[r][c]:
                dfs(r, c+1, visiting)
            if c-1 >= 0 and heights[r][c-1] >= heights[r][c]:
                dfs(r, c-1, visiting)
        
        for r in range(len(heights)):
            dfs(r, 0, pacific)
        
        for c in range(len(heights[0])):
            dfs(0, c, pacific)
        
        for r in range(len(heights)):
            dfs(r, len(heights[0])-1, atlantic)
        
        for c in range(len(heights[0])):
            dfs(len(heights)-1, c, atlantic)
        

        res = []
        for r in range(len(heights)):
            for c in range(len(heights[0])):
                if (r,c) in atlantic and (r,c) in pacific:
                    res.append([r,c])
        return res
            

        
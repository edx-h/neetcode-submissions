class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        self.visited = set()
        self.grid = grid
        self.numRows = len(grid)
        self.numCols = len(grid[0])
        numIslands = 0

        for r in range(self.numRows):
            for c in range(self.numCols):
                if grid[r][c] == "1" and (r, c) not in self.visited:
                    self.visited.add((r, c))
                    numIslands += 1
                    dq = deque([(r, c)])
                    self.bfs(dq)
        return numIslands

    def bfs(self, dq):
        while len(dq) > 0:
            r, c = dq.popleft()
            masks = [(-1, 0), (1, 0), (0, 1), (0, -1)]
            for (mask_r, mask_c) in masks:
                visitingR = r + mask_r
                visitingC = c + mask_c

                # should be within the boundary
                if 0 <= visitingR < self.numRows and 0 <= visitingC < self.numCols:
                    if self.grid[visitingR][visitingC] == "1" and (visitingR, visitingC) not in self.visited:
                        self.visited.add((visitingR, visitingC))
                        dq.append((visitingR, visitingC))
        return
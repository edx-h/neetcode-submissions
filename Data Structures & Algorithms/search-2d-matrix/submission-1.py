class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        # 2D binary search, key: convert 1D index to 2D index
        self.matrix = matrix
        self.target = target
        self.numRow = len(matrix)
        self.numCol = len(matrix[0])
        self.numElements = self.numRow * self.numCol
        if matrix[0][self.numCol-1] == target or matrix[self.numRow-1][self.numCol-1] == target:
            return True
            
        return self.binarySearch(0, self.numElements - 1)

    def map1DTo2D(self, index1D):
        col = index1D % self.numCol
        row = index1D // self.numCol
        return (row, col)

    def binarySearch(self, start, end):
        mid = (start + end) // 2
        midRow, midCol = self.map1DTo2D(mid)
        
        if self.matrix[midRow][midCol] == self.target:
            return True
        
        if mid == start:
            return False

        if self.matrix[midRow][midCol] > self.target:
            end = mid
        else:
            start = mid
        
        return self.binarySearch(start, end)
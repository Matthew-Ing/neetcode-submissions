class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        rowLen = len(matrix)
        colLen = len(matrix[0])
        left, right = 0, rowLen*colLen-1

        while left<=right:
            mid = (left+right)//2
            row = mid//colLen
            col = mid%colLen

            if target>matrix[row][col]:
                left = mid+1
            elif target<matrix[row][col]:
                right = mid -1
            else:
                return True
        
        return False
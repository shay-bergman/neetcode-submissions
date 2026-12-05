class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        high_row, low_row, target_row = 0, len(matrix)-1, 0
        while high_row <= low_row:
            mid_row = (high_row + low_row)//2
            if matrix[mid_row][0] > target:
                low_row = mid_row-1
            elif matrix[mid_row][-1] < target:
                high_row = mid_row+1
            else:
                target_row = mid_row
                break
        if high_row > low_row:
            return False

        high_col, low_col = len(matrix[0])-1, 0
        while low_col <= high_col:
            mid_col = (high_col + low_col)//2
            if matrix[target_row][mid_col] > target:
                high_col = mid_col-1
            elif matrix[target_row][mid_col] < target:
                low_col = mid_col+1
            else:
                return True
        
        return False
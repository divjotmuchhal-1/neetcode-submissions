class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        bottom,top = 0, len(matrix)-1
        row = (top+bottom)//2
        while bottom <= top:
            row = (top+bottom)//2
            if target < matrix[row][0]:
                top = row-1
            elif target > matrix[row][-1]:
                bottom = row+1
            else:
                break
        
        l,r = 0, len(matrix[0])-1
        while l<=r:
            m = (l+r)//2
            if matrix[row][m] == target:
                return True
            elif matrix[row][m] > target:
                r = m-1
            else:
                l = m+1
        return False
        
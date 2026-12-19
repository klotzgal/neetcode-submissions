class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        l, r = 0, len(matrix) * len(matrix[0])

        while r - l > 1:
            m = (r + l) // 2
            if target >= matrix[m // len(matrix[0])][m % len(matrix[0])]:
                l = m
            else:
                r = m
        return target == matrix[l // len(matrix[0])][l % len(matrix[0])]
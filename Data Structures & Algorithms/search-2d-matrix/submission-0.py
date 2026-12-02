class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        for col in matrix:
            for val in col:
                if val == target:
                    return True

        return False

class Solution:
    def two_pointer_search(self, nums, target):
        left = 0
        right = len(nums) - 1

        while left <= right:
            mid = (left + right) // 2

            if nums[mid] == target:
                return True
            elif nums[mid] < target:
                left = mid + 1
            else:
                right = mid - 1

        return False

    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        i, j = 0, len(matrix) - 1

        while i <= j:
            if matrix[i][0] <= target <= matrix[i][-1]:
                return self.two_pointer_search(matrix[i], target)
            elif target < matrix[i][0]:
                return False
            else:
                i += 1

        return False

class Solution:
    def sortedSquares(self, nums: list[int]) -> list[int]:
        n = len(nums)
        res = [0] * n
        left, right = 0, n - 1

        for pos in range(n - 1, -1, -1):
            if abs(nums[left]) > abs(nums[right]):
                res[pos] = nums[left] * nums[left]
                left += 1
            else:
                res[pos] = nums[right] * nums[right]
                right -= 1

        return res
solution = Solution()
nums = [-4, -1, 0, 3, 10]
print(solution.sortedSquares(nums))

class Solution:
    def bs(self, nums, left, right, target):
        while left <= right:
            mid = (left+right) // 2
            if nums[mid] == target:
                return mid
            elif nums[mid] < target:
                left = mid + 1
            else:
                right = mid - 1
        return -1

    def search(self, nums: List[int], target: int) -> int:
        l = 0
        r = len(nums) - 1

        while l < r:
            m = (l+r) // 2
            if nums[m] > nums[r]:
                l = m + 1
            else:
                r = m
        pivot = l
        result = self.bs(nums, 0, pivot-1, target)
        if result != -1:
            return result
        return self.bs(nums, pivot, len(nums)-1, target)
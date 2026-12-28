class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        currMin = currMax = res = nums[0]

        for i in range(1, len(nums)):
            prevMin = currMin
            prevMax = currMax
            currMax = max(nums[i], prevMax * nums[i], prevMin * nums[i])
            currMin = min(nums[i], prevMax * nums[i], prevMin * nums[i])
            res = max(res, currMax, currMin)
        return res
class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)

        prefix = [1] * n
        suffix = [1] * n

        prefix[0] = nums[0]
        suffix[-1] = nums[-1]

        for i in range(1, n):
            prefix[i] = prefix[i-1] * nums[i]

        for i in range(n-2, -1, -1):
            suffix[i] = suffix[i+1] * nums[i]

        res = [1] * n

        for i in range(n):
            left = prefix[i-1] if i > 0 else 1
            right = suffix[i+1] if i < n-1 else 1
            """
            neutralize either prefix or suffix product if its first or last idx
            """
            res[i] = left * right

        return res
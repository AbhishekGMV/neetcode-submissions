class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen = {}

        for i, n in enumerate(nums):
            match = target - n
            if match in seen:
                return [seen[match], i]
            seen[nums[i]] = i
        return []
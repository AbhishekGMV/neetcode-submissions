class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums = set(nums)
        longest = 0

        for n in nums:
            if (n-1) not in nums:
                curr = 1
                x = n
                while (x + 1) in nums:
                    x += 1
                    curr += 1
                longest = max(curr, longest)
        return longest
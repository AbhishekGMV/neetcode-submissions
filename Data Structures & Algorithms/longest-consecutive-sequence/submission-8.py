class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums = set(nums)
        longest = 0

        for n in nums:
            if (n-1) not in nums:
                currLen = 1
                while (n + currLen) in nums:
                    currLen += 1
                longest = max(currLen, longest)
        return longest
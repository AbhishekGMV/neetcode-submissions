class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        buckets = [[] for i in range(len(nums)+1)]
        freq = {}

        for n in nums:
            freq[n] = freq.get(n, 0) + 1
        
        for n, count in freq.items():
            buckets[count].append(n)
        
        res = []

        for i in range(len(buckets)-1, 0, -1):
            vals = buckets[i]
            for n in vals:
                if len(res) < k:
                    res.append(n)
        return res

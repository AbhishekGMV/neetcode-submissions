class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        intervals.sort(key = lambda x:x[0])
        res = [intervals[0]]

        for i in range(1, len(intervals)):
            prevStart, prevEnd = res[-1]
            currStart, currEnd = intervals[i]
            if currStart <= prevEnd:
                res[-1][1] = max(prevEnd, currEnd)
            else:
                res.append([currStart, currEnd])
        return res if res else intervals

class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        res = []

        newStart, newEnd = newInterval

        for i in range(len(intervals)):
            start, end = intervals[i]
            if newEnd < start:
                res.append(newInterval)
                return res + intervals[i:]
            elif newStart > end:
                res.append(intervals[i])
            else:
                newStart = min(newStart, start)
                newEnd = max(newEnd, end)
                newInterval = [newStart, newEnd]
        res.append(newInterval)
        return res
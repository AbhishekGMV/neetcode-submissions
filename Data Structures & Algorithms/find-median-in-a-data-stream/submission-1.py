class MedianFinder:

    def __init__(self):
        self.arr = []

    def addNum(self, num: int) -> None:
        self.arr.append(num)
        self.arr.sort()
        
    def findMedian(self) -> float:
        m = len(self.arr) // 2
        if len(self.arr) % 2 != 0:
            return self.arr[m]
        return (self.arr[m-1] + self.arr[m]) / 2
        
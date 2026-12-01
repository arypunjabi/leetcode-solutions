class Solution:
    def eraseOverlapIntervals(self, intervals: list[list[int]]) -> int:
        intervals.sort(key = lambda x:x[0])
        print(intervals)
        
        temp = intervals[0][1]
        removals = 0

        for i in range(1, len(intervals)):
            if intervals[i][0] < temp:
                removals += 1
                if intervals[i][1] > temp:
                    continue
                else:
                    temp = intervals[i][1]
            else:
                temp = intervals[i][1]
        
        return removals
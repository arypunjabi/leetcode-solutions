class Solution:
    def eraseOverlapIntervals(self, intervals: list[list[int]]) -> int:
        intervals.sort(key = lambda x:x[0])
        print(intervals)
        
        temp = []
        temp.append(intervals[0])
        removals = 0

        for i in range(1, len(intervals)):
            if intervals[i][0] < temp[-1][1]:
                removals += 1
                if intervals[i][1] > temp[-1][1]:
                    print("remove " + str(intervals[i]))
                    continue
                else:
                    print("remove " + str(temp[-1]))
                    temp[-1] = intervals[i]
            else:
                temp.append(intervals[i])
        
        return removals
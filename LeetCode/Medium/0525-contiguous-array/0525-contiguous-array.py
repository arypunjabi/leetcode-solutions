class Solution:
    def findMaxLength(self, nums: List[int]) -> int:
        freq = {}
        runningNet = 0
        maxSize = 0

        for i in range(len(nums)):
            if nums[i] == 0:
                runningNet -= 1
            else:
                runningNet += 1
            
            if runningNet == 0:
                maxSize = i + 1
            elif runningNet in freq:
                maxSize = max(maxSize, i - freq[runningNet])
            else:
                freq[runningNet] = i
        
        return maxSize
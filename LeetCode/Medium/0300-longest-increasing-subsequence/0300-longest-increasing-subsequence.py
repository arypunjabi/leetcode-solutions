class Solution:
    def lengthOfLIS(self, nums: list[int]) -> int:
        lIS = [1] * len(nums)
        runningMax = 1

        for i in range(1, len(nums)):
            for x in range(i-1, -1, -1):
                if nums[x] < nums[i]:
                    lIS[i] = max(lIS[i], lIS[x] + 1)
                    runningMax = max(lIS[i], runningMax)

        return runningMax
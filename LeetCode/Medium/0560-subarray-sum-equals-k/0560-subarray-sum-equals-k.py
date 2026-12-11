class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        dic = {}
        dic[0] = 1
        runningSum = 0
        numSubs = 0

        for i in range(len(nums)):
            runningSum += nums[i]
            if (runningSum-k) in dic:
                numSubs += dic[runningSum-k]
            dic[runningSum] = dic.get(runningSum, 0) + 1

        return numSubs
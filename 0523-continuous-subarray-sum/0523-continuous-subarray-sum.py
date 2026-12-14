class Solution:
    def checkSubarraySum(self, nums: list[int], k: int) -> bool:
        remDic = {}
        remDic[0] = -1
        runningSum = 0

        for i in range(len(nums)):
            runningSum += nums[i]
            remainder = runningSum % k

            if remainder in remDic and i - remDic[remainder] >= 2:
                return True
            elif remainder not in remDic:
                remDic[remainder] = i
        
        return False
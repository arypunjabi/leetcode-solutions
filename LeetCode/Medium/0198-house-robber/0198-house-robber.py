class Solution:
    def rob(self, nums: List[int]) -> int:
        if len(nums) == 1:
            return nums[0]
        
        maxArr = [0] * len(nums)
        maxArr[0] = nums[0]
        maxArr[1] = max(nums[1], nums[0])

        for i in range(2, len(nums)):
            maxArr[i] = max(maxArr[i-1], maxArr[i-2] + nums[i])
        
        return maxArr[-1]
        
class Solution:
    def rob(self, nums: List[int]) -> int:
        if len(nums) == 1:
            return nums[0]
        maxArr = [0] * len(nums)
        maxArr0 = nums[0]
        maxArr1 = max(nums[0], nums[1])

        for i in range(2, len(nums)):
            temp = maxArr1
            maxArr1 = max(maxArr0 + nums[i], maxArr1)
            maxArr0 = temp
        return maxArr1
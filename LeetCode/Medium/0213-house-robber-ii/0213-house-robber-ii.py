class Solution:
    def rob(self, nums: list[int]) -> int:
        if len(nums) == 1:
            return nums[0]
        ##case 1- rob first
        maxArr0 = nums[0]
        maxArr1 = max(nums[0], nums[1])

        for i in range(2, len(nums) - 1):
            temp = maxArr1
            maxArr1 = max(maxArr0 + nums[i], maxArr1)
            maxArr0 = temp
            
        case1 = maxArr1

        ##case 2- rob last
        maxArr0 = 0
        maxArr1 = nums[1]

        for i in range(2, len(nums)):
            temp = maxArr1
            maxArr1 = max(maxArr0 + nums[i], maxArr1)
            maxArr0 = temp
        return max(case1, maxArr1)
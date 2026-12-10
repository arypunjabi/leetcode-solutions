class Solution:
    def rob(self, nums: List[int]) -> int:
        if len(nums) == 1:
            return nums[0]
        
        prev = nums[0]
        curr = max(nums[1], nums[0])

        for i in range(2, len(nums)):
            temp = curr
            curr = max(curr, prev + nums[i])
            prev = temp
        
        return curr
        
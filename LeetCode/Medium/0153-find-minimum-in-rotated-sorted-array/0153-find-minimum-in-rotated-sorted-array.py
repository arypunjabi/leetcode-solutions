class Solution:
    def findMin(self, nums: list[int]) -> int:
        l = 0
        r = len(nums) - 1
        res = math.inf

        while l <= r:
            mid = (l + r) // 2

            if nums[l] <= nums[mid]:
                res = min(res, nums[l])
                l = mid + 1
            else:
                res = min(res, nums[mid], nums[r])
                r = mid - 1
        return res
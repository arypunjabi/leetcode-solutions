class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:
        nums.sort()
        res = []
        a = 0

        while a < len(nums)-2:
            b = a + 1
            c = len(nums) - 1

            while b < c:
                    sum = nums[a] + nums[b] + nums[c]
                    if sum == 0:
                        res.append([nums[a],nums[b],nums[c]])
                        b += 1
                        while (b < len(nums)) and nums[b] == nums[b-1]:
                            b += 1
                    elif sum > 0:
                        c -= 1
                    else:
                        b += 1
            a += 1
            while (a < len(nums) - 2) and nums[a] == nums[a - 1]:
                a += 1
        
        return res

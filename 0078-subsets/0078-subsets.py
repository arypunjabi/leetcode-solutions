class Solution:
    def subsets(self, nums: list[int]) -> list[list[int]]:
        self.res = []
        
        def subsets(index, arr):
            if index == len(nums):
                self.res.append(arr.copy())
            else:
                subsets(index + 1, arr.copy())
                arr.append(nums[index])
                subsets(index + 1, arr.copy())
            
        subsets(0, [])
        return self.res
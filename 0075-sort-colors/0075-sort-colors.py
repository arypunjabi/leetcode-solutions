class Solution:
    def sortColors(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """

        freq = {0:0, 1:0, 2:0}
        for num in nums:
            freq[num] = freq.get(num, 0) + 1
        
        univPointer = 0
        for i in range(3):
            for k in range(freq[i]):
                nums[univPointer] = i
                univPointer += 1
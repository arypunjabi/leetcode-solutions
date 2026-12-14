class Solution:
    def permute(self, nums: list[int]) -> list[list[int]]:
        res = []
        
        def permutations(resArr, inputArr):
            if len(resArr) == len(nums):
                res.append(resArr.copy())
                return
            for i in range(len(inputArr)):
                resArr.append(inputArr[i])
                permutations(resArr.copy(), inputArr[:i] + inputArr[i+1:])
                resArr.pop()
        
        permutations([], nums)

        return res
class Solution:
    def sortArray(self, nums: list[int]) -> list[int]:
        def mergeSort(s, e):
            if (e-s) + 1 <= 1:
                return nums

            m = (s + e) // 2

            mergeSort(s, m)
            mergeSort(m + 1, e)

            merge (s, m, e)

            return nums
        
        def merge(s, m, e):
            L = nums[s : m + 1]
            R = nums[m + 1 : e + 1]

            l = 0
            r = 0
            k = s

            while l < len(L) and r < len(R):
                if L[l] < R[r]:
                    nums[k] = L[l]
                    l += 1
                else:
                    nums[k] = R[r]
                    r += 1
                k += 1
            
            while l < len(L):
                nums[k] = L[l]
                l += 1
                k += 1
            while r < len(R):
                nums[k] = R[r]
                r += 1
                k += 1
        mergeSort(0, len(nums)-1)
        return nums
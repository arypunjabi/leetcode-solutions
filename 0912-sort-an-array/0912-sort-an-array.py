class Solution:
    def sortArray(self, nums: list[int]) -> list[int]:
        return self.mergeSort(0, len(nums)-1, nums)

    def mergeSort(self, s, e, arr):
        if (e-s+1) <= 1:
            return arr
        
        m = (s + e) // 2
        self.mergeSort(s, m, arr)
        self.mergeSort(m + 1, e, arr)

        self.merge(s, m, e, arr)
        return arr
    
    def merge(self, s, m, e, arr):
        L = arr[s : m + 1]
        R = arr[m + 1: e + 1]

        l = 0
        r = 0
        arrP = s

        while l < len(L) and r < len(R):
            if L[l] < R[r]:
                arr[arrP] = L[l]
                l += 1
            else:
                arr[arrP] = R[r]
                r += 1
            arrP += 1
        
        while l < len(L):
            arr[arrP] = L[l]
            l += 1
            arrP += 1
        while r < len(R):
            arr[arrP] = R[r]
            r += 1
            arrP += 1
        
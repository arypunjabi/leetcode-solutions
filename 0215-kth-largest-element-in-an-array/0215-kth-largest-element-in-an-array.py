class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        myHeap = []

        for n in nums:
            if len(myHeap) == k:
                if n > myHeap[0]:
                    heapq.heappop(myHeap)
                    heapq.heappush(myHeap, n)
            else:
                heapq.heappush(myHeap, n)
        
        return myHeap[0]
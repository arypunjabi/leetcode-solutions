class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        myHash = {}

        for n in nums:
            myHash[n] = myHash.get(n, 0) + 1
        
        freqHash = []

        for n in myHash.keys():
            if len(freqHash) == k:
                if freqHash[0][0] < myHash[n]:
                    heapq.heappop(freqHash)
                    heapq.heappush(freqHash, (myHash[n], n))
            else:
                heapq.heappush(freqHash, (myHash[n], n))
        
        return [t[1] for t in freqHash]